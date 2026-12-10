import "server-only";
import { cache } from "react";
import { redirect } from "next/navigation";
import type { Role } from "@prisma/client";
import { db } from "./db";
import { readSession } from "./session";

/** The user fields every page needs. Also used for a parent's view of a linked child. */
export const userSelect = {
  id: true,
  name: true,
  email: true,
  phone: true,
  role: true,
  classLevel: true,
  exams: true,
  onboarded: true,
  currentStreak: true,
  longestStreak: true,
  lastActiveDate: true,
  totalPoints: true,
  dailyGoal: true,
  subscription: { select: { plan: true, mode: true, status: true, currentPeriodEnd: true } },
} as const;

/** Data Access Layer: the one place that turns the session cookie into a user. */
export const getCurrentUser = cache(async () => {
  const session = await readSession();
  if (!session) return null;
  return db.user.findUnique({ where: { id: session.uid }, select: userSelect });
});

export type CurrentUser = NonNullable<Awaited<ReturnType<typeof getCurrentUser>>>;

/** Where each role lands after signing in. */
export const homeFor = (role: Role) => (role === "PARENT" ? "/parent" : role === "STUDENT" ? "/dashboard" : "/admin");

/**
 * Require a signed-in user for the student area: students who haven't onboarded go to onboarding,
 * and parents (who have their own dashboard) go to /parent.
 */
export async function requireUser(opts: { allowUnonboarded?: boolean; allowParent?: boolean } = {}): Promise<CurrentUser> {
  const user = await getCurrentUser();
  if (!user) redirect("/login");
  if (user.role === "PARENT" && !opts.allowParent) redirect("/parent");
  if (!opts.allowUnonboarded && user.role === "STUDENT" && !user.onboarded) redirect("/onboarding");
  return user;
}

export async function requireRole(...roles: Role[]): Promise<CurrentUser> {
  const user = await requireUser({ allowUnonboarded: true, allowParent: true });
  if (!roles.includes(user.role)) redirect(homeFor(user.role));
  return user;
}
