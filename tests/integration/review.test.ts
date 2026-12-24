import { afterAll, describe, expect, it } from "vitest";
import { db } from "@/lib/db";
import { stemHash } from "@/lib/import";
import { approveAllWaiting } from "@/lib/review";
import { cleanup, makeStudent } from "./helpers";

const users: string[] = [];
// approveAllWaiting touches every waiting question, so put back any that were already in the dev DB.
let othersWaiting: string[] = [];
afterAll(async () => {
  await db.question.updateMany({ where: { id: { in: othersWaiting } }, data: { status: "IN_REVIEW", reviewerId: null, publishedAt: null } });
  await db.question.deleteMany({ where: { authorId: { in: users } } });
  await cleanup(users);
});

describe("approve all", () => {
  it("publishes questions that were waiting when the page loaded, and leaves later ones and drafts alone", async () => {
    const admin = await makeStudent("Review Admin");
    users.push(admin.id);
    await db.user.update({ where: { id: admin.id }, data: { role: "ADMIN" } });
    const topic = await db.topic.findFirstOrThrow({ where: { subject: { slug: "mathematics" } } });
    othersWaiting = (await db.question.findMany({ where: { status: "IN_REVIEW" }, select: { id: true } })).map((q) => q.id);
    const make = (status: "IN_REVIEW" | "DRAFT") => {
      const stem = `Approve-all test ${Math.random()}`;
      return db.question.create({
        data: { topicId: topic.id, stem, stemHash: stemHash(stem), options: ["1", "2"], correctIndex: 0, explanation: "A long enough explanation.", status, authorId: admin.id },
      });
    };

    const waiting = await make("IN_REVIEW");
    const draft = await make("DRAFT");
    await new Promise((r) => setTimeout(r, 20));
    const before = new Date();
    await new Promise((r) => setTimeout(r, 20));
    const late = await make("IN_REVIEW");

    const count = await approveAllWaiting(admin.id, before);
    expect(count).toBeGreaterThanOrEqual(1);

    const [w, d, l] = await Promise.all([waiting, draft, late].map((q) => db.question.findUniqueOrThrow({ where: { id: q.id } })));
    expect(w).toMatchObject({ status: "PUBLISHED", reviewerId: admin.id });
    expect(w.publishedAt).not.toBeNull();
    expect(d.status).toBe("DRAFT");
    expect(l.status).toBe("IN_REVIEW");
  });
});
