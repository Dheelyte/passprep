import { describe, expect, it } from "vitest";
import { CODE_ALPHABET, PARENT_LIMITS, cleanMessage, formatInviteCode, isInviteToken, newInviteCode, normalizeInviteCode, parseGoal } from "@/lib/parent-codes";

describe("invite codes", () => {
  it("are 6 characters from an alphabet without look-alikes (0/O, 1/I/L)", () => {
    for (let i = 0; i < 200; i++) {
      const c = newInviteCode();
      expect(c).toMatch(/^[A-Z2-9]{6}$/);
      for (const ch of c) expect(CODE_ALPHABET).toContain(ch);
    }
    expect(CODE_ALPHABET).not.toMatch(/[01OIL]/);
  });

  it("normalise what people type and reject the rest", () => {
    expect(normalizeInviteCode(" abc-d2f ")).toBe("ABCD2F");
    expect(normalizeInviteCode("ABC D2F")).toBe("ABCD2F");
    expect(normalizeInviteCode("ABCD2")).toBeNull();
    expect(normalizeInviteCode("ABCD0F")).toBeNull(); // 0 is never used
    expect(formatInviteCode("ABCD2F")).toBe("ABC-D2F");
  });

  it("only accept link-token shapes", () => {
    expect(isInviteToken("aB3_-xyzaB3_-xyzaB3_")).toBe(true);
    expect(isInviteToken("short")).toBe(false);
    expect(isInviteToken("../../etc/passwd/xxxxxxxx")).toBe(false);
    expect(isInviteToken(undefined)).toBe(false);
  });
});

describe("goals and messages", () => {
  it("accept goals in range, null to clear, and reject anything else", () => {
    expect(parseGoal(15)).toBe(15);
    expect(parseGoal("20")).toBe(20);
    expect(parseGoal(null)).toBeNull();
    expect(parseGoal("")).toBeNull();
    expect(parseGoal(PARENT_LIMITS.goalMin - 1)).toBeUndefined();
    expect(parseGoal(PARENT_LIMITS.goalMax + 1)).toBeUndefined();
    expect(parseGoal(7.5)).toBeUndefined();
  });

  it("clean messages: trim, collapse spaces, cap length, refuse empty", () => {
    expect(cleanMessage("  Well   done!  ")).toBe("Well done!");
    expect(cleanMessage("x".repeat(500))).toHaveLength(PARENT_LIMITS.messageMax);
    expect(cleanMessage("   ")).toBeNull();
    expect(cleanMessage(42)).toBeNull();
  });
});
