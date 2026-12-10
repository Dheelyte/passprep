"use client";

import { useActionState } from "react";
import { Link2 } from "lucide-react";
import { redeemCode } from "@/app/actions/parent";
import { Button } from "./ds/button";
import { Field, FormError, Input } from "./ds/field";

/** Enter a 6-character invite code from the other side (parent ↔ student). */
export function LinkCodeForm({ label, hint }: { label: string; hint?: string }) {
  const [state, action, pending] = useActionState(redeemCode, undefined);
  return (
    <form action={action} className="space-y-3">
      <FormError message={state?.error} />
      {state?.ok ? <p role="status" className="rounded-[var(--r-md)] border-2 border-line bg-ok-soft px-3 py-2 text-sm font-bold">{state.ok}</p> : null}
      <Field id="code" label={label} hint={hint}>
        <Input
          id="code"
          name="code"
          required
          autoComplete="off"
          autoCapitalize="characters"
          spellCheck={false}
          maxLength={9}
          placeholder="ABC-D2F"
          className="num uppercase tracking-[0.15em]"
          aria-describedby={hint ? "code-hint" : undefined}
        />
      </Field>
      <Button type="submit" variant="secondary" block loading={pending} icon={<Link2 className="size-5" />}>
        {pending ? "Linking…" : "Link account"}
      </Button>
    </form>
  );
}
