import type { Metadata } from "next";
import Link from "next/link";
import { Suspense } from "react";
import { ArrowLeft, Check, CircleAlert, Trophy } from "lucide-react";
import { childOf, childReport, requireParent } from "@/lib/parent";
import { planViews } from "@/lib/plans";
import { FREE_DAILY_LIMIT, premiumForEveryone } from "@/lib/entitlements";
import { CLASS_LABEL, subjectScope } from "@/lib/subjects";
import { checkoutForChild, unlinkChild } from "@/app/actions/parent";
import { Avatar, Card, Chip, Flame, SkeletonDashboard } from "@/components/ds";
import { SubmitButton } from "@/components/ds/submit-button";
import { AccuracyBar, MasteryChip } from "@/components/mastery";
import { PlanPicker } from "@/components/plan-picker";
import { StreakCalendar } from "@/components/streak-calendar";
import { SubjectIcon } from "@/components/subject-icon";
import { CancelChildRenewal, Encourage, GoalSetter } from "@/components/parent-actions";
import { lastActive, longDate, pct } from "../../format";

export const metadata: Metadata = { title: "Progress" };

const PLAN: Record<string, string> = { MONTHLY: "Monthly", TERMLY: "Per term", YEARLY: "Yearly", EXAM_PASS: "Exam season pass" };
const weekday = (d: Date) => d.toLocaleDateString("en-NG", { weekday: "short", timeZone: "UTC" });

export default function ChildPage({ params, searchParams }: PageProps<"/parent/children/[id]">) {
  return (
    <Suspense fallback={<SkeletonDashboard />}>
      <Child params={params} searchParams={searchParams} />
    </Suspense>
  );
}

async function Child({ params, searchParams }: { params: PageProps<"/parent/children/[id]">["params"]; searchParams: PageProps<"/parent/children/[id]">["searchParams"] }) {
  const parent = await requireParent();
  const { id } = await params;
  const child = await childOf(parent.id, id);
  const [r, sp] = await Promise.all([childReport(parent.id, child), searchParams]);
  const first = child.name.split(" ")[0];
  const sub = child.subscription;
  const testMode = premiumForEveryone();
  const autoRenewing = sub?.mode === "AUTO_RENEW" && sub.status === "ACTIVE";
  const weak = r.progress.flatMap((p) => p.topics.filter((t) => t.mastery === "weak").map((t) => ({ ...t, subject: p.subject.name })));
  const strong = r.progress.flatMap((p) => p.topics.filter((t) => t.mastery === "strong").map((t) => ({ ...t, subject: p.subject.name })));

  return (
    <div className="space-y-5">
      <Link href="/parent" className="inline-flex items-center gap-1 text-sm font-bold underline decoration-primary decoration-2 underline-offset-2">
        <ArrowLeft aria-hidden className="size-4" /> All children
      </Link>

      {sp.linked === "1" ? (
        <Card tone="ok" className="flex items-center gap-2 text-sm font-bold">
          <Check aria-hidden className="size-5" strokeWidth={3} /> You&apos;re now following {first}&apos;s progress.
        </Card>
      ) : null}

      {/* Header: who, and today at a glance */}
      <header className="bleed -mt-5 border-b-2 border-line bg-sun pb-6 pt-5 text-on-fill md:-mt-8">
        <div className="flex items-center gap-3">
          <Avatar name={child.name} size="lg" />
          <div className="min-w-0">
            <h1 className="truncate text-3xl font-extrabold">{child.name}</h1>
            <p className="mt-1 flex flex-wrap gap-1.5">
              {child.classLevel ? <Chip className="text-ink">{CLASS_LABEL[child.classLevel]}</Chip> : null}
              {child.exams.map((e) => <Chip key={e} className="text-ink">{e}</Chip>)}
              {r.premium ? <Chip tone="grape">Premium</Chip> : null}
            </p>
          </div>
        </div>
        <p className="mt-3 font-bold">{lastActive(child.lastActiveDate, r.day.today)}</p>
        <div className="mt-4 grid grid-cols-2 gap-2.5 sm:grid-cols-4">
          <div className="flex items-center gap-2 border-2 border-line bg-card px-3 py-3 text-ink shadow-sticker [border-radius:var(--r-sticker)]">
            <Flame days={r.day.streak} size={34} />
            <div>
              <p className="num text-3xl">{r.day.streak}</p>
              <p className="text-xs font-bold text-ink-2">day streak</p>
            </div>
          </div>
          {[
            { k: "Today", v: `${r.day.answeredToday}/${r.day.goal}` },
            { k: "This week", v: r.week.answered.toLocaleString("en-NG") },
            { k: "Accuracy this week", v: pct(r.week.accuracy) },
          ].map((s) => (
            <div key={s.k} className="flex flex-col-reverse justify-center border-2 border-line bg-card px-3 py-3 text-ink shadow-sticker [border-radius:var(--r-sticker)]">
              <p className="text-xs font-bold text-ink-2">{s.k}</p>
              <p className="num text-3xl">{s.v}</p>
            </div>
          ))}
        </div>
      </header>

      <div className="grid grid-cols-1 items-start gap-5 lg:grid-cols-2">
        {/* This week */}
        <Card as="section" aria-labelledby="week-h" className="space-y-4">
          <h2 id="week-h" className="text-lg font-extrabold">This week</h2>
          <ol className="grid grid-cols-7 gap-1.5 text-center" aria-label={`Daily goal of ${r.day.goal} questions over the last 7 days`}>
            {r.last7.map((d) => (
              <li key={d.date.toISOString()} className="space-y-1">
                <span className="block text-[11px] font-bold text-ink-2">{weekday(d.date)}</span>
                <span
                  className={`mx-auto grid size-9 place-items-center rounded-full border-2 border-line text-xs font-extrabold ${d.met ? "bg-ok text-on-fill" : d.answered ? "bg-sun-soft" : "bg-card"}`}
                  aria-label={`${weekday(d.date)}: ${d.answered} answered${d.met ? ", goal met" : ""}`}
                >
                  {d.met ? <Check aria-hidden className="size-4" strokeWidth={3} /> : d.answered || "–"}
                </span>
              </li>
            ))}
          </ol>
          <p className="flex items-center gap-2 text-sm font-semibold">
            <Trophy aria-hidden className="size-5 shrink-0" />
            {r.week.rank
              ? `${r.week.points.toLocaleString("en-NG")} points · ${ordinal(r.week.rank.rank)} of ${r.week.rank.of} on this week's leaderboard`
              : "No points yet this week. The leaderboard resets every Monday."}
          </p>
        </Card>

        <Card as="section" aria-labelledby="cal-h">
          <h2 id="cal-h" className="mb-3 text-lg font-extrabold">Practice in the last five weeks</h2>
          <StreakCalendar from={r.calendar.from} today={r.calendar.today} active={r.calendar.active} label={`Days ${first} practised in the last five weeks`} />
        </Card>
      </div>

      {/* Subjects */}
      <section aria-labelledby="subj-h" className="space-y-3">
        <h2 id="subj-h" className="text-xl font-extrabold">Subjects</h2>
        {weak.length || strong.length ? (
          <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
            <Card tone="paper" className="space-y-2">
              <h3 className="flex items-center gap-2 font-extrabold"><CircleAlert aria-hidden className="size-5" /> Needs work</h3>
              {weak.length ? (
                <ul className="space-y-1 text-sm">{weak.slice(0, 6).map((t) => <li key={t.topicId}><strong>{t.name}</strong> · {t.subject} · {pct(t.accuracy)}</li>)}</ul>
              ) : <p className="text-sm">Nothing yet. Keep it up!</p>}
            </Card>
            <Card tone="paper" className="space-y-2">
              <h3 className="flex items-center gap-2 font-extrabold"><Check aria-hidden className="size-5" strokeWidth={3} /> Strong</h3>
              {strong.length ? (
                <ul className="space-y-1 text-sm">{strong.slice(0, 6).map((t) => <li key={t.topicId}><strong>{t.name}</strong> · {t.subject} · {pct(t.accuracy)}</li>)}</ul>
              ) : <p className="text-sm">Topics show here once {first} gets most answers right.</p>}
            </Card>
          </div>
        ) : null}
        <div className="grid grid-cols-1 items-start gap-4 lg:grid-cols-2">
          {r.progress.map(({ subject, topics, detail }) => {
            const tried = topics.filter((t) => t.attempts > 0);
            return (
              <Card key={subject.id} as="article" data-subject={subjectScope(subject.slug)} className="space-y-3">
                <h3 className="flex items-center gap-2 text-lg font-extrabold">
                  <span className="grid size-8 place-items-center rounded-full border-2 border-line bg-subj text-on-subj"><SubjectIcon slug={subject.slug} className="size-4" /></span>
                  {subject.name}
                </h3>
                {tried.length ? (
                  <ul className="space-y-2.5">
                    {tried.map((t) => (
                      <li key={t.topicId} className="space-y-1">
                        <div className="flex min-w-0 items-center justify-between gap-2">
                          <span className="truncate text-sm font-bold">{t.name}</span>
                          <MasteryChip mastery={t.mastery} />
                        </div>
                        <AccuracyBar accuracy={t.accuracy} label={`${t.name} accuracy`} />
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-sm">No practice in {subject.name} yet.</p>
                )}
                {detail && detail.missed.length ? (
                  <div className="border-t-2 border-dashed border-rule pt-3 text-sm">
                    <p className="font-bold">Most missed topics</p>
                    <ul className="mt-1 list-inside list-disc">
                      {[...new Map(detail.missed.map((m) => [m.topic, m])).values()].slice(0, 3).map((m) => <li key={m.topic}>{m.topic}</li>)}
                    </ul>
                  </div>
                ) : null}
              </Card>
            );
          })}
        </div>
        {!r.premium && r.progress.length ? (
          <p className="text-sm font-semibold">With Premium you also see {first}&apos;s most-missed topics.</p>
        ) : null}
      </section>

      {/* Recent practice */}
      <Card as="section" aria-labelledby="recent-h">
        <h2 id="recent-h" className="mb-3 text-lg font-extrabold">Recent practice</h2>
        {r.recent.length ? (
          <ul className="divide-y-2 divide-dashed divide-rule">
            {r.recent.map((s) => (
              <li key={s.id} className="flex items-center justify-between gap-3 py-2.5">
                <span className="min-w-0">
                  <span className="block truncate font-bold">{s.topic.name}</span>
                  <span className="text-xs font-semibold text-ink-2">{s.topic.subject.name} · {s.startedAt.toLocaleDateString("en-NG", { day: "numeric", month: "short" })}{s.finishedAt ? "" : " · not finished"}</span>
                </span>
                <span className="num shrink-0 text-lg">{s.correct}/{s.answered}</span>
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-sm">{first} hasn&apos;t practised yet. A daily goal and a kind message can help them start.</p>
        )}
      </Card>

      <div className="grid grid-cols-1 items-start gap-5 lg:grid-cols-2">
        <Card as="section" aria-labelledby="goal-h" className="space-y-3">
          <h2 id="goal-h" className="text-lg font-extrabold">Daily goal</h2>
          <p className="text-sm">{first} sees this goal on their dashboard as &ldquo;Goal from your parent&rdquo;.</p>
          <GoalSetter childId={child.id} goal={child.dailyGoal ?? r.day.goal} isCustom={child.dailyGoal != null} freeLimit={r.premium ? null : FREE_DAILY_LIMIT} />
        </Card>

        <Card as="section" aria-labelledby="enc-h" className="space-y-3">
          <h2 id="enc-h" className="text-lg font-extrabold">Send encouragement</h2>
          <p className="text-sm">Your message appears on {first}&apos;s dashboard next time they open the app.</p>
          <Encourage childId={child.id} firstName={first} />
          {r.messages.length ? (
            <div className="border-t-2 border-dashed border-rule pt-3">
              <h3 className="mb-1 text-sm font-extrabold">Recently sent</h3>
              <ul className="space-y-1 text-sm">
                {r.messages.map((m) => (
                  <li key={m.id} className="flex items-start justify-between gap-3">
                    <span className="min-w-0 break-words">{m.body}</span>
                    <span className="shrink-0 text-xs font-bold text-ink-2">{m.readAt ? "Seen" : "Not seen yet"}</span>
                  </li>
                ))}
              </ul>
            </div>
          ) : null}
        </Card>
      </div>

      {/* Premium */}
      <Card as="section" aria-labelledby="prem-h" id="premium" className="scroll-mt-20 space-y-4">
        <h2 id="prem-h" className="text-xl font-extrabold">Premium for {first}</h2>
        {testMode ? (
          <p className="text-sm"><strong>Premium (test mode).</strong> Every account has Premium because PREMIUM_FOR_EVERYONE is on.</p>
        ) : r.premium && sub ? (
          <p className="text-sm">
            <strong>{PLAN[sub.plan]}</strong>, {autoRenewing ? `renews on ${longDate(sub.currentPeriodEnd)}` : `ends on ${longDate(sub.currentPeriodEnd)}`}.
            {autoRenewing ? "" : " Paying again adds more time on top."}
          </p>
        ) : (
          <p className="text-sm">
            {first} is on the free plan: {FREE_DAILY_LIMIT} questions a day.{sub ? ` Premium ended on ${longDate(sub.currentPeriodEnd)}.` : ""} Premium gives unlimited practice, every video solution and detailed progress.
          </p>
        )}
        {autoRenewing && !testMode ? (
          <CancelChildRenewal childId={child.id} firstName={first} />
        ) : testMode ? null : (
          <Suspense fallback={null}>
            <ChildPlans childId={child.id} email={parent.email} />
          </Suspense>
        )}
      </Card>

      {/* Settings */}
      <Card as="section" aria-labelledby="link-h" flat className="space-y-2">
        <h2 id="link-h" className="text-lg font-extrabold">Following {first}</h2>
        <p className="text-sm">Linked since {longDate(child.linkedAt)}. {first} can also remove you from their Profile.</p>
        <details className="group">
          <summary className="btn-ghost min-h-10 cursor-pointer px-2.5 font-bold">Stop following {first}</summary>
          <form action={unlinkChild} className="mt-2 space-y-2 rounded-[var(--r-md)] border-2 border-line bg-oops-soft p-3">
            <input type="hidden" name="childId" value={child.id} />
            <p className="text-sm font-semibold">You&apos;ll stop seeing {first}&apos;s progress. To follow again, you&apos;ll need a new invite.</p>
            <SubmitButton variant="danger" size="sm">Yes, stop following</SubmitButton>
          </form>
        </details>
      </Card>
    </div>
  );
}

async function ChildPlans({ childId, email }: { childId: string; email: string | null }) {
  const plans = await planViews();
  return <PlanPicker plans={plans} action={checkoutForChild} childId={childId} defaultEmail={email} submitLabel="Pay for Premium" />;
}

function ordinal(n: number) {
  const s = ["th", "st", "nd", "rd"];
  const v = n % 100;
  return `${n}${s[(v - 20) % 10] ?? s[v] ?? s[0]}`;
}
