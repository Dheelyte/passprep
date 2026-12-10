"use client";

import { useState, useTransition } from "react";
import { Check, Minus, Plus, Send } from "lucide-react";
import { cancelChildRenewal, sendEncouragement, setDailyGoal } from "@/app/actions/parent";
import { ENCOURAGEMENTS, PARENT_LIMITS } from "@/lib/parent-codes";
import { Button } from "./ds/button";
import { Textarea } from "./ds/field";
import { Sheet } from "./ds/sheet";
import { cn } from "./ds/cn";

function Status({ msg }: { msg: { ok: boolean; message: string } | null }) {
  if (!msg) return null;
  return (
    <p role="status" className={cn("text-sm font-bold", msg.ok ? "text-ok-ink" : "text-oops-ink")}>
      {msg.message}
    </p>
  );
}

/** Stepper for the child's daily question goal. */
export function GoalSetter({ childId, goal, isCustom, freeLimit }: { childId: string; goal: number; isCustom: boolean; freeLimit: number | null }) {
  const [value, setValue] = useState(goal);
  const [msg, setMsg] = useState<{ ok: boolean; message: string } | null>(null);
  const [pending, start] = useTransition();
  const step = (d: number) => setValue((v) => Math.min(PARENT_LIMITS.goalMax, Math.max(PARENT_LIMITS.goalMin, v + d)));
  const save = (g: number | null) =>
    start(async () => {
      setMsg(await setDailyGoal(childId, g));
    });

  return (
    <div className="space-y-3">
      <div className="flex items-center justify-center gap-3">
        <Button variant="secondary" size="sm" aria-label="Fewer questions" onClick={() => step(-5)} disabled={value <= PARENT_LIMITS.goalMin}>
          <Minus className="size-5" />
        </Button>
        <p className="min-w-24 text-center">
          <span className="num block text-4xl" aria-live="polite">{value}</span>
          <span className="text-xs font-bold text-ink-2">questions a day</span>
        </p>
        <Button variant="secondary" size="sm" aria-label="More questions" onClick={() => step(5)} disabled={value >= PARENT_LIMITS.goalMax}>
          <Plus className="size-5" />
        </Button>
      </div>
      {freeLimit !== null && value > freeLimit ? (
        <p className="text-xs font-semibold text-ink-2">On the free plan your child can answer {freeLimit} a day, so their goal will show as {freeLimit} until they have Premium.</p>
      ) : null}
      <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
        <Button block loading={pending} icon={<Check className="size-5" />} onClick={() => save(value)}>Save goal</Button>
        {isCustom ? <Button variant="ghost" block disabled={pending} onClick={() => save(null)}>Use the default</Button> : null}
      </div>
      <Status msg={msg} />
    </div>
  );
}

/** One-tap encouragement chips + a short custom message. */
export function Encourage({ childId, firstName }: { childId: string; firstName: string }) {
  const [text, setText] = useState("");
  const [msg, setMsg] = useState<{ ok: boolean; message: string } | null>(null);
  const [pending, start] = useTransition();
  const send = (body: string) =>
    start(async () => {
      const r = await sendEncouragement(childId, body);
      setMsg(r);
      if (r.ok) setText("");
    });

  return (
    <div className="space-y-3">
      <ul className="flex flex-wrap gap-2" aria-label="Quick messages">
        {ENCOURAGEMENTS.map((e) => (
          <li key={e}>
            <button type="button" disabled={pending} onClick={() => send(e)} className="pressable rounded-full border-2 border-line bg-card px-3 py-1.5 text-sm font-bold shadow-sticker-sm disabled:opacity-60">
              {e}
            </button>
          </li>
        ))}
      </ul>
      <form
        onSubmit={(ev) => {
          ev.preventDefault();
          send(text);
        }}
        className="space-y-2"
      >
        <label htmlFor="enc" className="block text-sm font-bold">Or write your own</label>
        <Textarea id="enc" rows={2} maxLength={PARENT_LIMITS.messageMax} value={text} onChange={(e) => setText(e.target.value)} placeholder={`e.g. Great work on algebra, ${firstName}!`} />
        <div className="flex items-center justify-between gap-3">
          <span className="text-xs font-semibold text-ink-2">{text.length}/{PARENT_LIMITS.messageMax}</span>
          <Button type="submit" size="sm" loading={pending} disabled={!text.trim()} icon={<Send className="size-4" />}>Send</Button>
        </div>
      </form>
      <Status msg={msg} />
    </div>
  );
}

export function CancelChildRenewal({ childId, firstName }: { childId: string; firstName: string }) {
  const [msg, setMsg] = useState<string | null>(null);
  const [open, setOpen] = useState(false);
  const [pending, start] = useTransition();
  if (msg) return <p role="status" className="text-sm font-semibold">{msg}</p>;
  return (
    <>
      <Button variant="secondary" block onClick={() => setOpen(true)}>Cancel automatic renewal</Button>
      <Sheet open={open} onClose={() => setOpen(false)} title="Cancel renewal?">
        <p className="mb-4">{firstName} keeps Premium until the end of the period already paid for. After that they go back to the free plan. Their progress stays.</p>
        <div className="grid gap-2">
          <Button variant="secondary" block onClick={() => setOpen(false)}>Keep Premium</Button>
          <Button
            variant="danger"
            block
            loading={pending}
            onClick={() =>
              start(async () => {
                setMsg((await cancelChildRenewal(childId)).message);
                setOpen(false);
              })
            }
          >
            Yes, cancel renewal
          </Button>
        </div>
      </Sheet>
    </>
  );
}
