import type { Metadata } from "next";
import { Suspense } from "react";
import { ChevronRight, Hourglass } from "lucide-react";
import { inviteView, requireParent, myChildren, pendingInvites } from "@/lib/parent";
import { CLASS_LABEL } from "@/lib/subjects";
import { Avatar, Card, CardLink, Chip, Flame, ProgressRing, SkeletonList } from "@/components/ds";
import { InviteShare } from "@/components/invite-share";
import { LinkCodeForm } from "@/components/link-code-form";
import { lastActive } from "./format";

export const metadata: Metadata = { title: "Your children" };

export default function ParentHome({ searchParams }: PageProps<"/parent">) {
  return (
    <Suspense fallback={<SkeletonList rows={4} />}>
      <Home searchParams={searchParams} />
    </Suspense>
  );
}

async function Home({ searchParams }: { searchParams: PageProps<"/parent">["searchParams"] }) {
  const parent = await requireParent();
  const [children, pending, sp] = await Promise.all([myChildren(parent.id), pendingInvites(parent.id), searchParams]);
  const first = parent.name.split(" ")[0];
  const openInvite = pending[0] ? await inviteView(pending[0]) : null;

  return (
    <div className="space-y-6">
      <header>
        <h1 className="text-3xl font-extrabold">Hi {first}</h1>
        <p className="mt-1 font-semibold">
          {children.length === 0 ? "Link your child's account to follow their exam practice." : children.length === 1 ? "Here's how your child is doing." : "Here's how your children are doing."}
        </p>
      </header>

      {sp.invite === "failed" ? (
        <Card tone="coral" className="text-sm font-semibold">That invite couldn&apos;t be used (it may have expired). Ask your child for a new code, or invite them below.</Card>
      ) : null}

      {children.length ? (
        <ul className="grid grid-cols-1 gap-4 md:grid-cols-2">
          {children.map(({ student: s, day, premium }) => {
            const met = day.answeredToday >= day.goal;
            return (
              <li key={s.id}>
                <CardLink href={`/parent/children/${s.id}`} className="block space-y-4">
                  <div className="flex items-center gap-3">
                    <Avatar name={s.name} size="lg" />
                    <div className="min-w-0 flex-1">
                      <h2 className="truncate text-xl font-extrabold">{s.name}</h2>
                      <p className="mt-1 flex flex-wrap gap-1.5">
                        {s.classLevel ? <Chip tone="sun">{CLASS_LABEL[s.classLevel]}</Chip> : null}
                        {premium ? <Chip tone="grape">Premium</Chip> : <Chip>Free plan</Chip>}
                      </p>
                    </div>
                    <ChevronRight aria-hidden className="size-6 shrink-0" />
                  </div>
                  <div className="grid grid-cols-2 gap-3">
                    <div className="flex items-center gap-2">
                      <Flame days={day.streak} size={34} />
                      <span>
                        <span className="num block text-2xl">{day.streak}</span>
                        <span className="text-xs font-bold text-ink-2">day streak</span>
                      </span>
                    </div>
                    <div className="flex items-center gap-2">
                      <ProgressRing value={day.answeredToday / day.goal} size={44} stroke={6} tone={met ? "ok" : "primary"} label={`${day.answeredToday} of ${day.goal} questions today`}>
                        <span className="num text-xs">{Math.min(day.answeredToday, 99)}</span>
                      </ProgressRing>
                      <span className="min-w-0 text-xs font-bold text-ink-2">
                        <span className="block text-sm text-ink">{met ? "Goal met today" : `${day.answeredToday}/${day.goal} today`}</span>
                        {lastActive(s.lastActiveDate, day.today)}
                      </span>
                    </div>
                  </div>
                </CardLink>
              </li>
            );
          })}
        </ul>
      ) : null}

      <div className="grid grid-cols-1 items-start gap-5 md:grid-cols-2">
        <Card as="section" aria-labelledby="invite-h" className="space-y-3">
          <h2 id="invite-h" className="text-xl font-extrabold">{children.length ? "Add another child" : "Invite your child"}</h2>
          <p className="text-sm">Send your child a link on WhatsApp. Once they accept, you&apos;ll see their progress here.</p>
          <InviteShare from="PARENT" firstName={first} initial={openInvite} />
          {pending.length ? (
            <p className="flex items-center gap-2 text-sm font-bold text-ink-2">
              <Hourglass aria-hidden className="size-4" /> Waiting for your child to accept
            </p>
          ) : null}
        </Card>
        <Card as="section" aria-labelledby="code-h" className="space-y-3">
          <h2 id="code-h" className="text-xl font-extrabold">Have a code from your child?</h2>
          <p className="text-sm">Your child can create one under Profile → Parents and guardians.</p>
          <LinkCodeForm label="Invite code" />
        </Card>
      </div>
    </div>
  );
}
