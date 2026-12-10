import type { Metadata } from "next";
import Link from "next/link";
import { User, Users } from "lucide-react";
import { Logo } from "@/components/logo";
import { ThemeToggle } from "@/components/ds/theme-toggle";

// Parent area: private, so keep it out of search results.
export const metadata: Metadata = { title: { default: "Parent dashboard", template: "%s · Parent" }, robots: { index: false, follow: false } };

export default function ParentLayout({ children }: LayoutProps<"/parent">) {
  return (
    <div className="app-column flex min-w-0 flex-1 flex-col">
      <header className="sticky top-0 z-30 border-b-2 border-line bg-paper">
        <div className="mx-auto flex h-14 max-w-5xl items-center justify-between gap-2 px-4 md:px-8">
          <Logo href="/parent" />
          <nav aria-label="Parent" className="flex items-center gap-1">
            <Link href="/parent" className="btn-ghost min-h-10 gap-1.5 px-2.5 font-display text-sm font-bold">
              <Users aria-hidden className="size-5" /> <span className="max-sm:sr-only">Children</span>
            </Link>
            <Link href="/parent/account" className="btn-ghost min-h-10 gap-1.5 px-2.5 font-display text-sm font-bold">
              <User aria-hidden className="size-5" /> <span className="max-sm:sr-only">Account</span>
            </Link>
            <ThemeToggle />
          </nav>
        </div>
      </header>
      <main className="mx-auto w-full max-w-5xl flex-1 px-4 pb-16 pt-5 md:px-8 md:pt-8">{children}</main>
    </div>
  );
}
