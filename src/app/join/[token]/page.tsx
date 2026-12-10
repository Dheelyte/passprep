import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Suspense } from "react";
import { Eye, ShieldCheck } from "lucide-react";
import { getCurrentUser, homeFor } from "@/lib/auth";
import { googleEnabled } from "@/lib/google";
import { inviteByToken } from "@/lib/parent";
import { isInviteToken } from "@/lib/parent-codes";
import { publicName } from "@/lib/leaderboard";
import { acceptInvite, declineInvite } from "@/app/actions/parent";
import { BRAND } from "@/lib/brand";
import { PublicShell } from "@/components/public-shell";
import { SignupForm } from "@/components/auth-forms";
import { ButtonLink, Card, EmptyState, SkeletonList } from "@/components/ds";
import { SubmitButton } from "@/components/ds/submit-button";

export const metadata: Metadata = { title: "Invite", robots: { index: false, follow: false } };

export default function JoinPage({ params, searchParams }: PageProps<"/join/[token]">) {
  return (
    <PublicShell>
      <Suspense fallback={<SkeletonList rows={3} />}>
        <Join params={params} searchParams={searchParams} />
      </Suspense>
    </PublicShell>
  );
}

/** What a linked parent can see. Shown before anyone accepts. */
function Shared({ who }: { who: string }) {
  return (
    <Card tone="paper" className="space-y-2 text-sm">
      <p className="flex items-center gap-2 font-extrabold"><Eye aria-hidden className="size-5" /> What {who} will see</p>
      <ul className="list-inside list-disc space-y-0.5">
        <li>Days practised, streak and daily goal</li>
        <li>Scores, and strong and weak topics in each subject</li>
        <li>Recent practice sets and Premium status</li>
      </ul>
      <p className="flex items-center gap-2 font-semibold"><ShieldCheck aria-hidden className="size-5 shrink-0" /> Not your password, phone number or email. The student can remove a parent any time from Profile.</p>
    </Card>
  );
}

async function Join({ params, searchParams }: { params: PageProps<"/join/[token]">["params"]; searchParams: PageProps<"/join/[token]">["searchParams"] }) {
  const { token } = await params;
  if (!isInviteToken(token)) notFound();
  const [invite, user, sp] = await Promise.all([inviteByToken(token), getCurrentUser(), searchParams]);
  if (!invite) notFound();

  if (invite.usedAt || invite.expiresAt < new Date()) {
    return (
      <EmptyState
        kind="lost"
        title={invite.usedAt ? "This invite has already been used" : "This invite has expired"}
        body="Ask for a new invite. It only takes a second to create one."
        action={user ? <ButtonLink href={homeFor(user.role)}>Go to my account</ButtonLink> : <ButtonLink href="/login">Log in</ButtonLink>}
      />
    );
  }

  const fromStudent = invite.fromRole === "STUDENT";
  const sender = fromStudent ? publicName(invite.student?.name ?? "Your child") : (invite.parent?.name ?? "Your parent");
  const forRole = fromStudent ? "PARENT" : "STUDENT";
  const google = googleEnabled();
  const error = sp.error === "1" ? "This invite couldn't be used. Ask for a new one." : null;

  const heading = fromStudent ? `${sender} wants you to follow their progress` : `${sender} wants to follow your practice`;
  const intro = fromStudent
    ? `${sender} is practising for their exams on ${BRAND.name}. With a free parent account you can see how they're doing, set a daily goal and send encouragement.`
    : `${sender} has invited you to link your ${BRAND.name} account to their parent account. Nothing is shared unless you accept.`;

  // Signed in with the right kind of account: accept (or decline) in one tap.
  if (user && user.role === forRole) {
    return (
      <div className="space-y-5">
        <h1 className="text-3xl font-extrabold">{heading}</h1>
        <p className="font-semibold">{intro}</p>
        {error ? <Card tone="coral" className="text-sm font-bold">{error}</Card> : null}
        {!fromStudent ? <Shared who={sender} /> : null}
        <form action={acceptInvite}>
          <input type="hidden" name="token" value={token} />
          <SubmitButton block size="lg">{fromStudent ? `Follow ${sender}` : "Accept"}</SubmitButton>
        </form>
        {!fromStudent ? (
          <form action={declineInvite}>
            <input type="hidden" name="token" value={token} />
            <SubmitButton variant="ghost" block>No thanks</SubmitButton>
          </form>
        ) : null}
      </div>
    );
  }

  // Signed in with the wrong kind of account.
  if (user) {
    return (
      <EmptyState
        kind="lost"
        title={fromStudent ? "This invite is for a parent or guardian" : "This invite is for a student"}
        body={fromStudent ? "Send this link to your parent so they can open it on their phone." : "Send this link to your child so they can open it on their phone."}
        action={<ButtonLink href={homeFor(user.role)}>Go to my account</ButtonLink>}
      />
    );
  }

  // Signed out: create the right account (which accepts the invite), or log in and come back here.
  return (
    <div className="space-y-5">
      <h1 className="text-3xl font-extrabold">{heading}</h1>
      <p className="font-semibold">{intro}</p>
      {!fromStudent ? <Shared who={sender} /> : null}
      <SignupForm
        google={google}
        as={fromStudent ? "parent" : undefined}
        invite={token}
        source="invite"
        loginHref={`/login?next=${encodeURIComponent(`/join/${token}`)}`}
        submitLabel={fromStudent ? "Create parent account" : "Create account and accept"}
      />
    </div>
  );
}
