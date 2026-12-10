"use server";

import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { headers } from "next/headers";
import { db } from "@/lib/db";
import { getCurrentUser } from "@/lib/auth";
import { track } from "@/lib/events";
import { rateLimit } from "@/lib/rate-limit";
import { cancelRenewal, checkoutFromForm } from "@/lib/billing";
import { createInvite, inviteView, linkedChild, messagesToday, redeemInvite, unlink, type InviteView } from "@/lib/parent";
import { PARENT_LIMITS, cleanMessage, isInviteToken, parseGoal } from "@/lib/parent-codes";
import type { CheckoutState } from "./billing";

// Every action re-checks who is calling (session → user → role) and, for a child, the ParentLink.

export type ActionResult = { ok: boolean; message: string };

async function signedIn() {
  const user = await getCurrentUser();
  if (!user) redirect("/login");
  return user;
}

async function asParent() {
  const user = await signedIn();
  if (user.role !== "PARENT") redirect("/dashboard");
  return user;
}

async function asStudent() {
  const user = await signedIn();
  if (user.role !== "STUDENT") redirect(user.role === "PARENT" ? "/parent" : "/admin");
  return user;
}

async function clientIp() {
  const h = await headers();
  return h.get("x-forwarded-for")?.split(",")[0]?.trim() ?? h.get("x-real-ip") ?? "local";
}

// ---------- Invites ----------

/** A student invites a parent, or a parent invites a child: a link + a code to share. */
export async function createLinkInvite(): Promise<InviteView> {
  const user = await signedIn();
  if (user.role !== "PARENT" && user.role !== "STUDENT") redirect("/admin");
  if (!rateLimit(`invite:${user.id}`, 20, 60 * 60_000)) throw new Error("Too many invites. Try again later.");
  return inviteView(await createInvite(user));
}

export type CodeState = { error?: string; ok?: string } | undefined;

/** Enter a code from the other side (parent: "I have a code from my child"; student: "Enter a parent's code"). */
export async function redeemCode(_: CodeState, form: FormData): Promise<CodeState> {
  const user = await signedIn();
  if (user.role !== "PARENT" && user.role !== "STUDENT") return { error: "Only parent and student accounts can link." };
  // Codes are short, so guessing is rate limited per account and per network.
  if (!rateLimit(`redeem:${user.id}`, 10, 60 * 60_000) || !rateLimit(`redeem-ip:${await clientIp()}`, 30, 60 * 60_000))
    return { error: "Too many tries. Wait an hour and try again." };
  const res = await redeemInvite(user, { code: String(form.get("code") ?? "") });
  if (!res.ok) return { error: res.error };
  if (user.role === "PARENT") redirect(`/parent/children/${res.studentId}?linked=1`);
  revalidatePath("/account");
  return { ok: res.already ? "You're already linked." : "Linked! Your parent can now follow your progress." };
}

/** Accept an invite link from the join page (signed in already). */
export async function acceptInvite(form: FormData) {
  const user = await signedIn();
  const token = form.get("token");
  if (!isInviteToken(token)) redirect("/");
  const res = await redeemInvite(user, { token });
  if (!res.ok) redirect(`/join/${token}?error=1`);
  redirect(user.role === "PARENT" ? `/parent/children/${res.studentId}?linked=1` : "/account?linked=1#parents");
}

/** A student turns down a parent's invite: it is marked used so the link can't be opened again. */
export async function declineInvite(form: FormData) {
  const user = await asStudent();
  const token = form.get("token");
  if (isInviteToken(token)) {
    await db.parentInvite.updateMany({ where: { token, fromRole: "PARENT", usedAt: null }, data: { usedAt: new Date() } });
    track("parent_unlinked", user.id, { declined: true });
  }
  redirect("/dashboard");
}

// ---------- Student actions ----------

export async function removeParent(form: FormData) {
  const user = await asStudent();
  await unlink(String(form.get("parentId") ?? ""), user.id, user.id);
  revalidatePath("/account");
}

export async function markMessagesRead() {
  const user = await asStudent();
  await db.parentMessage.updateMany({ where: { studentId: user.id, readAt: null }, data: { readAt: new Date() } });
}

// ---------- Parent actions on a linked child ----------

export async function unlinkChild(form: FormData) {
  const parent = await asParent();
  await unlink(parent.id, String(form.get("childId") ?? ""), parent.id);
  redirect("/parent");
}

export async function setDailyGoal(childId: string, goal: number | null): Promise<ActionResult> {
  const parent = await asParent();
  const child = await linkedChild(parent.id, childId);
  if (!child) return { ok: false, message: "Student not found." };
  const value = parseGoal(goal);
  if (value === undefined) return { ok: false, message: `Choose a goal between ${PARENT_LIMITS.goalMin} and ${PARENT_LIMITS.goalMax} questions.` };
  if (!rateLimit(`goal:${parent.id}`, 30, 60 * 60_000)) return { ok: false, message: "Too many changes. Try again later." };
  await db.user.update({ where: { id: child.id }, data: { dailyGoal: value } });
  track("goal_set", parent.id, { childId: child.id, goal: value });
  revalidatePath(`/parent/children/${child.id}`);
  return { ok: true, message: value ? `Daily goal set to ${value} questions.` : "Goal reset to the app's default." };
}

export async function sendEncouragement(childId: string, text: string): Promise<ActionResult> {
  const parent = await asParent();
  const child = await linkedChild(parent.id, childId);
  if (!child) return { ok: false, message: "Student not found." };
  const body = cleanMessage(text);
  if (!body) return { ok: false, message: "Write a short message first." };
  if ((await messagesToday(parent.id, child.id)) >= PARENT_LIMITS.messagesPerChildPerDay)
    return { ok: false, message: `You can send up to ${PARENT_LIMITS.messagesPerChildPerDay} messages a day.` };
  await db.parentMessage.create({ data: { parentId: parent.id, studentId: child.id, body } });
  track("parent_message", parent.id, { childId: child.id });
  revalidatePath(`/parent/children/${child.id}`);
  return { ok: true, message: `Sent! ${child.name.split(" ")[0]} will see it on their dashboard.` };
}

/** Parent pays for a linked child's Premium (the child is taken from the link, never from the form alone). */
export async function checkoutForChild(_: CheckoutState, form: FormData): Promise<CheckoutState> {
  const parent = await asParent();
  const child = await linkedChild(parent.id, form.get("childId"));
  if (!child) return { error: "Student not found." };
  const res = await checkoutFromForm(form, { userId: child.id, rateKey: parent.id, paidById: parent.id });
  if ("error" in res) return res;
  redirect(res.url);
}

export async function cancelChildRenewal(childId: string): Promise<ActionResult> {
  const parent = await asParent();
  const child = await linkedChild(parent.id, childId);
  if (!child) return { ok: false, message: "Student not found." };
  const res = await cancelRenewal(child.id, parent.id);
  revalidatePath(`/parent/children/${child.id}`);
  return res;
}
