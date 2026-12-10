"use client";

import { useState, useTransition } from "react";
import { Copy, MessageCircle, Share2 } from "lucide-react";
import { createLinkInvite } from "@/app/actions/parent";
import type { InviteView } from "@/lib/parent";
import { BRAND } from "@/lib/brand";
import { Button, buttonClass } from "./ds/button";

/**
 * Creates (or reuses) a link + 6-character code and shares it on WhatsApp.
 * Students invite a parent; parents invite their child. The other side must accept.
 */
export function InviteShare({ from, firstName, initial = null }: { from: "STUDENT" | "PARENT"; firstName: string; initial?: InviteView | null }) {
  const [invite, setInvite] = useState<InviteView | null>(initial);
  const [error, setError] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);
  const [pending, start] = useTransition();

  const message = (i: InviteView) =>
    from === "STUDENT"
      ? `Hi! I'm practising for my exams on ${BRAND.name}. Follow my progress here: ${i.url} (or enter code ${i.code} on your ${BRAND.name} parent account). - ${firstName}`
      : `Hi! I'd like to follow your exam practice on ${BRAND.name}. Open this link to accept: ${i.url} (or enter code ${i.code} on your Profile page). - ${firstName}`;

  if (!invite) {
    return (
      <div className="space-y-2">
        <Button
          variant="secondary"
          block
          loading={pending}
          icon={<Share2 className="size-5" />}
          onClick={() =>
            start(async () => {
              try {
                setInvite(await createLinkInvite());
                setError(null);
              } catch {
                setError("We couldn't create an invite. Please try again.");
              }
            })
          }
        >
          {pending ? "Creating invite…" : from === "STUDENT" ? "Invite a parent or guardian" : "Invite your child"}
        </Button>
        {error ? <p role="alert" className="text-sm font-bold text-oops-ink">{error}</p> : null}
      </div>
    );
  }

  const days = invite.daysLeft;
  return (
    <div className="space-y-3">
      <div className="rounded-[var(--r-md)] border-2 border-dashed border-line bg-paper-2 px-3 py-3 text-center">
        <p className="text-xs font-bold text-ink-2">Invite code</p>
        <p className="num mt-1 select-all text-3xl tracking-[0.2em]" aria-label={`Invite code ${invite.code.split("").join(" ")}`}>{invite.code}</p>
      </div>
      <div className="grid grid-cols-2 gap-2">
        <a className={buttonClass({ variant: "primary" })} href={`https://wa.me/?text=${encodeURIComponent(message(invite))}`} target="_blank" rel="noopener noreferrer">
          <MessageCircle aria-hidden className="size-5" /> WhatsApp
        </a>
        <Button
          variant="secondary"
          icon={<Copy className="size-5" />}
          onClick={async () => {
            try {
              if (navigator.share) await navigator.share({ text: message(invite) });
              else {
                await navigator.clipboard.writeText(message(invite));
                setCopied(true);
              }
            } catch {
              /* share cancelled */
            }
          }}
        >
          {copied ? "Copied!" : "Share / copy"}
        </Button>
      </div>
      <p className="muted text-xs">
        Works once, for {days} more day{days === 1 ? "" : "s"}.{" "}
        {from === "STUDENT" ? "Your parent will see your practice, scores and progress. You can remove them any time." : "Nothing is shared until your child accepts."}
      </p>
    </div>
  );
}
