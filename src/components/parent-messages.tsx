"use client";

import { useState, useTransition } from "react";
import { Heart } from "lucide-react";
import { markMessagesRead } from "@/app/actions/parent";
import { Button } from "./ds/button";

export type ParentNote = { id: string; body: string; from: string; when: string };

/** Unread encouragement from a parent, on the student's dashboard. */
export function ParentMessages({ notes }: { notes: ParentNote[] }) {
  const [hidden, setHidden] = useState(false);
  const [pending, start] = useTransition();
  if (hidden || notes.length === 0) return null;
  return (
    <section aria-labelledby="pm-h" className="sticker anim-rise space-y-3 bg-card p-4">
      <h2 id="pm-h" className="flex items-center gap-2 text-lg font-extrabold">
        <Heart aria-hidden className="size-5 fill-coral text-coral" /> {notes.length === 1 ? "A message for you" : "Messages for you"}
      </h2>
      <ul className="space-y-2">
        {notes.map((n) => (
          <li key={n.id} className="rounded-[var(--r-md)] border-2 border-line bg-paper-2 px-3 py-2">
            <p className="font-semibold">{n.body}</p>
            <p className="mt-0.5 text-xs font-bold text-ink-2">{n.from} · {n.when}</p>
          </li>
        ))}
      </ul>
      <Button
        variant="secondary"
        size="sm"
        loading={pending}
        onClick={() =>
          start(async () => {
            await markMessagesRead();
            setHidden(true);
          })
        }
      >
        Thanks!
      </Button>
    </section>
  );
}
