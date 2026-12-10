import "server-only";
import { randomBytes } from "node:crypto";
import { notFound } from "next/navigation";
import type { Role } from "@prisma/client";
import { db } from "./db";
import { requireRole, userSelect, type CurrentUser } from "./auth";
import { track } from "./events";
import { activeDays } from "./gamify";
import { weeklyRank } from "./leaderboard";
import { subjectDetail, subjectProgress } from "./progress";
import { mySubjects, studentToday } from "./student";
import { isPremium } from "./entitlements";
import { addDays, isoDate, lagosWeekStart } from "./time";
import { PARENT_LIMITS, formatInviteCode, newInviteCode, normalizeInviteCode } from "./parent-codes";
import { appUrl } from "./app-url";

// Parents follow linked students. Every read and action a parent takes on a child goes through
// childOf(), which checks the ParentLink: a parent can never see a student they aren't linked to.

const DAY_MS = 86_400_000;

export async function requireParent() {
  return requireRole("PARENT");
}

export type Child = NonNullable<Awaited<ReturnType<typeof findChild>>>;

function findChild(parentId: string, studentId: string) {
  return db.parentLink
    .findUnique({ where: { parentId_studentId: { parentId, studentId } }, select: { createdAt: true, student: { select: userSelect } } })
    .then((l) => (l && l.student.role === "STUDENT" ? { ...l.student, linkedAt: l.createdAt } : null));
}

/** The linked child, or 404. Use in pages. */
export async function childOf(parentId: string, studentId: string): Promise<Child> {
  if (typeof studentId !== "string" || !studentId) notFound();
  const child = await findChild(parentId, studentId);
  if (!child) notFound();
  return child;
}

/** The linked child, or null. Use in actions (which return an error instead of a 404 page). */
export async function linkedChild(parentId: string, studentId: unknown): Promise<Child | null> {
  return typeof studentId === "string" && studentId ? findChild(parentId, studentId) : null;
}

// ---------- Invites (either direction) ----------

/** Reuse the sender's open invite (if it has more than a day left), or make a new one. */
export async function createInvite(user: Pick<CurrentUser, "id" | "role">) {
  if (user.role !== "PARENT" && user.role !== "STUDENT") throw new Error("only parents and students can invite");
  const side = user.role === "PARENT" ? { parentId: user.id } : { studentId: user.id };
  const open = await db.parentInvite.findFirst({
    where: { ...side, usedAt: null, expiresAt: { gt: new Date(Date.now() + DAY_MS) } },
    orderBy: { createdAt: "desc" },
  });
  if (open) return open;
  for (let attempt = 0; ; attempt++) {
    try {
      const invite = await db.parentInvite.create({
        data: {
          ...side,
          fromRole: user.role,
          token: randomBytes(18).toString("base64url"),
          code: newInviteCode(),
          expiresAt: new Date(Date.now() + PARENT_LIMITS.inviteDays * DAY_MS),
        },
      });
      track("parent_invited", user.id, { from: user.role });
      return invite;
    } catch (e) {
      // Code collision (1 in ~900 million per pair): try a new one.
      if ((e as { code?: string }).code !== "P2002" || attempt >= 4) throw e;
    }
  }
}

export type InviteView = { url: string; code: string; daysLeft: number };

/** What the share box shows for an invite: the link, the code as ABC-D2F, and days left. */
export async function inviteView(invite: { token: string; code: string; expiresAt: Date }): Promise<InviteView> {
  return {
    url: `${await appUrl()}/join/${invite.token}`,
    code: formatInviteCode(invite.code),
    daysLeft: Math.max(1, Math.round((invite.expiresAt.getTime() - Date.now()) / DAY_MS)),
  };
}

/** An invite by its link token, with the sender's name, for the join page. */
export async function inviteByToken(token: string) {
  return db.parentInvite.findUnique({
    where: { token },
    include: { parent: { select: { name: true } }, student: { select: { name: true } } },
  });
}

export type RedeemResult = { ok: true; studentId: string; parentId: string; already: boolean } | { ok: false; error: string };

const opposite: Record<string, Role> = { STUDENT: "PARENT", PARENT: "STUDENT" };

/**
 * Link a parent and a student from an invite sent by the other side.
 * Redeeming is the other side's consent: a parent's invite links nothing until the student redeems it.
 */
export async function redeemInvite(user: Pick<CurrentUser, "id" | "role">, by: { token: string } | { code: string }): Promise<RedeemResult> {
  let where: { token: string } | { code: string };
  if ("code" in by) {
    const code = normalizeInviteCode(by.code);
    if (!code) return { ok: false, error: "That code doesn't look right. It has 6 letters and numbers, like ABC-D2F." };
    where = { code };
  } else where = { token: by.token };

  const invite = await db.parentInvite.findUnique({ where });
  if (!invite) return { ok: false, error: "We couldn't find that code. Check it and try again." };
  if (invite.usedAt) return { ok: false, error: "This invite has already been used. Ask for a new one." };
  if (invite.expiresAt < new Date()) return { ok: false, error: "This invite has expired. Ask for a new one." };
  if (opposite[invite.fromRole] !== user.role)
    return { ok: false, error: invite.fromRole === "STUDENT" ? "This invite is for a parent or guardian account." : "This invite is for a student account." };

  const parentId = invite.parentId ?? user.id;
  const studentId = invite.studentId ?? user.id;

  const existing = await db.parentLink.findUnique({ where: { parentId_studentId: { parentId, studentId } } });
  if (existing) {
    await db.parentInvite.updateMany({ where: { id: invite.id, usedAt: null }, data: { usedAt: new Date() } });
    return { ok: true, parentId, studentId, already: true };
  }
  const [children, parents] = await Promise.all([db.parentLink.count({ where: { parentId } }), db.parentLink.count({ where: { studentId } })]);
  if (children >= PARENT_LIMITS.childrenPerParent) return { ok: false, error: `A parent account can follow up to ${PARENT_LIMITS.childrenPerParent} students.` };
  if (parents >= PARENT_LIMITS.parentsPerChild) return { ok: false, error: `A student can have up to ${PARENT_LIMITS.parentsPerChild} parents or guardians.` };

  try {
    const linked = await db.$transaction(async (t) => {
      const used = await t.parentInvite.updateMany({ where: { id: invite.id, usedAt: null }, data: { usedAt: new Date() } });
      if (used.count === 0) return false; // someone else used it a moment ago
      await t.parentLink.create({ data: { parentId, studentId } });
      return true;
    });
    if (!linked) return { ok: false, error: "This invite has already been used. Ask for a new one." };
  } catch (e) {
    if ((e as { code?: string }).code !== "P2002") throw e; // linked by a parallel request
    return { ok: true, parentId, studentId, already: true };
  }
  track("parent_linked", user.id, { from: invite.fromRole, parentId, studentId });
  return { ok: true, parentId, studentId, already: false };
}

/** Remove a link from either side. */
export async function unlink(parentId: string, studentId: string, by: string) {
  const res = await db.parentLink.deleteMany({ where: { parentId, studentId } });
  if (res.count) track("parent_unlinked", by, { parentId, studentId });
  return res.count > 0;
}

// ---------- Parent views ----------

/** One summary card per linked child, for /parent. */
export async function myChildren(parentId: string) {
  const links = await db.parentLink.findMany({
    where: { parentId, student: { role: "STUDENT" } },
    orderBy: { createdAt: "asc" },
    select: { student: { select: userSelect } },
  });
  return Promise.all(
    links.map(async ({ student }) => ({
      student,
      day: await studentToday(student),
      premium: isPremium(student.subscription),
    })),
  );
}

/** Invites this parent has sent that no student has accepted yet. */
export async function pendingInvites(parentId: string) {
  return db.parentInvite.findMany({ where: { parentId, usedAt: null, expiresAt: { gt: new Date() } }, orderBy: { createdAt: "desc" }, take: 3 });
}

/** Everything the child page shows. Only call with a child from childOf(). */
export async function childReport(parentId: string, child: Child, now = new Date()) {
  const premium = isPremium(child.subscription, now);
  const weekStart = lagosWeekStart(now);
  const [day, calendar, subjects, rank, weekAttempts, weekCorrect, recent, messages] = await Promise.all([
    studentToday(child, now),
    activeDays(child.id, 35, now),
    mySubjects(child.id),
    weeklyRank(child.id, now),
    db.attempt.count({ where: { userId: child.id, lagosDate: { gte: weekStart } } }),
    db.attempt.count({ where: { userId: child.id, lagosDate: { gte: weekStart }, isCorrect: true } }),
    db.practiceSession.findMany({
      where: { userId: child.id, answered: { gt: 0 } },
      orderBy: { startedAt: "desc" },
      take: 5,
      select: { id: true, startedAt: true, answered: true, correct: true, questionIds: true, finishedAt: true, topic: { select: { name: true, subject: { select: { name: true, slug: true } } } } },
    }),
    db.parentMessage.findMany({ where: { parentId, studentId: child.id }, orderBy: { createdAt: "desc" }, take: 5 }),
  ]);

  const progress = await Promise.all(
    subjects.map(async (s) => ({
      subject: s,
      topics: await subjectProgress(child.id, s.id),
      detail: premium ? await subjectDetail(child.id, s.id) : null,
    })),
  );

  // Goal met on each of the last 7 Lagos days (today last).
  const last7 = Array.from({ length: 7 }, (_, i) => {
    const d = addDays(day.today, i - 6);
    const answered = calendar.active.get(isoDate(d)) ?? 0;
    return { date: d, answered, met: answered >= day.goal };
  });

  return {
    premium,
    day,
    calendar,
    last7,
    week: { answered: weekAttempts, correct: weekCorrect, accuracy: weekAttempts ? weekCorrect / weekAttempts : null, points: rank?.points ?? 0, rank },
    progress,
    recent,
    messages,
  };
}

/** Messages a parent sent today to one child, for the daily cap. */
export async function messagesToday(parentId: string, studentId: string) {
  return db.parentMessage.count({ where: { parentId, studentId, createdAt: { gt: new Date(Date.now() - DAY_MS) } } });
}

// ---------- Student side ----------

/** Parents linked to a student, and the student's open invite, for /account. */
export async function myParents(studentId: string) {
  const [links, invite] = await Promise.all([
    db.parentLink.findMany({ where: { studentId }, orderBy: { createdAt: "asc" }, select: { createdAt: true, parent: { select: { id: true, name: true } } } }),
    db.parentInvite.findFirst({ where: { studentId, usedAt: null, expiresAt: { gt: new Date() } }, orderBy: { createdAt: "desc" } }),
  ]);
  return { parents: links.map((l) => ({ ...l.parent, linkedAt: l.createdAt })), invite };
}

/** Unread encouragement for the student's dashboard. */
export async function unreadMessages(studentId: string) {
  return db.parentMessage.findMany({
    where: { studentId, readAt: null },
    orderBy: { createdAt: "desc" },
    take: 3,
    select: { id: true, body: true, createdAt: true, parent: { select: { name: true } } },
  });
}
