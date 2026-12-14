"use client";

import { useEffect, useState } from "react";
import { MathText } from "@/components/Math";
import { Badge, Card, StatusBadge, fmtDate } from "@/components/ui";

type Task = {
  id: string; agent_role: string; status: string; current_task?: string; error?: string;
  input?: { focus?: string; provider?: string };
  output?: { claim_ids?: string[]; proof_attempt_ids?: string[] };
  report_markdown?: string; created_at?: string; updated_at?: string;
};
type BoardRun = {
  tasks: Task[]; status: string;
  limits: { max_model_calls: number; policy?: string; focus?: string; concurrency?: number };
  checkpoint?: { phase?: string; reviewed_items?: number; allocation_stop?: string; selected_gap?: string; proof_review_outcome?: string };
  job?: { heartbeat_at?: string; status?: string } | null;
  claims: { verification_status: string }[];
  proof_attempts: { status: string }[];
};
type Lane = { key: string; label: string; roles: string[] };

const shades: Record<string, string> = {
  running: "border-accent bg-accent-soft text-accent",
  completed: "border-ok/30 bg-ok-soft text-ok",
  failed: "border-bad/30 bg-bad-soft text-bad",
  cancelled: "border-warn/30 bg-warn-soft text-warn",
  waiting: "border-rule bg-paper text-ink-3",
  paused: "border-rule bg-paper text-ink-3",
};
function workerName(role: string) {
  if (role.startsWith("swarm-")) return "Route " + role.slice(6);
  if (role.startsWith("gate-")) return "Triage " + role.slice(5);
  if (role.startsWith("refine-")) return "Follow-up " + role.slice(7);
  if (role === "claude-reviewer") return "Claude Code cross-check";
  return role === "reviewer" ? "Blind review" : "Synthesis";
}
const ids = (prefix: string, count: number) =>
  Array.from({ length: count }, (_, i) => prefix + "-" + String(i + 1).padStart(2, "0"));

export function ProofSwarmBoard({ run }: { run: BoardRun }) {
  const [selected, select] = useState<string | null>(null);
  const [findingsOnly, setFindingsOnly] = useState(false);
  useEffect(() => {
    if (window.location.hash === "#live-research-feed") {
      document.getElementById("live-research-feed")?.scrollIntoView({ block: "start" });
    }
  }, []);
  const slots = Math.max(0, Math.min(48, run.limits.max_model_calls - 2));
  const adaptive = run.limits.policy === "adaptive";
  const follow = slots >= 12 ? Math.min(12, Math.floor(slots / 4)) : 0;
  const lanes: Lane[] = [
    { key: "routes", label: "Independent routes", roles: ids("swarm", adaptive ? Math.min(8, slots) : slots - follow) },
    { key: "follow", label: "Targeted follow-ups", roles: adaptive ? run.tasks.filter((t) => /^(refine|gate)-/.test(t.agent_role)).map((t) => t.agent_role).sort() : ids("refine", follow) },
    { key: "review", label: "Review and synthesis", roles: ["reviewer", "orchestrator"] },
  ].filter((l) => l.roles.length);
  const external = run.tasks.filter((t) => t.agent_role === "claude-reviewer");
  const tasks = new Map(run.tasks.map((t) => [t.agent_role, t]));
  const existing = lanes.flatMap(({ roles }) => roles.map((role) => tasks.get(role))).filter((t): t is Task => !!t);
  const active = ["queued", "running", "cancelling"].includes(run.status);
  const beat = run.job?.heartbeat_at;
  const beatTime = beat ? Date.parse(/Z$|[+-]\d\d:\d\d$/.test(beat) ? beat : beat + "Z") : NaN;
  const stale = run.status === "running" && Number.isFinite(beatTime) && Date.now() - beatTime > 360_000;
  const current = selected ?? existing.find((t) => t.status === "running")?.agent_role ?? existing[0]?.agent_role;
  const detail = current ? tasks.get(current) : undefined;
  const finished = existing.filter((t) => t.status === "completed").length;
  const inFlight = existing.filter((t) => t.status === "running").length;
  const held = existing.filter((t) => ["failed", "cancelled"].includes(t.status)).length;
  const statusOf = (t?: Task) => t?.status === "running" && stale ? "paused" : (t?.status ?? "waiting");
  const waiting = slots + 2 - finished - inFlight - held;
  const stamp = (raw?: string) => raw ? Date.parse(/Z$|[+-]\d\d:\d\d$/.test(raw) ? raw : raw + "Z") : 0;
  const events = run.tasks.flatMap((t) => {
    const opened = { id: t.id + ":start", role: t.agent_role, at: t.created_at, kind: "Working",
                     summary: t.input?.focus?.split("\n")[0] ?? t.current_task?.split("\n")[0] ?? "Task assigned." };
    if (t.status === "running" || !t.updated_at) return [opened];
    const kind = t.status === "completed" ? "Returned" : t.status === "failed" ? "Failed" : "Stopped";
    const summary = t.error ?? t.report_markdown?.split("\n").filter(Boolean).slice(0, 2).join(" ") ??
      (kind === "Returned" ? "Task returned a report." : "No result recorded.");
    return [opened, { id: t.id + ":end", role: t.agent_role, at: t.updated_at, kind, summary }];
  }).filter((e) => e.at && (!findingsOnly || e.kind !== "Working"))
     .sort((a, b) => stamp(b.at) - stamp(a.at)).slice(0, 16);

  return <Card title="Proof Swarm · live board" className="mb-6" actions={<StatusBadge status={run.status} />}>
    <div className="grid gap-5 xl:grid-cols-[minmax(0,1.2fr)_minmax(240px,0.8fr)]">
      <div>
        <p className="mb-1 text-[11px] font-semibold uppercase tracking-[0.18em] text-accent">One conjecture · one shared target</p>
        <p className="mb-4 text-sm text-ink-2">{run.limits.focus || "Resolve the conjecture or isolate a checkable obstruction."}</p>
        {adaptive && run.checkpoint?.selected_gap && <p className="mb-3 text-xs text-ink-2"><strong>Selected gap:</strong> {run.checkpoint.selected_gap}</p>}
        {adaptive && run.checkpoint?.allocation_stop && <p className="mb-3 text-xs text-ink-2"><strong>Why work narrowed or stopped:</strong> {run.checkpoint.allocation_stop}</p>}
        {stale && <p role="status" className="mb-3 rounded bg-warn-soft p-2 text-xs text-warn">No recent worker signal. Running labels below may be stale.</p>}
        <div className="mb-4 grid grid-cols-2 gap-2 sm:grid-cols-4">
          {[[inFlight, stale ? "Last seen running" : "Running"], [finished, "Finished tasks"], [waiting, adaptive ? "Budget not used" : active ? "Unstarted slots" : "Unused slots"], [held, "Stopped"]].map(([n, label]) =>
            <div key={label} className="rounded border border-rule bg-paper p-2.5"><div className="tabular text-xl font-semibold">{n}</div><div className="text-xs text-ink-3">{label}</div></div>)}
        </div>
        <div className="space-y-4">
          {lanes.map((lane) => <section key={lane.key} aria-label={lane.label}>
            <div className="mb-1.5 flex justify-between gap-2 text-xs"><h3 className="font-semibold">{lane.label}</h3><span className="text-ink-3">{lane.roles.filter((k) => tasks.get(k)?.status === "completed").length} / {lane.roles.length} finished</span></div>
            <div className="flex flex-wrap gap-1.5">{lane.roles.map((role) => {
              const status = statusOf(tasks.get(role));
              return <button type="button" key={role} aria-pressed={role === current}
                aria-label={workerName(role) + ", " + status} title={workerName(role) + " · " + status}
                onClick={() => select(role)}
                className={`h-8 min-w-8 rounded border px-1.5 text-[11px] font-medium tabular focus-visible:outline-2 focus-visible:outline-accent ${shades[status] ?? shades.waiting} ${role === current ? "ring-2 ring-accent ring-offset-1 ring-offset-surface" : ""}`}>
                {role === "reviewer" ? "Rv" : role === "orchestrator" ? "Sy" : role.split("-")[1]}
              </button>;
            })}</div>
          </section>)}
        </div>
        <div aria-label="Tile legend" className="mt-3 flex flex-wrap gap-x-3 gap-y-1 text-[11px] text-ink-3">
          {[["running", "Working"], ["completed", "Finished"], ["waiting", "Not started"], ["failed", "Failed"]].map(([key, label]) =>
            <span key={key} className="inline-flex items-center gap-1"><span aria-hidden="true" className={`h-2.5 w-2.5 rounded-sm border ${shades[key]}`} />{label}</span>)}
        </div>
        <p className="mt-2 text-[11px] text-ink-3">Up to {run.limits.concurrency ?? 5} at once. Follow-ups run only when there is a candidate worth investigating. {beat && <>Last worker signal: {fmtDate(beat, true)}.</>}</p>
        {external.length > 0 && <section className="mt-3 border-t border-rule pt-3" aria-label="Independent reviewer">
          <h3 className="mb-1 text-xs font-semibold">Outside the Codex call budget</h3>
          <button type="button" aria-pressed={current === "claude-reviewer"} className="rounded border border-rule-strong bg-paper px-2 py-1 text-xs text-ink-2"
            onClick={() => select("claude-reviewer")}>Claude Code cross-check · {external[external.length - 1].status}</button>
        </section>}
      </div>
      <div className="rounded border border-rule bg-paper p-4">
        <div className="flex items-center justify-between gap-2"><h3 className="text-sm font-semibold">{current ? workerName(current) : "Route details"}</h3>{current && <Badge>{statusOf(detail)}</Badge>}</div>
        <p className="my-2 text-xs leading-relaxed text-ink-2">
          {detail?.current_task?.split("\n")[0] || detail?.input?.focus?.split("\n")[0] || (current ? "This slot has not started. Select an active tile to see its assignment." : "Select a tile to inspect it.")}
        </p>
        {detail?.report_markdown && <div className="max-h-48 overflow-auto border-t border-rule pt-2 text-xs text-ink-2"><MathText text={detail.report_markdown.slice(0, 1200)} /></div>}
        {detail?.error && <p className="text-xs text-bad">{detail.error}</p>}
        <div className="mt-4 border-t border-rule pt-3">
          <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-ink-3">Evidence this run</h3>
          <div className="grid grid-cols-2 gap-2 text-xs text-ink-2">
            <span><strong className="text-ink">{run.claims.length}</strong> claims</span>
            <span><strong className="text-ink">{run.proof_attempts.length}</strong> proof attempts</span>
            <span><strong className="text-ink">{run.checkpoint?.reviewed_items ?? 0}</strong> reviewed items</span>
            <span><strong className="text-ink">{run.proof_attempts.filter((p) => p.status === "review_passed").length}</strong> passed review</span>
          </div>
          {typeof run.checkpoint?.proof_review_outcome === "string" && <p className="mt-2 text-xs text-ink-2">{run.checkpoint.proof_review_outcome}</p>}
          <p className="mt-2 text-[11px] text-ink-3">Agent review is not a verified proof and does not change the conjecture’s status.</p>
        </div>
      </div>
    </div>
    <section id="live-research-feed" className="mt-5 scroll-mt-5 border-t border-rule pt-4" aria-label="Live research feed">
      <div className="mb-2 flex flex-wrap items-baseline justify-between gap-2">
        <div><h3 className="font-semibold text-ink">Live research feed</h3>
          <p className="text-xs text-ink-3">Assignments, returned summaries, and errors. Refreshes with the run, not token by token.</p></div>
        <label className="flex items-center gap-2 text-xs text-ink-2"><input type="checkbox" checked={findingsOnly}
          onChange={(e) => setFindingsOnly(e.target.checked)} /> Results and stops only</label>
      </div>
      {events.length ? <ol className="max-h-[24rem] divide-y divide-rule overflow-auto rounded border border-rule">
        {events.map((e) => <li key={e.id} className="grid gap-1 px-3 py-2 sm:grid-cols-[7rem_minmax(0,1fr)]">
          <div className="text-[11px] text-ink-3">{fmtDate(e.at!, true)}</div>
          <div className="min-w-0">
            <button type="button" onClick={() => select(e.role)} className="mr-2 text-xs font-semibold text-accent hover:underline">{workerName(e.role)}</button>
            <span className={`text-[11px] ${e.kind === "Failed" ? "text-bad" : e.kind === "Returned" ? "text-ok" : "text-ink-3"}`}>{e.kind}</span>
            <p className="mt-0.5 break-words text-xs text-ink-2">{e.summary.slice(0, 350)}</p>
          </div>
        </li>)}
      </ol> : <p className="rounded border border-rule px-3 py-2 text-xs text-ink-3">No matching updates yet.</p>}
    </section>
  </Card>;
}
