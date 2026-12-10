// Pure helpers for parent ↔ student linking (no database), shared by server code and tests.
import { randomInt } from "node:crypto";

export const PARENT_LIMITS = {
  childrenPerParent: 10,
  parentsPerChild: 4,
  inviteDays: 7,
  messagesPerChildPerDay: 10,
  messageMax: 140,
  goalMin: 5,
  goalMax: 100,
} as const;

/** The default daily question goal when no parent has set one. */
export const DEFAULT_DAILY_GOAL = 10;

// No 0/O, 1/I/L: codes are read aloud and typed on phones.
export const CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
export const CODE_LENGTH = 6;

export function newInviteCode(): string {
  let s = "";
  for (let i = 0; i < CODE_LENGTH; i++) s += CODE_ALPHABET[randomInt(CODE_ALPHABET.length)];
  return s;
}

/** "abc-d2f", " ABC D2F " → "ABCD2F". Returns null unless it could be a valid code. */
export function normalizeInviteCode(input: string): string | null {
  const c = input.toUpperCase().replace(/[\s-]/g, "");
  if (c.length !== CODE_LENGTH) return null;
  for (const ch of c) if (!CODE_ALPHABET.includes(ch)) return null;
  return c;
}

/** "ABCD2F" → "ABC-D2F" for display. */
export const formatInviteCode = (c: string) => `${c.slice(0, 3)}-${c.slice(3)}`;

export const isInviteToken = (t: unknown): t is string => typeof t === "string" && /^[\w-]{16,64}$/.test(t);

/** A goal a parent may set: a whole number in range, or null to clear it. */
export function parseGoal(input: unknown): number | null | undefined {
  if (input === null || input === "" || input === undefined) return null;
  const n = Number(input);
  if (!Number.isInteger(n) || n < PARENT_LIMITS.goalMin || n > PARENT_LIMITS.goalMax) return undefined;
  return n;
}

export const ENCOURAGEMENTS = [
  "Well done this week! 👏",
  "Proud of you! 🌟",
  "Keep your streak going! 🔥",
  "Time to practise today 📚",
  "You can do this! 💪",
] as const;

/** Clean a message: trim, collapse whitespace, cap the length. Returns null if empty. */
export function cleanMessage(input: unknown): string | null {
  if (typeof input !== "string") return null;
  const s = input.replace(/\s+/g, " ").trim().slice(0, PARENT_LIMITS.messageMax);
  return s.length ? s : null;
}
