"""Autopilot shortlists three problems and runs one bounded, resumable campaign at a time.

Novelty and tractability are screened before work. Each round either hands off a specific next
target or records why the problem was parked. Discovery on an empty queue is opt-in.
"""
from __future__ import annotations

import json
import logging
import re
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

from sqlalchemy import func, select

from app.config import get_settings
from app.db import session_scope
from app.models import AgentTask, CandidatePassage, Conjecture, ConjectureEvent, Job, Paper, ResearchRun
from app.research import focus
from app.research.focus import ELIGIBLE

log = logging.getLogger("mrl.autopilot")
_state_lock = threading.Lock()


def _now() -> datetime:
    return datetime.now(timezone.utc)


def state_path() -> Path:
    return get_settings().data_dir / "autopilot.json"


def load_state() -> dict:
    try:
        return json.loads(state_path().read_text())
    except (OSError, json.JSONDecodeError):
        return {"enabled": False, "log": []}


def save_state(st: dict) -> None:
    """Write state. A manual control change (start/pause/clear cooldown) made while this copy was held by a
    long-running step always wins over the stale copy."""
    with _state_lock:
        try:
            disk = json.loads(state_path().read_text())
        except (OSError, json.JSONDecodeError):
            disk = {}
        if disk.get("control_at", "") > st.get("control_at", ""):
            st["enabled"] = disk.get("enabled")
            st["control_at"] = disk["control_at"]
            st["discover_when_empty"] = disk.get("discover_when_empty", False)
            if "cooldown_until" not in disk:
                st.pop("cooldown_until", None)
        if disk.get("last_export", {}).get("at", "") > (st.get("last_export") or {}).get("at", ""):
            st["last_export"] = disk["last_export"]
        st["log"] = st.get("log", [])[-80:]
        state_path().write_text(json.dumps(st, indent=1, default=str))


def note(st: dict, msg: str, **kw) -> None:
    log.info("autopilot: %s", msg)
    st.setdefault("log", []).append({"at": _now().isoformat(), "msg": msg, **kw})
    st["last_action"] = msg


def reset_time(err: str | None) -> datetime:
    """When the provider says the usage limit resets ("resets 8:50pm (America/New_York)"), wake 2 minutes after.
    Otherwise retry in 15 minutes. Retrying costs only one refused call."""
    fallback = _now() + timedelta(minutes=15)
    m = re.search(r"resets\s+(\d{1,2})(?::(\d{2}))?\s*([ap]m)?\s*(?:\(([^)]+)\))?", err or "", re.I)
    if not m:
        return fallback
    try:
        from zoneinfo import ZoneInfo
        tz = ZoneInfo(m.group(4)) if m.group(4) else timezone.utc
        h, mi = int(m.group(1)) % 12 if m.group(3) else int(m.group(1)), int(m.group(2) or 0)
        if (m.group(3) or "").lower() == "pm":
            h += 12
        local_now = _now().astimezone(tz)
        t = local_now.replace(hour=h, minute=mi, second=0, microsecond=0)
        if t <= local_now:
            t += timedelta(days=1)
        t = t.astimezone(timezone.utc) + timedelta(minutes=2)
        return t if t - _now() < timedelta(hours=8) else fallback
    except Exception:  # noqa: BLE001
        return fallback


def is_rate_limit(err: str | None) -> bool:
    return bool(err) and bool(re.search(r"429|rate.?limit|usage limit|hit your .*limit", err, re.I))


# ------------------------------------------------------------------------------------------
# Novelty pre-check
# ------------------------------------------------------------------------------------------
PRECHECK_SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["likely_open", "likely_resolved", "already_in_repo",
                                               "trivial_or_ill_posed", "unclear"]},
        "repo_match": {"type": "string", "description": "folder name of a matching repo problem, or empty"},
        "evidence_refs": {"type": "array", "items": {"type": "string"},
                          "description": "R-refs of search results that support the verdict"},
        "reason": {"type": "string"},
        "attack": {"type": "object", "properties": {
            "target": {"type": "string"}, "priority": {"type": "integer"}, "blocker": {"type": "string"},
            "goal": {"type": "string", "enum": list(focus.GOALS)},
        }, "required": ["target", "priority", "blocker", "goal"], "additionalProperties": False},
    },
    "required": ["verdict", "repo_match", "evidence_refs", "reason", "attack"],
    "additionalProperties": False,
}
PRECHECK_SYSTEM = """You decide whether a conjecture is worth a full AI research run. You are NOT solving it.
Inputs: the conjecture, real bibliographic search results (R-refs: titles, years, abstracts), works citing
its source paper, and the index of problems the user ALREADY works on in their repository.
Verdicts:
- already_in_repo: the same problem (or one that trivially contains it) is already in the user's repository.
- likely_resolved: a returned record's title or abstract indicates that it was proved, disproved or settled. Cite the R-ref.
- likely_resolved also applies when results ALREADY RECORDED IN THIS APP (listed separately) settle it,
  for example a computed value that contradicts the claim. Say which.
- likely_resolved also applies when the conjecture's OWN TEXT says it is settled, for example an OEIS comment
  like "this is true by ...", "conjectures above are true (see ... link)", "proved by ...", "a proof is given in
  ...", or a later note giving a counterexample. Quote that phrase in the reason. When the text bundles several
  conjectures, use likely_resolved only if every one of them is marked settled or follows from a cited theorem.
  Otherwise use likely_open, and in the reason say which parts are already settled and which remain open.
- trivial_or_ill_posed: the intended statement cannot be reconstructed or verified, for example it is cut off
  mid-sentence. If the intended claim is clear and a short proof or counterexample seems possible, give it
  a focused close_proof or counterexample target rather than discarding a verifiable result.
- likely_open: no evidence of resolution, and it is a genuine research question.
- unclear: the evidence is mixed.
Never cite anything that is not an R-ref. Absence of evidence is not proof of openness; say so in the reason.
For an unresolved problem, name ONE falsifiable next target (a decisive finite case, construction, or precise lemma)
and explain its connection to the main problem in that target. Use earlier work if available; do not repeat it.
Priority 3 means an auditable result may close the problem; 2 means a likely useful reduction or finite result;
1 means a tractable exploratory test; 0 means no credible next target. If 0, leave target empty and name the blocker.
Select a goal: counterexample (one exact witness would refute the original), close_proof (name the last gap
in an existing proof), decisive_case (an exact bounded result but not a full resolution), or explore.
Prefer a short exact counterexample or closing one specific existing proof gap to a larger bounded search.
Only choose priority 3 for counterexample or close_proof if there is a plausible concrete route to a decisive artifact.
Do not rank an agent's claimed solution as already established; audit the actual candidate instead."""


def repo_index() -> str:
    """Problems already in the user's repository (README index lines, folder names)."""
    from app.export.repo import ensure_clone
    try:
        repo = ensure_clone()
    except Exception as e:  # noqa: BLE001 - surface but don't block research
        return f"(repository index unavailable: {e})"
    from app.export.repo import MARKER
    text = (repo / "README.md").read_text() if (repo / "README.md").exists() else ""
    # only the user's own work counts; folders/lines generated by this app are excluded
    items = [l for l in text.split("\n") if l.startswith("- [") and not l.rstrip().endswith("(MathResearchLab)")]
    folders = sorted(p.name for p in (repo / "Conjectures").iterdir()
                     if p.is_dir() and not (p / MARKER).exists()) if (repo / "Conjectures").exists() else []
    # The user's ResearchNotes index lists scoped results (often on problems with no Conjectures/ folder yet).
    notes_md = repo / "ResearchNotes" / "README.md"
    notes = [l for l in notes_md.read_text().split("\n") if l.startswith("| [")] if notes_md.exists() else []
    return ("\n".join(items) + "\nFolders: " + ", ".join(folders)
            + ("\nResearch notes (user's scoped results):\n" + "\n".join(notes) if notes else ""))


def precheck(conjecture_id: str) -> dict:
    from app.llm.registry import tracked_json_call
    from app.sources.base import SearchQuery, SourceError
    from app.sources.registry import SOURCES, federated_search

    with session_scope() as db:
        c = db.get(Conjecture, conjecture_id)
        title, stmt, orig = c.title, c.normalized_statement, c.original_statement
        oeis_id = re.match(r"^(A[0-9]{6}):", title)
        src = db.get(Paper, c.source_paper_id) if c.source_paper_id else None
        src_info = (src.title, src.openalex_id, src.arxiv_id) if src else None
        # what this app has already established about problems from the same paper
        from app.models import Experiment
        sib = []
        if src:
            for o in db.scalars(select(Conjecture).where(Conjecture.source_paper_id == src.id, Conjecture.id != c.id)):
                sib.append(f"- [{o.status}] {o.title}")
                sib += [f"    known: {k.get('statement')} ({k.get('citation')})" for k in o.known_results]
                for e in db.scalars(select(Experiment).where(Experiment.conjecture_id == o.id, Experiment.status == "succeeded")):
                    summ = (e.result or {}).get("summary") if isinstance(e.result, dict) else None
                    if isinstance(summ, str):
                        sib.append(f"    computed: {e.title}: {summ[:600]}")
        sib_text = "\n".join(sib)
        earlier = db.scalars(select(ResearchRun).where(
            ResearchRun.conjecture_id == c.id, ResearchRun.status == "completed"
        ).order_by(ResearchRun.created_at.desc()).limit(2)).all()
        previous = []
        for run in earlier:
            summary = db.scalars(select(AgentTask).where(
                AgentTask.research_run_id == run.id, AgentTask.agent_role == "orchestrator",
                AgentTask.status == "completed"
            ).order_by(AgentTask.iteration.desc()).limit(1)).first()
            if summary:
                previous.append(json.dumps(summary.output or {}, default=str)[:2200])
        prior_text = "\n".join(previous)
    # Use publicly sourced queries only. Never send proof drafts or private conjecture text to Asta.
    public_search = (src_info[0] if src_info and src_info[2] else
                     oeis_id.group(1) if oeis_id else None)
    asta_rows, asta_error = [], None
    if public_search and get_settings().asta_literature_enabled:
        from concurrent.futures import ThreadPoolExecutor
        from app.sources.asta import search as asta_search
        asta_pool = ThreadPoolExecutor(max_workers=1)
        asta_future = asta_pool.submit(asta_search, public_search[:300])
        asta_pool.shutdown(wait=False)
    else:
        asta_future = None
    recs, errors = [], {}
    queries = [title]
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z\-]{3,}", title) if w.lower() not in
             {"conjecture", "problem", "exactly", "every", "with", "that", "from", "their"}]
    if len(words) > 3:
        queries.append(" ".join(words[:6]))
    for q in queries:
        rs, errs = federated_search(SearchQuery(text=q, limit=8), ["arxiv", "openalex", "crossref", "semantic_scholar"])
        recs += rs
        errors.update(errs)
    citing = []
    if src_info and src_info[1]:
        try:
            citing = SOURCES["openalex"].citing_works(src_info[1], 40)
        except SourceError as e:
            errors["openalex_citing"] = str(e)
    seen, rows = set(), []
    for r in recs + citing:
        key = r.doi or r.arxiv_id or r.title.lower()
        if key in seen:
            continue
        seen.add(key)
        rows.append(r)
    rows = rows[:40]
    if asta_future:
        asta_rows, asta_error = asta_future.result()
        if asta_error:
            errors["asta"] = asta_error
    listing = "\n".join(f"[R{i}] {r.title} ({r.published_date.year if r.published_date else 'n.d.'}"
                        f"{'; arXiv:' + r.arxiv_id if r.arxiv_id else ''}){' [cites the source paper]' if r in citing else ''}\n"
                        f"     {(r.abstract or '')[:500]}" for i, r in enumerate(rows, 1))
    primary_count = len(rows)
    for i, hit in enumerate(asta_rows, primary_count + 1):
        listing += f"\\n[R{i}] {hit['title']} [Ai2 Asta; {hit['url']}]\\n     {hit['abstract']}"
    prompt = (f"# Conjecture: {title}\nOriginal statement:\n{orig}\n\nNormalized:\n{stmt}\n"
              f"Source paper: {src_info[0] if src_info else 'unknown'}\n\n"
              f"# The user's repository already contains:\n{repo_index()}\n\n"
              + (f"# Already recorded in this app for problems from the same source paper (sandbox results are "
                 f"finite computations):\n{sib_text}\n\n" if sib_text else "")
              + (f"# Earlier research assessments (unverified)\n{prior_text}\n\n" if prior_text else "")
              + f"# Search results\n{listing or '(none returned)'}\n"
              + (f"\nSource errors: {errors}\n" if errors else ""))
    res = tracked_json_call(purpose="autopilot:precheck", system=PRECHECK_SYSTEM, prompt=prompt,
                            schema=PRECHECK_SCHEMA, subject_id=conjecture_id, max_tokens=8000, effort="medium")
    out = dict(res.data)
    refs = {f"R{i}": r for i, r in enumerate(rows, 1)}
    out["evidence"] = [{"ref": x, "title": refs[x].title, "arxiv_id": refs[x].arxiv_id, "doi": refs[x].doi}
                       for x in out.get("evidence_refs", []) if x in refs]  # only real records survive
    refs_asta = {f"R{i}": hit for i, hit in enumerate(asta_rows, primary_count + 1)}
    out["asta_leads"] = asta_rows
    out["evidence"] += [{"ref": ref, "title": refs_asta[ref]["title"], "url": refs_asta[ref]["url"],
                         "source": "asta"} for ref in out.get("evidence_refs", []) if ref in refs_asta]
    out["searched"] = {"queries": queries, "records": len(rows) + len(asta_rows),
                       "citing_works": len(citing), "asta_records": len(asta_rows), "errors": errors}
    out["at"] = _now().isoformat()
    return out


# ------------------------------------------------------------------------------------------
# Supply of problems
# ------------------------------------------------------------------------------------------
def promote_candidate(db) -> str | None:
    from app.services import conjectures as svc
    cands = db.scalars(select(CandidatePassage).where(CandidatePassage.review_status == "pending",
                                                      CandidatePassage.detector.like("llm:%"))
                       .order_by(CandidatePassage.created_at)).all()
    for cand in cands:
        a = cand.llm_assessment or {}
        if a.get("llm_verdict") == "rejected" or not a.get("original_wording"):
            continue
        if a.get("kind") not in ("conjecture", "open_problem", "open_question"):
            continue
        if not a.get("wording_verified_in_source") or (a.get("confidence") or 0) < 0.75:
            continue
        # duplicates: the same passage was already recorded (via a sibling heuristic candidate, or same label)
        dup = None
        for sid in a.get("candidate_ids", []):
            sib = db.get(CandidatePassage, sid)
            if sib and sib.conjecture_id:
                dup = sib.conjecture_id
        if not dup and a.get("label"):
            for o in db.scalars(select(Conjecture).where(Conjecture.source_paper_id == cand.paper_id)):
                oc = db.get(CandidatePassage, o.source_candidate_id) if o.source_candidate_id else None
                labels = {oc.label if oc else None, ((o.extraction_details or {}).get("assessment") or {}).get("label")}
                if a["label"] in labels:
                    dup = o.id
        if dup:
            cand.review_status = "rejected"
            cand.review_note = f"autopilot: duplicate of an already recorded conjecture ({dup})"
            continue
        paper = db.get(Paper, cand.paper_id)
        cite = f"{', '.join((paper.authors or [])[:3])}, {paper.title}" + (f", arXiv:{paper.arxiv_id}" if paper.arxiv_id else "")
        data = {
            "title": a.get("title") or "Untitled problem", "field": a.get("field") or "combinatorics",
            "subfields": a.get("subfields", []), "problem_type": "conjecture" if a.get("kind") == "conjecture" else "open_problem",
            "original_statement": a["original_wording"], "normalized_statement": a.get("normalized_statement") or a["original_wording"],
            "definitions": a.get("definitions", []),
            "notation": ("Ambiguities flagged at extraction: " + " | ".join(a["ambiguities"])) if a.get("ambiguities") else None,
            "source_paper_id": cand.paper_id, "source_page": a.get("page"), "source_section": a.get("section"),
            "known_results": [{"statement": k["statement"], "citation": f"{cite} ({k.get('location', '')})",
                               "source_paper_id": cand.paper_id, "location": k.get("location"),
                               "is_computational": k.get("is_computational", False), "reproduced": None}
                              for k in a.get("known_partial_results", [])],
            "difficulty_estimate": a.get("difficulty_guess"),
            "difficulty_rationale": "AI extraction estimate.",
            "extraction_details": {"extracted_by": cand.detector, "assessment": a, "promoted_by": "autopilot"},
        }
        try:
            c = svc.create_conjecture(db, data, actor="autopilot", candidate=cand)
        except svc.ConjectureError as e:
            cand.review_note = f"autopilot could not promote: {e}"
            continue
        # sibling candidates pointing at the same passage are left for human review
        return c.id
    return None


def papers_needing_ai_extraction(db) -> list[str]:
    from app.models import LLMUsage
    extracted = set(db.scalars(select(LLMUsage.subject_id).where(LLMUsage.purpose == "conjecture_extraction",
                                                                LLMUsage.success.is_(True))))
    pending_jobs = set(db.scalars(select(Job.subject_id).where(Job.job_type == "llm_extract",
                                                               Job.status.in_(["queued", "running"]))))
    out = []
    for p in db.scalars(select(Paper).where(Paper.status == "scanned").order_by(Paper.created_at.desc())):
        if p.id not in extracted and p.id not in pending_jobs and (p.latex_source or p.page_count):
            out.append(p.id)
    return out


LTS = "https://lefttosolve.com"
FIELD_MAP = {"Combinatorics": "combinatorics", "Graph Theory": "graph_theory", "Number Theory": "number_theory"}


def _lts_difficulty(score) -> str:
    """Map lefttosolve.com's 0-100 difficulty score onto the app's difficulty categories."""
    try:
        v = float(score)
    except (TypeError, ValueError):
        return "unknown"
    return "accessible" if v < 25 else "moderate" if v < 50 else "hard" if v < 75 else "very_hard"


def import_lefttosolve(st: dict) -> str | None:
    """Take the next open problem from lefttosolve.com (read-only API): easiest first, unsolved, unclaimed, and
    nobody currently working on it. 'known' problems are never imported (they are already solved)."""
    import httpx
    seen = set(st.get("lts_seen", []))
    offset = st.get("lts_offset", 0)
    for _ in range(4):
        r = httpx.get(f"{LTS}/api/problems", params={"kind": "open", "sort": "easiest", "limit": 50, "offset": offset},
                      timeout=30, headers={"User-Agent": get_settings().http_user_agent})
        r.raise_for_status()
        items = r.json().get("items", [])
        if not items:
            st["lts_offset"] = 0
            return None
        for it in items:
            if it["id"] in seen or it.get("solved") or it.get("claimed") or it.get("liveAgents"):
                continue
            seen.add(it["id"])
            st["lts_seen"] = sorted(seen)[-5000:]
            d = httpx.get(f"{LTS}/api/problems/{it['id']}", timeout=30,
                          headers={"User-Agent": get_settings().http_user_agent}).json()
            if d.get("kind") != "open" or d.get("solution"):
                continue
            from app.services import conjectures as svc
            fields = d.get("fields") or []
            with session_scope() as db:
                if db.scalar(select(Conjecture.id).where(Conjecture.title == d["title"])):
                    continue
                c = svc.create_conjecture(db, {
                    "title": d["title"], "field": FIELD_MAP.get(fields[0] if fields else "", "combinatorics"),
                    "subfields": fields, "problem_type": "conjecture",
                    "original_statement": (d.get("statement") or d["title"]) + "\n\nLean (formal-conjectures):\n" + (d.get("lean") or ""),
                    "normalized_statement": d.get("statement") or d["title"],
                    "notation": f"Lean declaration {d.get('decl')} in {d.get('module')}",
                    "known_results": [], "difficulty_estimate": _lts_difficulty(d.get("difficulty")),
                    "difficulty_rationale": f"lefttosolve.com difficulty score {d.get('difficulty')} (0-100)",
                    "extraction_details": {"source": "lefttosolve", "lts_id": d["id"], "lean": d.get("lean"),
                                           "module": d.get("module"), "ref": d.get("ref"),
                                           "url": f"{LTS}/p/{d['id']}", "lts_source": d.get("source")},
                }, actor="autopilot:lefttosolve")
                return c.id
        offset += len(items)
        st["lts_offset"] = offset
    return None


DISCOVERY_QUERIES = ["conjecture graph", "open problem combinatorics", "we conjecture hypercube",
                     "open question extremal graph", "conjecture coloring", "conjecture permutations"]


def discover(st: dict) -> int:
    from app.jobs.queue import enqueue
    from app.services.papers import find_existing, upsert_paper
    from app.sources.base import SearchQuery
    from app.sources.registry import federated_search
    i = st.get("discovery_index", 0)
    q = DISCOVERY_QUERIES[i % len(DISCOVERY_QUERIES)]
    st["discovery_index"] = i + 1
    recs, errs = federated_search(SearchQuery(text=q, subject="math.CO", limit=15,
                                              from_date=(_now() - timedelta(days=540)).date()), ["arxiv"])
    added = 0
    with session_scope() as db:
        for r in recs:
            if added >= 3:
                break
            if not r.arxiv_id or find_existing(db, r):
                continue
            p, _ = upsert_paper(db, r, discovered_via=f"autopilot:{q}")
            db.flush()
            enqueue(db, "process_paper", {"paper_id": p.id}, subject_type="paper", subject_id=p.id)
            added += 1
    note(st, f"discovery: query '{q}' indexed {added} new arXiv paper(s)", errors=errs or None)
    return added


# ------------------------------------------------------------------------------------------
# Main tick
# ------------------------------------------------------------------------------------------
def tick() -> None:
    st = load_state()
    if not st.get("enabled"):
        return
    from app.llm.registry import available_providers
    if not available_providers():
        st["blocked"] = "no AI provider available"
        save_state(st)
        return
    st.pop("blocked", None)
    cd = st.get("cooldown_until")
    from app.llm.registry import next_available_at
    if cd and datetime.fromisoformat(cd) > _now():
        if not (st.get("cooldown_kind") == "usage" and next_available_at() is None):
            save_state(st)
            return
        st.pop("cooldown_until", None)  # a provider came back early (or a different one has capacity)
        note(st, "an AI provider has capacity again; continuing")
    st.pop("cooldown_kind", None)
    try:
        _tick(st)
    except Exception as e:  # noqa: BLE001
        msg = f"{type(e).__name__}: {e}"
        if is_rate_limit(msg):
            t = next_available_at() or (_now() + timedelta(minutes=2))  # another provider can go: retry soon
            st["cooldown_until"], st["cooldown_kind"] = t.isoformat(), "usage"
            note(st, f"usage limit reached on every AI provider; resuming at {t.astimezone().strftime('%H:%M %Z')}"
                 if t - _now() > timedelta(minutes=3) else "a provider hit its usage limit; switching to the other one")
        else:
            st["last_error"] = msg[:500]
            st["cooldown_until"] = (_now() + timedelta(minutes=5)).isoformat()
            note(st, f"error: {msg[:300]}")
            log.exception("autopilot tick failed")
    save_state(st)


def _launch(db, cid: str, st: dict, attack: dict) -> None:
    from app.jobs.queue import enqueue
    from app.research.orchestrator import normalize_limits

    # Each bounded round writes a handoff before the next round is scheduled.
    lim = normalize_limits({**(st.get("limits") or {}), "max_iterations": 1})
    run = ResearchRun(conjecture_id=cid, status="queued", limits=lim, checkpoint={
        "phase": "queued", "launched_by": "autopilot", "attack": attack, "attack_open": True,
    })
    db.add(run)
    db.flush()
    job = enqueue(db, "research_run", {"research_run_id": run.id}, subject_type="research_run", subject_id=run.id, max_attempts=2)
    run.checkpoint = {**run.checkpoint, "job_id": job.id}
    db.add(ConjectureEvent(conjecture_id=cid, event_type="research_run", actor="autopilot",
                           summary=f"Focused round {attack['round']}: {attack['target'][:180]}",
                           details={"research_run_id": run.id, "attack_target": attack["target"]}))


def _park(db, c: Conjecture, reason: str, run_id: str | None = None, *, outcome: str = "not_started") -> None:
    details = dict(c.extraction_details or {})
    details["autopilot"] = {**focus.metadata(c), "parked": {"reason": reason, "run_id": run_id, "outcome": outcome}}
    c.extraction_details = details
    db.add(ConjectureEvent(conjecture_id=c.id, event_type="autopilot_parked", actor="autopilot",
                           summary=reason[:240], details={"reason": reason, "research_run_id": run_id, "outcome": outcome}))


def _tick(st: dict) -> None:
    from app.jobs.queue import enqueue
    from app.llm.registry import next_available_at
    st.pop("waiting", None)
    with session_scope() as db:
        actives = db.scalars(select(ResearchRun).where(ResearchRun.status.in_(["queued", "running", "cancelling"]))
                             .order_by(ResearchRun.created_at)).all()
        if actives:
            st["current"] = {"research_run_id": actives[0].id, "conjecture_id": actives[0].conjecture_id,
                             "active_runs": [r.id for r in actives]}
        else:
            st.pop("current", None)
        if actives:
            return
        # resume a run that stopped on a usage limit, as soon as any provider has capacity
        last = db.scalars(select(ResearchRun).where(ResearchRun.status == "failed")
                          .order_by(ResearchRun.created_at.desc()).limit(10)).all()
        pending = focus.pending_round(db)
        # Legacy Autopilot runs may finish/resume, but don't let manual failures pre-empt a campaign.
        pending_problem = db.get(Conjecture, pending.conjecture_id) if pending else None
        pool = ([pending] if pending and pending.status == "failed"
                and pending_problem and pending_problem.status in ELIGIBLE
                and not focus.metadata(pending_problem).get("parked") else ([] if pending else last))
        def resumable(r):
            problem = db.get(Conjecture, r.conjecture_id)
            return (problem is not None and problem.status in ELIGIBLE
                    and not (focus.metadata(problem).get("parked") or focus.metadata(problem).get("skipped"))
                    and (r.checkpoint or {}).get("attack_open") is not False)

        last = next((r for r in pool if is_rate_limit(r.error) and resumable(r)
                     and (r.checkpoint or {}).get("launched_by") == "autopilot"
                     and (r.checkpoint or {}).get("autopilot_resumes", 0) < focus.MAX_STALLS), None)
        if last:
            t = next_available_at()
            if t is not None:
                st["cooldown_until"], st["cooldown_kind"] = t.isoformat(), "usage"
                note(st, f"run {last.id[:8]} hit the usage limit on every provider; resuming at {t.astimezone().strftime('%H:%M %Z')}")
                return
            last.status, last.error, last.finished_at = "queued", None, None
            # restart the runtime clock: time spent waiting for a usage-limit reset doesn't count
            last.checkpoint = {**(last.checkpoint or {}), "first_started_at": (last.checkpoint or {}).get("first_started_at") or (last.started_at.isoformat() if last.started_at else None)}
            last.started_at = None
            job = enqueue(db, "research_run", {"research_run_id": last.id}, subject_type="research_run",
                          subject_id=last.id, max_attempts=2)
            cp = {k: v for k, v in (last.checkpoint or {}).items() if k not in ("stop_reason", "agent_errors", "usage")}
            last.checkpoint = {**cp, "phase": "resuming", "job_id": job.id,
                               "autopilot_resumes": cp.get("autopilot_resumes", 0) + 1}
            st.pop("cooldown_for", None)
            note(st, f"resumed run {last.id[:8]} after a usage limit")
            return

        if pending:
            cp = pending.checkpoint or {}
            c = db.get(Conjecture, pending.conjecture_id)
            pending.checkpoint = {**cp, "attack_open": False}
            if c and c.status in ELIGIBLE and not focus.metadata(c).get("parked"):
                if (pending.status == "failed" and is_rate_limit(pending.error)
                        and cp.get("autopilot_resumes", 0) >= focus.MAX_STALLS):
                    plan, reason = None, "Provider usage limit stopped this attack after two resumptions."
                else:
                    plan, reason = focus.next_round(
                        cp["attack"], cp.get("attack_handoff") or {}, pending.status, cp.get("stop_reason") or pending.error,
                    )
                if plan:
                    _launch(db, c.id, st, plan)
                    note(st, f"continuing {c.title[:75]} (round {plan['round']}): {plan['target'][:150]}")
                else:
                    if focus.disposition({"reason": reason}) == "candidate_review":
                        outcome, label = "candidate_review", "Candidate for review"
                    elif pending.status != "completed" or (cp.get("stop_reason") or "").startswith(
                            focus.BUDGET_STOPS):
                        outcome, label = "interrupted", "Interrupted"
                    else:
                        outcome, label = "tried_failed", "Tried and failed"
                    _park(db, c, reason, pending.id, outcome=outcome)
                    note(st, f"{label}: {c.title[:75]}: {reason[:180]}")
                    _request_export(db)
            return

        cands = focus.shortlist(db)
        target = None
        if cands:
            unchecked = next((c for c in cands if "attack" not in (focus.metadata(c).get("precheck") or {})), None)
            if unchecked:
                target = unchecked.id
                title = unchecked.title
            else:
                best = max(cands, key=lambda c: focus.selection_key(focus.metadata(c)["precheck"]["attack"]))
                attack = focus.metadata(best)["precheck"]["attack"]
                _launch(db, best.id, st, {"round": 1, "stalls": 0, "target": attack["target"], "history": [],
                                          "goal": attack.get("goal"), "mode": "hyperfocus",
                                          "in_reach": focus.selection_key(attack)[0] == 1})
                note(st, f"started a focused attack on {best.title[:75]}: {attack['target'][:150]}")
                return
        elif not st.get("discover_when_empty"):
            st["waiting"] = "No eligible problems. Discovery is off; add a different problem to continue."
            return
        else:
            new = promote_candidate(db)
            if new:
                note(st, "promoted an AI-extracted open problem to the library", conjecture_id=new)
                db.flush()
                _request_export(db)
                return
            lts_wait = st.get("lts_backoff_until")
            if st.get("lefttosolve", True) and not (lts_wait and datetime.fromisoformat(lts_wait) > _now()):
                try:
                    new = import_lefttosolve(st)
                    st.pop("lts_backoff_until", None)
                except Exception as e:  # noqa: BLE001 - the site being down must not stop the autopilot
                    new = None
                    st["lts_backoff_until"] = (_now() + timedelta(minutes=30)).isoformat()
                    note(st, f"lefttosolve import failed (retrying in 30 min; using other sources meanwhile): "
                             f"{type(e).__name__}: {str(e)[:150]}")
                if new:
                    note(st, "imported an open problem from lefttosolve.com", conjecture_id=new)
                    return
            papers = papers_needing_ai_extraction(db)
            busy = db.scalar(select(func.count(Job.id)).where(Job.job_type.in_(["llm_extract", "process_paper", "ingest_identifier"]),
                                                             Job.status.in_(["queued", "running"])))
            if busy:
                st["waiting"] = "paper processing / extraction in progress"
                return
            if papers:
                enqueue(db, "llm_extract", {"paper_id": papers[0]}, subject_type="paper", subject_id=papers[0], max_attempts=2)
                note(st, "queued AI extraction for an indexed paper", paper_id=papers[0])
                return
    if target is None:
        discover(st)
        return

    # Never hold a DB transaction open across literature and model calls.
    note(st, f"pre-checking '{title[:80]}'")
    save_state(st)
    pc = precheck(target)
    raw = pc.get("attack") or {}
    plan = {
        "target": str(raw.get("target") or "").strip()[:1200],
        "priority": max(0, min(3, int(raw.get("priority") or 0))),
        "blocker": str(raw.get("blocker") or "").strip()[:1200],
        "goal": raw.get("goal") if raw.get("goal") in focus.GOALS else "explore",
    }
    pc["attack"] = plan
    with session_scope() as db:
        c = db.get(Conjecture, target)
        if not c or c.status not in ELIGIBLE:
            return
        ap = {**focus.metadata(c), "precheck": pc}
        if pc["verdict"] in ("likely_resolved", "already_in_repo", "trivial_or_ill_posed"):
            ap["skipped"] = pc["verdict"]
        c.extraction_details = {**(c.extraction_details or {}), "autopilot": ap}
        db.add(ConjectureEvent(conjecture_id=target, event_type="autopilot_precheck", actor="autopilot",
                               summary=f"Novelty pre-check: {pc['verdict']}", details=pc))
        if ap.get("skipped"):
            note(st, f"skipped '{title[:80]}': {pc['verdict']}. {pc['reason'][:200]}")
        elif not plan["priority"] or not plan["target"]:
            blocker = plan["blocker"] or "No bounded, checkable target identified."
            _park(db, c, blocker)
            note(st, f"parked '{title[:75]}': {blocker[:180]}")
        else:
            note(st, f"shortlisted '{title[:75]}': {plan['target'][:150]}")
        _request_export(db)


def _request_export(db) -> None:
    from app.export import request_export
    request_export(db)


def export_watch() -> None:
    """Always-on GitHub sync.
    * App data changed since the last successful sync: push, batched to at most once every 15 minutes, except
      that a research run finishing is pushed right away.
    * Every 10 minutes, check the remote: if someone else pushed (a new folder, an edited status), re-sync so the
      categorised README tables pick it up."""
    from app.export import latest_change, request_export
    if not get_settings().repo_export_enabled:
        return
    st = load_state()
    last = st.get("last_export") or {}

    def ts(x):
        t = datetime.fromisoformat(x)
        return t if t.tzinfo else t.replace(tzinfo=timezone.utc)

    if last.get("at") and not last.get("ok") and ts(last["at"]) > _now() - timedelta(minutes=10):
        return  # back off after a failed export
    last_ok = ts(last["at"]) if last.get("ok") and last.get("at") else None
    with session_scope() as db:
        ch = latest_change(db)
        run_done = db.scalar(select(func.max(ResearchRun.finished_at)))
        run_done = run_done.replace(tzinfo=run_done.tzinfo or timezone.utc) if run_done else None
        if ch and (last_ok is None or ch > last_ok):
            urgent = run_done and (last_ok is None or run_done > last_ok)
            if urgent or last_ok is None or _now() - last_ok > timedelta(minutes=15):
                request_export(db)
                return
        if st.get("remote_checked_at") and ts(st["remote_checked_at"]) > _now() - timedelta(minutes=10):
            return
    import subprocess
    s = get_settings()
    st["remote_checked_at"] = _now().isoformat()
    save_state(st)
    p = subprocess.run(["git", "ls-remote", s.repo_export_remote, f"refs/heads/{s.repo_export_branch}"],
                       capture_output=True, text=True, timeout=60)
    remote = (p.stdout.split() or [""])[0]
    if remote and remote != last.get("head"):
        with session_scope() as db:
            request_export(db)


class AutopilotThread:
    def __init__(self, interval: float = 60.0):
        self.interval = interval
        self._stop = threading.Event()

    def start(self) -> None:
        threading.Thread(target=self._loop, name="mrl-autopilot", daemon=True).start()

    def _loop(self) -> None:
        self._stop.wait(15)
        while not self._stop.is_set():
            try:
                tick()
            except Exception:  # noqa: BLE001
                log.exception("autopilot loop error")
            try:
                export_watch()
            except Exception:  # noqa: BLE001
                log.exception("export watch error")
            self._stop.wait(self.interval)

    def stop(self) -> None:
        self._stop.set()
