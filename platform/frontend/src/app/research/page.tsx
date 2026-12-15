"use client";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import { AutopilotCard } from "@/components/Autopilot";
import { MathText } from "@/components/Math";
import { Button, Card, Empty, ErrorBox, Label, Loading, Notice, PageHeader, StatusBadge, fmtDate, inputCls } from "@/components/ui";
import { api } from "@/lib/api";
import { useApi } from "@/lib/hooks";

type Meta = {
  agents: { role: string; name: string; description: string }[];
  default_limits: Record<string, any>; limit_bounds: Record<string, [number, number]>;
  providers: string[]; default_provider: string | null;
};
type Run = {
  id: string; status: string; iteration: number; created_at: string; finished_at: string | null;
  limits: Record<string, any>; checkpoint: Record<string, any>; claim_count: number;
  usage: { model_calls: number; tokens: number; experiments: number };
  conjecture: { id: string; slug: string; title: string; status: string } | null;
};

const LIMIT_FIELDS: [string, string, string][] = [
  ["max_iterations", "Iterations", "independent pass + focused follow-ups"],
  ["max_model_calls", "Max model calls", "hard stop"],
  ["max_experiments", "Max experiments", "sandboxed programs"],
  ["experiment_timeout_s", "Experiment timeout (s)", "per program"],
  ["max_runtime_s", "Max runtime (s)", "wall clock"],
  ["concurrency", "Agents in parallel", ""],
];

export default function Page() {
  return <Suspense fallback={<Loading />}><ResearchLab /></Suspense>;
}

function ResearchLab() {
  const { data: meta, error: metaErr } = useApi<Meta>("/api/research/meta");
  const { data, error, loading, reload } = useApi<{ items: Run[] }>("/api/research/runs", {
    pollMs: 5000, shouldPoll: (d) => d.items.some((r) => ["queued", "running", "cancelling"].includes(r.status)),
  });
  const { data: world } = useApi<{ items: { status: string }[] }>("/api/conjectures");
  const focus = data?.items.find((r) => r.limits.mode === "swarm" && ["running", "queued"].includes(r.status))
    ?? data?.items.find((r) => r.limits.mode === "swarm");
  const count = (status: string) => world?.items.filter((c) => c.status === status).length;
  return (
    <>
      <PageHeader eyebrow="Research engine" title="Research Lab"
        subtitle="One precise target, a source check, and independent proof review." />
      <ErrorBox error={error || metaErr} onRetry={reload} />
      <div className="mb-6 grid gap-4 lg:grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)]">
        <Card title="Current proof campaign" className="bg-accent-soft/25">
          {!data && loading ? <Loading label="Loading campaigns" /> : focus ? <>
            <div className="flex flex-wrap items-center gap-2"><StatusBadge status={focus.status} /><span className="text-xs text-ink-3">{focus.checkpoint?.phase ?? "Waiting to start"}</span></div>
            <h2 className="mt-2 font-serif text-xl text-ink"><MathText text={focus.conjecture?.title ?? "Proof Swarm"} /></h2>
            <p className="mt-2 text-sm text-ink-2">{focus.limits.focus || "One shared target, distinct proof routes."}</p>
            <div className="mt-4 flex flex-wrap items-center gap-3">
              <Link className="rounded bg-accent px-3 py-2 text-sm font-medium text-on-accent" href={`/research/${focus.id}`}>Open live proof board</Link>
              <Link className="text-sm font-medium text-accent underline underline-offset-2" href={`/research/${focus.id}#live-research-feed`}>Jump to live feed</Link>
              <span className="text-xs text-ink-3">{focus.usage.model_calls}/{focus.limits.max_model_calls} calls recorded · {focus.claim_count} claims</span>
            </div>
          </> : <Empty title="No swarm run yet">Launch one conjecture to see its routes here.</Empty>}
        </Card>
        <Card title="Conjecture catalog">
          <div className="grid grid-cols-3 gap-2">{[["SOLVED", "Proved"], ["DISPROVED", "Disproved"], ["VERIFIED_OPEN", "Verified open"]].map(([key, label]) =>
            <div key={key} className="rounded border border-rule bg-paper px-3 py-2"><div className="tabular text-xl font-semibold">{count(key) ?? "…"}</div><div className="text-xs text-ink-3">{label}</div></div>)}</div>
          <p className="mt-3 text-xs text-ink-3">{world ? `${count("LIKELY_OPEN") ?? 0} likely open · ${count("UNVERIFIED") ?? 0} unverified. ` : ""}Agent claims do not count as solutions.</p>
          <a className="mt-2 inline-block text-sm text-accent" href="https://github.com/Caleshu/math-conjectures">Published results and proof notes ↗</a>
        </Card>
      </div>
      <div className="grid gap-6 xl:grid-cols-[minmax(0,1fr)_400px]">
        <div className="space-y-6">
          <Card title="Research runs" pad={false}>
            {loading && !data ? <Loading /> : !data || data.items.length === 0 ? <div className="p-4"><Empty title="No research runs yet">Launch one with the form on the right.</Empty></div> : (
              <ul className="divide-y divide-rule">{data.items.map((r) => (
                <li key={r.id} className="px-4 py-3">
                  <div className="flex items-center justify-between gap-3">
                    <Link href={`/research/${r.id}`} className="min-w-0 font-serif text-[15px] text-ink hover:text-accent"><MathText text={r.conjecture?.title ?? "(deleted conjecture)"} /></Link>
                    <StatusBadge status={r.status} />
                  </div>
                  <div className="mt-1 flex flex-wrap gap-x-3 text-xs text-ink-3 tabular">
                    <span>{fmtDate(r.created_at, true)}</span>
                    <span>{r.limits.mode === "swarm" ? (r.limits.policy === "focused" ? "Focused proof run" : "Multiple routes") : `iteration ${r.iteration}/${r.limits.max_iterations}`}</span>
                    <span>{r.usage.model_calls}/{r.limits.max_model_calls} model calls</span>
                    <span>{r.usage.experiments} experiments</span>
                    <span>{r.claim_count} claims</span>
                    {r.checkpoint?.phase && <span className="text-ink-2">{r.checkpoint.phase}</span>}
                  </div>
                </li>))}</ul>
            )}
          </Card>
          <Card title="How a focused run works">
            <p className="text-sm text-ink-2">Check the source, attempt one proof or counterexample, and give a separate reviewer the strongest argument. Follow up only on a concrete gap. A finished run is not a solved conjecture.</p>
          </Card>
        </div>
        <div className="space-y-6"><AutopilotCard />{meta ? <Launch meta={meta} onLaunched={reload} /> : <Loading />}</div>
      </div>
    </>
  );
}

function Launch({ meta, onLaunched }: { meta: Meta; onLaunched: () => void }) {
  const router = useRouter();
  const sp = useSearchParams();
  const { data: cs } = useApi<any>("/api/conjectures?sort=updated");
  const items: any[] = cs ? (Array.isArray(cs) ? cs : cs.items) : [];
  const [cid, setCid] = useState<string>("");
  const [limits, setLimits] = useState<Record<string, number>>(() => Object.fromEntries(LIMIT_FIELDS.map(([k]) => [k, meta.default_limits[k]])));
  const [swarm, setSwarm] = useState(false);
  const [focus, setFocus] = useState("");
  const [err, setErr] = useState<unknown>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    if (cid || !items.length) return;
    const pre = sp.get("conjecture");
    setCid((items.find((c) => c.slug === pre || c.id === pre) ?? items[0]).id);
  }, [items, sp, cid]);
  const chosen = items.find((c) => c.id === cid);
  const noProvider = !meta.providers.includes("codex");

  async function go() {
    setBusy(true); setErr(null);
    try {
      const r = await api.post<Run>("/api/research/runs", { conjecture_id: cid, limits: { mode: "swarm", policy: swarm ? "adaptive" : "focused", focus, concurrency: limits.concurrency, max_runtime_s: limits.max_runtime_s } });
      onLaunched();
      router.push(`/research/${r.id}`);
    } catch (e) { setErr(e); setBusy(false); }
  }
  return (
    <Card title="Launch a research run">
      <div className="space-y-3">
        {noProvider && <Notice tone="warn">{swarm ? "Proof Swarm needs a signed-in Codex CLI. It will not use a fallback provider." : "No AI provider is available."}</Notice>}
        <label className="block"><Label>Conjecture</Label>
          <select className={inputCls} value={cid} onChange={(e) => setCid(e.target.value)}>
            {items.map((c) => <option key={c.id} value={c.id}>{c.title} [{c.status}]</option>)}
          </select>
        </label>
        {items.length === 0 && <p className="text-xs text-ink-3">No conjectures recorded yet. Record one from <Link className="text-accent" href="/discover">Discover</Link>.</p>}
        {chosen && ["SOLVED", "DISPROVED", "SUPERSEDED"].includes(chosen.status) && (
          <Notice>This conjecture is recorded as <strong>{chosen.status}</strong>. The agents will see that, along with its known results. A run can still be useful, for example to find the exact range where it holds, a structural explanation, or an infinite counterexample family.</Notice>
        )}
        {chosen?.status === "UNVERIFIED" && <Notice>Its open/solved status has not been verified. Search leads can inform the proof attempt, but do not establish novelty.</Notice>}
        <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={swarm} onChange={(e) => setSwarm(e.target.checked)} /> Expand to multiple independent routes</label>
        <label className="block"><Label>Proof target</Label><textarea className={inputCls} value={focus} maxLength={1800} onChange={(e) => setFocus(e.target.value)} placeholder="The full statement or the exact step blocking it" /></label>
        <div className="grid grid-cols-2 gap-2.5">
          {LIMIT_FIELDS.filter(([k]) => k === "max_runtime_s" || (swarm && k === "concurrency")).map(([k, label, hint]) => {
            const [lo, hi] = meta.limit_bounds[k] ?? [0, 1e9];
            return (
              <label key={k} className="block"><Label hint={hint}>{label}</Label>
                <input type="number" min={lo} max={hi} className={inputCls} value={limits[k]}
                  onChange={(e) => setLimits({ ...limits, [k]: Number(e.target.value) })} /></label>
            );
          })}
        </div>
        <p className="text-xs text-ink-3">{swarm ? "Multiple initial routes; stop if none justifies a follow-up." : "One lead, at most one targeted follow-up, and independent review. At most six calls."} Codex subscription only.</p>
        <ErrorBox error={err} />
        <Button variant="primary" className="w-full" onClick={go} disabled={!cid || busy || noProvider}>{busy ? "Launching…" : swarm ? "Launch multiple routes" : "Launch focused proof run"}</Button>
      </div>
    </Card>
  );
}
