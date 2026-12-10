import type { ChildProcess } from "node:child_process";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { db } from "@/lib/db";
import { createInvite, linkedChild, myChildren, redeemInvite, unlink, unreadMessages, childReport } from "@/lib/parent";
import { PARENT_LIMITS } from "@/lib/parent-codes";
import { startCheckout, verifyAndFulfil } from "@/lib/billing";
import { isPremium } from "@/lib/entitlements";
import { studentToday } from "@/lib/student";
import { userSelect } from "@/lib/auth";
import { cleanup, makeParent, makeStudent, startMockPaystack } from "./helpers";

let mock: ChildProcess;
const users: string[] = [];
const track = <T extends { id: string }>(u: T) => (users.push(u.id), u);
beforeAll(async () => {
  mock = await startMockPaystack();
});
afterAll(async () => {
  mock?.kill();
  await cleanup(users);
});

const linked = (parentId: string, studentId: string) => db.parentLink.findUnique({ where: { parentId_studentId: { parentId, studentId } } });

describe("linking parents and students", () => {
  it("a student's invite links a parent (by code), once", async () => {
    const kid = track(await makeStudent("Tobi Adebayo"));
    const mum = track(await makeParent("Funke Adebayo"));
    const invite = await createInvite(kid);
    expect(invite).toMatchObject({ fromRole: "STUDENT", studentId: kid.id, parentId: null });
    expect((await createInvite(kid)).id).toBe(invite.id); // open invite is reused

    const res = await redeemInvite(mum, { code: `${invite.code.slice(0, 3)}-${invite.code.slice(3).toLowerCase()}` });
    expect(res).toMatchObject({ ok: true, parentId: mum.id, studentId: kid.id, already: false });
    expect(await linked(mum.id, kid.id)).not.toBeNull();

    const again = await redeemInvite(mum, { code: invite.code });
    expect(again).toMatchObject({ ok: false });
    expect(await createInvite(kid)).not.toMatchObject({ id: invite.id }); // used → a new one
  });

  it("a parent's invite links nothing until the student accepts it", async () => {
    const kid = track(await makeStudent());
    const dad = track(await makeParent());
    const invite = await createInvite(dad);
    expect(invite).toMatchObject({ fromRole: "PARENT", parentId: dad.id, studentId: null });
    expect(await db.parentLink.count({ where: { parentId: dad.id } })).toBe(0);
    expect(await linkedChild(dad.id, kid.id)).toBeNull();

    const res = await redeemInvite(kid, { token: invite.token });
    expect(res).toMatchObject({ ok: true, parentId: dad.id, studentId: kid.id });
    expect((await linkedChild(dad.id, kid.id))?.id).toBe(kid.id);
  });

  it("refuses the wrong kind of account, and expired or unknown invites", async () => {
    const kid = track(await makeStudent());
    const otherKid = track(await makeStudent());
    const p1 = track(await makeParent());
    const p2 = track(await makeParent());

    const fromKid = await createInvite(kid);
    expect(await redeemInvite(otherKid, { token: fromKid.token })).toMatchObject({ ok: false });
    const fromParent = await createInvite(p1);
    expect(await redeemInvite(p2, { token: fromParent.token })).toMatchObject({ ok: false });

    await db.parentInvite.update({ where: { id: fromKid.id }, data: { expiresAt: new Date(Date.now() - 1000) } });
    expect(await redeemInvite(p1, { token: fromKid.token })).toMatchObject({ ok: false, error: expect.stringContaining("expired") });
    expect(await redeemInvite(p1, { code: "ZZZZZZ" })).toMatchObject({ ok: false });
    expect(await redeemInvite(p1, { code: "nope" })).toMatchObject({ ok: false });
    expect(await db.parentLink.count({ where: { studentId: { in: [kid.id, otherKid.id] } } })).toBe(0);
  });

  it(`caps a student at ${PARENT_LIMITS.parentsPerChild} parents`, async () => {
    const kid = track(await makeStudent());
    for (let i = 0; i < PARENT_LIMITS.parentsPerChild; i++) {
      const p = track(await makeParent());
      expect(await redeemInvite(p, { token: (await createInvite(kid)).token })).toMatchObject({ ok: true });
    }
    const extra = track(await makeParent());
    expect(await redeemInvite(extra, { token: (await createInvite(kid)).token })).toMatchObject({ ok: false, error: expect.stringContaining("up to") });
  });

  it("either side can unlink; a parent only ever sees linked children", async () => {
    const kid = track(await makeStudent());
    const stranger = track(await makeStudent());
    const mum = track(await makeParent());
    await redeemInvite(mum, { token: (await createInvite(kid)).token });
    expect((await myChildren(mum.id)).map((c) => c.student.id)).toEqual([kid.id]);
    expect(await linkedChild(mum.id, stranger.id)).toBeNull();
    expect(await linkedChild(mum.id, undefined)).toBeNull();

    expect(await unlink(mum.id, kid.id, kid.id)).toBe(true); // student removes the parent
    expect(await linkedChild(mum.id, kid.id)).toBeNull();
    expect(await myChildren(mum.id)).toEqual([]);
  });
});

describe("parent actions", () => {
  it("a parent's goal shows on the student's day (capped by the free limit)", async () => {
    const kid = track(await makeStudent());
    const me = () => db.user.findUniqueOrThrow({ where: { id: kid.id }, select: userSelect });
    expect(await studentToday(await me())).toMatchObject({ goal: 3, goalFromParent: false }); // FREE_DAILY_LIMIT=3 in tests
    await db.user.update({ where: { id: kid.id }, data: { dailyGoal: 2 } });
    expect(await studentToday(await me())).toMatchObject({ goal: 2, goalFromParent: true });
  });

  it("encouragement reaches the student and is marked read", async () => {
    const kid = track(await makeStudent());
    const mum = track(await makeParent("Funke A"));
    await db.parentMessage.create({ data: { parentId: mum.id, studentId: kid.id, body: "Proud of you" } });
    const unread = await unreadMessages(kid.id);
    expect(unread).toMatchObject([{ body: "Proud of you", parent: { name: "Funke A" } }]);
    await db.parentMessage.updateMany({ where: { studentId: kid.id }, data: { readAt: new Date() } });
    expect(await unreadMessages(kid.id)).toEqual([]);
  });

  it("the child report covers today, the week, subjects and messages", async () => {
    const kid = track(await makeStudent());
    const mum = track(await makeParent());
    await redeemInvite(mum, { token: (await createInvite(kid)).token });
    const child = (await linkedChild(mum.id, kid.id))!;
    const r = await childReport(mum.id, child);
    expect(r.last7).toHaveLength(7);
    expect(r.week).toMatchObject({ answered: 0, accuracy: null, rank: null });
    expect(r.recent).toEqual([]);
  });

  it("a parent pays for a linked child: the child gets Premium, the payment records the payer", async () => {
    const kid = track(await makeStudent());
    const mum = track(await makeParent());
    const url = await startCheckout({ userId: kid.id, plan: "MONTHLY", mode: "FIXED_PERIOD", payerEmail: "mum@example.com", paidById: mum.id });
    await fetch(url, { redirect: "manual" });
    const ref = new URL(url).searchParams.get("reference")!;
    expect((await verifyAndFulfil(ref)).result).toBe("granted");
    expect(isPremium(await db.subscription.findUnique({ where: { userId: kid.id } }))).toBe(true);
    expect(await db.payment.findUniqueOrThrow({ where: { reference: ref } })).toMatchObject({ userId: kid.id, paidById: mum.id });
    expect(await db.subscription.findUnique({ where: { userId: mum.id } })).toBeNull();
  });

  it("checkout refuses a parent account as the Premium recipient", async () => {
    const mum = track(await makeParent());
    await expect(startCheckout({ userId: mum.id, plan: "MONTHLY", mode: "FIXED_PERIOD", payerEmail: "mum@example.com" })).rejects.toThrow(/student/);
  });
});
