"use client";

import { useQuery } from "@tanstack/react-query";
import { apiGet } from "@/services/api";

type ApiRoot = {
  name: string;
  version: string;
  status: string;
};

export default function Home() {
  const { data, isLoading, isError, error } = useQuery({
    queryKey: ["api-v1"],
    queryFn: () => apiGet<ApiRoot>("/api/v1"),
  });

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100">
      <div className="mx-auto flex min-h-screen max-w-3xl flex-col justify-center gap-6 px-6 py-16">
        <p className="text-sm uppercase tracking-[0.2em] text-amber-400">Iron & Building Materials</p>
        <h1 className="text-4xl font-semibold tracking-tight sm:text-5xl">ERP Platform</h1>
        <p className="max-w-xl text-slate-300">
          Modular monolith foundation. Identity, inventory, and accounting modules land in later
          stories.
        </p>
        <div className="rounded-lg border border-slate-800 bg-slate-900/60 p-4 text-sm">
          <p className="mb-2 font-medium text-slate-200">API status</p>
          {isLoading && <p className="text-slate-400">Checking /api/v1…</p>}
          {isError && (
            <p className="text-rose-400">
              {error instanceof Error ? error.message : "Backend unreachable"}
            </p>
          )}
          {data && (
            <p className="text-emerald-400">
              {data.name} · {data.version} · {data.status}
            </p>
          )}
        </div>
      </div>
    </main>
  );
}
