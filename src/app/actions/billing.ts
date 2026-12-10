"use server";

import { redirect } from "next/navigation";
import { db } from "@/lib/db";
import { readSession } from "@/lib/session";
import { cancelRenewal, checkoutFromForm, createPayLink } from "@/lib/billing";
import { track } from "@/lib/events";
import { appUrl } from "@/lib/app-url";

export type CheckoutState = { error?: string } | undefined;

/** Student (logged in) pays for themselves. */
export async function checkout(_: CheckoutState, form: FormData): Promise<CheckoutState> {
  const s = await readSession();
  if (!s) redirect("/login?next=/premium");
  const res = await checkoutFromForm(form, { userId: s.uid, rateKey: s.uid });
  if ("error" in res) return res;
  redirect(res.url);
}

/** Parent pays via a shared link, no account needed. */
export async function checkoutViaPayLink(_: CheckoutState, form: FormData): Promise<CheckoutState> {
  const token = String(form.get("token") ?? "");
  const link = await db.payLink.findUnique({ where: { token } });
  if (!link || link.expiresAt < new Date()) return { error: "This payment link has expired. Ask your child to send a new one." };
  const res = await checkoutFromForm(form, { userId: link.studentId, rateKey: link.studentId, payLinkId: link.id });
  if ("error" in res) return res;
  redirect(res.url);
}

export async function getParentLink(): Promise<{ url: string }> {
  const s = await readSession();
  if (!s) redirect("/login");
  const link = await createPayLink(s.uid);
  track("paylink_created", s.uid);
  return { url: `${await appUrl()}/pay/${link.token}` };
}

export async function cancelAutoRenew(): Promise<{ ok: boolean; message: string }> {
  const s = await readSession();
  if (!s) redirect("/login");
  const res = await cancelRenewal(s.uid, s.uid);
  return res.ok ? { ok: true, message: "Automatic renewal cancelled. You keep Premium until the end of the period you paid for." } : res;
}
