"use client";
import Link from "next/link";
import { useStore } from "@/lib/store";

export default function Navbar() {
  const { credits, user } = useStore();
  return (
    <nav className="border-b border-slate-800 bg-slate-900/50 backdrop-blur sticky top-0 z-40">
      <div className="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
        <Link href="/" className="text-xl font-bold bg-gradient-to-r from-violet-400 to-cyan-400 bg-clip-text text-transparent">
          🎥 Video AI Studio
        </Link>
        <div className="flex items-center gap-4">
          <span className="px-3 py-1 rounded-full bg-violet-600/20 text-violet-300 text-sm">
            ⚡ {credits} credits
          </span>
          {user ? (
            <Link href="/history" className="text-sm text-slate-300 hover:text-white">
              {user.email}
            </Link>
          ) : (
            <Link href="/login" className="px-4 py-2 rounded-lg bg-violet-600 hover:bg-violet-500 text-sm font-medium">
              Login
            </Link>
          )}
        </div>
      </div>
    </nav>
  );
}