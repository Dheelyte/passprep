import type { Metadata } from "next";
import { Suspense } from "react";
import { LogOut } from "lucide-react";
import { logout } from "@/app/actions/auth";
import { requireParent } from "@/lib/parent";
import { Avatar, Card, SkeletonList } from "@/components/ds";
import { SubmitButton } from "@/components/ds/submit-button";
import { ThemeToggle } from "@/components/ds/theme-toggle";

export const metadata: Metadata = { title: "Account" };

export default function ParentAccountPage() {
  return (
    <Suspense fallback={<SkeletonList rows={3} />}>
      <Account />
    </Suspense>
  );
}

async function Account() {
  const parent = await requireParent();
  return (
    <div className="mx-auto max-w-xl space-y-5">
      <Card tone="primary" className="flex items-center gap-4">
        <Avatar name={parent.name} size="lg" />
        <div className="min-w-0">
          <h1 className="truncate text-2xl font-extrabold">{parent.name}</h1>
          <p className="truncate text-sm font-semibold">{parent.phone ?? parent.email}</p>
          <p className="mt-1 text-sm font-bold">Parent / guardian account</p>
        </div>
      </Card>
      <Card as="section" flat className="space-y-1">
        <h2 className="mb-1 text-lg font-extrabold">Settings</h2>
        <div className="flex min-h-12 items-center justify-between border-b-2 border-dashed border-rule">
          <span className="font-semibold">Light / dark mode</span>
          <ThemeToggle />
        </div>
        <form action={logout} className="pt-2">
          <SubmitButton variant="ghost" block icon={<LogOut className="size-5" />}>Log out</SubmitButton>
        </form>
      </Card>
    </div>
  );
}
