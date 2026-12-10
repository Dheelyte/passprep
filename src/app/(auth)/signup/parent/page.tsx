import type { Metadata } from "next";
import { SignupForm } from "@/components/auth-forms";
import { googleEnabled } from "@/lib/google";
import { ogBase } from "@/lib/site";

export const metadata: Metadata = {
  title: "Parent account",
  description: "Create a free parent or guardian account to follow your child's exam practice, set a daily goal and manage Premium.",
  alternates: { canonical: "/signup/parent" },
  openGraph: { ...ogBase({ withImage: true }), url: "/signup/parent", title: "Create a free parent account" },
};

export default function ParentSignupPage() {
  return (
    <>
      <h1 className="text-4xl font-extrabold">Follow your child&apos;s progress</h1>
      <p className="mb-6 mt-2 font-semibold">
        A free parent or guardian account. See how often they practise and how they&apos;re doing in each subject, set a daily goal, and pay for Premium.
      </p>
      <SignupForm as="parent" google={googleEnabled()} submitLabel="Create parent account" />
      <p className="mt-4 text-sm font-semibold">After you sign up, invite your child or enter the code they sent you.</p>
    </>
  );
}
