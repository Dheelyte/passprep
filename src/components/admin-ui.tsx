import type { ReactNode } from "react";
export { SkeletonList } from "./ds/skeleton";
export { FormError } from "./ds/field";

/** Admin page header: calm and compact (no game styling in staff tools). */
export function PageHeader({ title, subtitle, action }: { title: string; subtitle?: ReactNode; action?: ReactNode }) {
  return (
    <header className="mb-5 flex items-start justify-between gap-3">
      <div>
        <h1 className="text-2xl font-extrabold">{title}</h1>
        {subtitle ? <p className="muted mt-1 text-sm">{subtitle}</p> : null}
      </div>
      {action}
    </header>
  );
}

/** Result of a bulk approve, read from ?approved=n. */
export function ApprovedNotice({ approved }: { approved?: string | string[] }) {
  const n = Number(Array.isArray(approved) ? approved[0] : approved);
  if (!Number.isInteger(n) || n < 0) return null;
  return (
    <p role="status" className="card text-sm">
      {n === 0 ? "No questions were waiting, so nothing was published." : `Published ${n} question${n === 1 ? "" : "s"}.`}
    </p>
  );
}
