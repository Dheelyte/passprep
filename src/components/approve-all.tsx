"use client";
import { useState } from "react";
import { approveAllInReview } from "@/app/actions/admin";
import { Button } from "./ds/button";
import { SubmitButton } from "./ds/submit-button";

/**
 * Admin-only bulk approve, with a confirm step. `before` is when the page was rendered:
 * only questions already waiting then are published, so anything submitted after the
 * admin looked at the count stays in the queue.
 */
export function ApproveAll({ count, before, from }: { count: number; before: string; from: "/admin" | "/admin/review" }) {
  const [confirming, setConfirming] = useState(false);
  if (count === 0) return null;
  const label = `${count} question${count === 1 ? "" : "s"}`;

  if (!confirming) {
    return (
      <Button type="button" variant="secondary" size="sm" onClick={() => setConfirming(true)}>
        Approve all ({count})
      </Button>
    );
  }
  return (
    <form action={approveAllInReview} className="flex flex-wrap items-center gap-2">
      <input type="hidden" name="before" value={before} />
      <input type="hidden" name="from" value={from} />
      <span className="text-sm">Publish {label} without reviewing each one? Students will see them straight away.</span>
      <Button type="button" variant="ghost" size="sm" onClick={() => setConfirming(false)}>
        Cancel
      </Button>
      <SubmitButton size="sm" pendingLabel="Publishing…">
        Yes, publish {label}
      </SubmitButton>
    </form>
  );
}
