import { daysBetween } from "@/lib/time";

/** "Practised today", "Last practised yesterday", "… 5 days ago", "Hasn't practised yet". */
export function lastActive(last: Date | null, today: Date): string {
  if (!last) return "Hasn't practised yet";
  const d = daysBetween(last, today);
  if (d <= 0) return "Practised today";
  if (d === 1) return "Last practised yesterday";
  return `Last practised ${d} days ago`;
}

export const pct = (v: number | null) => (v === null ? "–" : `${Math.round(v * 100)}%`);

export const longDate = (d: Date) => d.toLocaleDateString("en-NG", { day: "numeric", month: "long", year: "numeric" });
