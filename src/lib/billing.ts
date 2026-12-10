import "server-only";
import { appUrl } from "./app-url";
import { randomBytes } from "node:crypto";
import type { BillingMode, PlanCode, Prisma } from "@prisma/client";
import { db } from "./db";
import { disableSubscription, initializeTransaction, verifyTransaction, type PaystackTransaction } from "./paystack";
import { z } from "zod";
import { normalizeEmail } from "./identity";
import { rateLimit } from "./rate-limit";
import { track } from "./events";

const DAY_MS = 86_400_000;
/** Grace after an auto-renew due date, so a slightly late renewal doesn't lock the student out. */
const RENEWAL_GRACE_DAYS = 2;

export function newReference() {
  return `pp_${Date.now().toString(36)}_${randomBytes(6).toString("hex")}`;
}

export async function activePlans() {
  return db.planPrice.findMany({ where: { isActive: true }, orderBy: { amountKobo: "asc" } });
}

/** New period end: extend from the later of now or the current end, so early renewals aren't lost. */
export function extendPeriod(currentEnd: Date | null, periodDays: number, now = new Date()): Date {
  const base = currentEnd && currentEnd > now ? currentEnd : now;
  return new Date(base.getTime() + periodDays * DAY_MS);
}

export async function startCheckout(opts: {
  userId: string;
  plan: PlanCode;
  mode: BillingMode;
  payerEmail: string;
  payLinkId?: string;
  paidById?: string;
}) {
  // Premium is for students only (a parent's own account can't be upgraded by mistake).
  const student = await db.user.findUnique({ where: { id: opts.userId }, select: { role: true } });
  if (student?.role !== "STUDENT") throw new Error("checkout is only for student accounts");
  const price = await db.planPrice.findUnique({ where: { code: opts.plan } });
  if (!price || !price.isActive) throw new Error("Plan not available");
  const autoRenew = opts.mode === "AUTO_RENEW" && !!price.paystackPlan;
  const mode: BillingMode = autoRenew ? "AUTO_RENEW" : "FIXED_PERIOD";
  const reference = newReference();

  await db.payment.create({
    data: {
      reference,
      userId: opts.userId,
      plan: price.code,
      mode,
      amountKobo: price.amountKobo,
      payerEmail: opts.payerEmail,
      payLinkId: opts.payLinkId,
      paidById: opts.paidById,
    },
  });

  const base = await appUrl();
  const init = await initializeTransaction({
    email: opts.payerEmail,
    amountKobo: price.amountKobo,
    reference,
    callbackUrl: `${base}/api/paystack/verify`,
    plan: autoRenew ? price.paystackPlan! : undefined,
    channels: autoRenew ? ["card"] : ["card", "bank_transfer", "ussd", "bank"],
    metadata: { userId: opts.userId, plan: price.code, mode },
  });
  track("checkout_started", opts.userId, { plan: price.code, mode, viaPayLink: !!opts.payLinkId, byParent: !!opts.paidById });
  return init.authorization_url;
}

/**
 * Mark a payment successful and grant access, exactly once.
 * The PENDING→SUCCESS transition is the idempotency guard: verify-callback and
 * webhook can both call this concurrently and only one grants time.
 */
export async function fulfilPayment(tx: PaystackTransaction): Promise<"granted" | "duplicate" | "unknown" | "mismatch"> {
  const payment = await db.payment.findUnique({ where: { reference: tx.reference } });
  if (!payment) return "unknown";
  if (tx.status !== "success") {
    if (payment.status === "PENDING") {
      await db.payment.update({
        where: { id: payment.id },
        data: { status: tx.status === "abandoned" ? "ABANDONED" : "FAILED", raw: tx as unknown as Prisma.InputJsonValue },
      });
    }
    return "mismatch";
  }
  if (tx.amount < payment.amountKobo) return "mismatch";

  const price = await db.planPrice.findUniqueOrThrow({ where: { code: payment.plan } });
  const now = new Date();

  return db.$transaction(async (t) => {
    const flipped = await t.payment.updateMany({
      where: { id: payment.id, status: { not: "SUCCESS" } },
      data: {
        status: "SUCCESS",
        channel: tx.channel,
        paidAt: tx.paid_at ? new Date(tx.paid_at) : now,
        raw: tx as unknown as Prisma.InputJsonValue,
      },
    });
    if (flipped.count === 0) return "duplicate" as const;

    const existing = await t.subscription.findUnique({ where: { userId: payment.userId } });
    const currentPeriodEnd = extendPeriod(existing?.currentPeriodEnd ?? null, price.periodDays, now);
    const data = {
      plan: payment.plan,
      mode: payment.mode,
      status: payment.mode === "AUTO_RENEW" ? ("ACTIVE" as const) : ("NON_RENEWING" as const),
      currentPeriodEnd,
      paystackCustomerCode: tx.customer?.customer_code ?? existing?.paystackCustomerCode,
    };
    await t.subscription.upsert({ where: { userId: payment.userId }, create: { userId: payment.userId, ...data }, update: data });
    track(existing ? "renewal" : "upgrade", payment.userId, { plan: payment.plan, mode: payment.mode, channel: tx.channel });
    return "granted" as const;
  });
}

export async function verifyAndFulfil(reference: string) {
  const tx = await verifyTransaction(reference);
  return { tx, result: await fulfilPayment(tx) };
}

// ---- Webhook handling for auto-renew (card) subscriptions ----

type SubscriptionEvent = {
  subscription_code: string;
  email_token: string;
  status: string;
  next_payment_date: string | null;
  plan: { plan_code: string };
  customer: { customer_code: string; email: string };
};

async function subscriptionByCustomer(customerCode: string) {
  return db.subscription.findFirst({ where: { paystackCustomerCode: customerCode } });
}

export async function onSubscriptionCreate(d: SubscriptionEvent) {
  const sub = await subscriptionByCustomer(d.customer.customer_code);
  // Can arrive before charge.success is processed: fail so Paystack retries later.
  if (!sub) throw new Error(`no subscription yet for customer ${d.customer.customer_code}`);
  await db.subscription.update({
    where: { id: sub.id },
    data: {
      paystackSubscriptionCode: d.subscription_code,
      paystackEmailToken: d.email_token,
      status: "ACTIVE",
      mode: "AUTO_RENEW",
      ...(d.next_payment_date
        ? { currentPeriodEnd: new Date(new Date(d.next_payment_date).getTime() + RENEWAL_GRACE_DAYS * DAY_MS) }
        : {}),
    },
  });
}

/** A recurring charge that Paystack initiated (reference we didn't create). */
export async function onRecurringCharge(tx: PaystackTransaction & { plan?: { plan_code?: string } | null }) {
  const sub = await subscriptionByCustomer(tx.customer.customer_code);
  if (!sub) return;
  const price = await db.planPrice.findUnique({ where: { code: sub.plan } });
  if (!price) return;
  try {
    await db.$transaction([
      db.payment.create({
        data: {
          reference: tx.reference,
          userId: sub.userId,
          plan: sub.plan,
          mode: "AUTO_RENEW",
          amountKobo: tx.amount,
          payerEmail: tx.customer.email,
          channel: tx.channel,
          status: "SUCCESS",
          paidAt: tx.paid_at ? new Date(tx.paid_at) : new Date(),
          raw: tx as unknown as Prisma.InputJsonValue,
        },
      }),
      db.subscription.update({
        where: { id: sub.id },
        data: { status: "ACTIVE", currentPeriodEnd: extendPeriod(sub.currentPeriodEnd, price.periodDays) },
      }),
    ]);
    track("renewal", sub.userId, { plan: sub.plan, mode: "AUTO_RENEW", channel: tx.channel });
  } catch (e) {
    if ((e as { code?: string }).code !== "P2002") throw e; // duplicate webhook → already processed
  }
}

export async function onSubscriptionStatus(d: SubscriptionEvent, status: "NON_RENEWING" | "PAST_DUE" | "EXPIRED") {
  const sub = await db.subscription.findUnique({ where: { paystackSubscriptionCode: d.subscription_code } });
  if (!sub) return;
  await db.subscription.update({ where: { id: sub.id }, data: { status } });
}

// ---- Parent pay links ----

export async function createPayLink(studentId: string) {
  const existing = await db.payLink.findFirst({
    where: { studentId, expiresAt: { gt: new Date(Date.now() + DAY_MS) } },
    orderBy: { createdAt: "desc" },
  });
  if (existing) return existing;
  return db.payLink.create({
    data: { studentId, token: randomBytes(16).toString("base64url"), expiresAt: new Date(Date.now() + 14 * DAY_MS) },
  });
}

// ---- Checkout form (student, pay link, or parent account) ----

const checkoutSchema = z.object({
  plan: z.enum(["MONTHLY", "TERMLY", "YEARLY", "EXAM_PASS"], { message: "Choose a plan" }),
  mode: z.enum(["AUTO_RENEW", "FIXED_PERIOD"]).default("FIXED_PERIOD"),
  email: z.string().trim(),
});

/**
 * Validates the plan form and starts a Paystack checkout for `userId` (always a student).
 * Server-only: callers decide whose Premium it is from the session or a checked link, never from the form.
 */
export async function checkoutFromForm(
  form: FormData,
  ctx: { userId: string; rateKey: string; payLinkId?: string; paidById?: string },
): Promise<{ error: string } | { url: string }> {
  const parsed = checkoutSchema.safeParse({ plan: form.get("plan"), mode: form.get("mode") ?? undefined, email: form.get("email") ?? "" });
  if (!parsed.success) return { error: parsed.error.issues[0].message };
  const email = normalizeEmail(parsed.data.email);
  if (!email) return { error: "Enter a valid email address for the payment receipt." };
  if (!rateLimit(`checkout:${ctx.rateKey}`, 10, 10 * 60_000)) return { error: "Too many attempts. Please wait a few minutes." };
  try {
    const url = await startCheckout({ userId: ctx.userId, plan: parsed.data.plan, mode: parsed.data.mode, payerEmail: email, payLinkId: ctx.payLinkId, paidById: ctx.paidById });
    return { url };
  } catch (e) {
    console.error("checkout failed", e);
    return { error: "We couldn't reach the payment provider. Please try again." };
  }
}

/** Stop a student's card subscription renewing. Premium stays until the paid period ends. */
export async function cancelRenewal(userId: string, by: string): Promise<{ ok: boolean; message: string }> {
  const sub = await db.subscription.findUnique({ where: { userId } });
  if (!sub || sub.mode !== "AUTO_RENEW" || sub.status !== "ACTIVE") return { ok: false, message: "There's no automatic renewal to cancel." };
  if (sub.paystackSubscriptionCode && sub.paystackEmailToken) {
    try {
      await disableSubscription(sub.paystackSubscriptionCode, sub.paystackEmailToken);
    } catch (e) {
      console.error("disable subscription failed", e);
      return { ok: false, message: "We couldn't cancel right now. Please try again in a few minutes." };
    }
  }
  await db.subscription.update({ where: { id: sub.id }, data: { status: "NON_RENEWING" } });
  track("cancel", userId, { plan: sub.plan, by: by === userId ? "student" : "parent" });
  return { ok: true, message: "Automatic renewal cancelled. Premium stays on until the end of the period already paid for." };
}
