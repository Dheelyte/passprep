import { db } from "./db";

/**
 * Publish every question that was IN_REVIEW at `before` (when the admin loaded the page).
 * Questions submitted or edited after that keep waiting, so the admin only publishes what
 * the count they saw included. Returns how many were published.
 */
export async function approveAllWaiting(reviewerId: string, before: Date) {
  const { count } = await db.question.updateMany({
    where: { status: "IN_REVIEW", updatedAt: { lte: before } },
    data: { status: "PUBLISHED", reviewerId, publishedAt: new Date() },
  });
  return count;
}
