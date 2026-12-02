"""Autopilot control and GitHub export status."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import current_user
from app.autopilot import load_state, note, save_state
from app.research import focus
from app.config import get_settings
from app.db import get_db
from app.export import request_export
from app.models import Conjecture, Job, ResearchRun
from app.serialize import row

router = APIRouter(prefix="/api/autopilot", tags=["autopilot"])


@router.get("")
def status(db: Session = Depends(get_db), _: dict = Depends(current_user)):
    st = load_state()
    s = get_settings()
    def brief(c: Conjecture) -> dict:
        ap = focus.metadata(c)
        pc = ap.get("precheck") or {}
        parked = ap.get("parked")
        return {"id": c.id, "slug": c.slug, "title": c.title, "status": c.status,
                "precheck": pc.get("verdict"), "reason": pc.get("reason"),
                "target": (pc.get("attack") or {}).get("target"),
                "parked": {**parked, "outcome": focus.disposition(parked)} if parked else None}

    queue = [brief(c) for c in focus.shortlist(db)]
    skipped, parked = [], []
    for c in db.scalars(select(Conjecture).order_by(Conjecture.created_at)):
        ap = focus.metadata(c)
        if ap.get("skipped"):
            skipped.append(brief(c))
        elif ap.get("parked") and c.status in focus.ELIGIBLE:
            parked.append(brief(c))
    run = focus.pending_round(db)
    active = None
    if run:
        c = db.get(Conjecture, run.conjecture_id)
        attack = run.checkpoint["attack"]
        active = {**brief(c), "round": attack["round"], "stalls": attack["stalls"],
                  "target": attack["target"], "run_id": run.id, "run_status": run.status,
                  "handoff": run.checkpoint.get("attack_handoff") or (attack["history"][-1] if attack["history"] else None)}
        queue = [row for row in queue if row["id"] != c.id]
    results = []
    noted = set()
    recent = db.execute(select(ResearchRun, Conjecture).join(Conjecture)
                        .where(ResearchRun.status == "completed",
                               ResearchRun.checkpoint["attack_handoff"]["progress"].as_string() != "")
                        .order_by(ResearchRun.finished_at.desc()).limit(30)).all()
    for prior, problem in recent:
        h = (prior.checkpoint or {}).get("attack_handoff") or {}
        if problem.id in noted or not h.get("progress") or not h.get("refs"):
            continue
        noted.add(problem.id)
        results.append({"run_id": prior.id, "title": problem.title, "progress": h["progress"],
                        "refs": h["refs"], "review_solution": bool(h.get("review_solution"))})
        if len(results) == 4:
            break
    jobs = db.scalars(select(Job).where(Job.job_type == "export_repo").order_by(Job.created_at.desc()).limit(5)).all()
    from app.llm.registry import provider_status
    return {"enabled": bool(st.get("enabled")), "cooldown_until": st.get("cooldown_until"), "blocked": st.get("blocked"),
            "providers": provider_status(), "parallel_runs": 1, "focus": active,
            "focus_policy": {"max_stalls": focus.MAX_STALLS, "audit_passes": focus.VERIFY_PASSES,
                             "distinct_route_required": True},
            "discover_when_empty": bool(st.get("discover_when_empty")),
            "last_action": st.get("last_action"), "last_error": st.get("last_error"), "current": st.get("current"),
            "waiting": st.get("waiting"), "limits": st.get("limits") or {}, "log": list(reversed(st.get("log", [])))[:40],
            "queue": queue, "skipped": skipped, "parked": parked, "recent_results": results,
            "export": {"enabled": s.repo_export_enabled, "remote": s.repo_export_remote, "branch": s.repo_export_branch,
                       "last": st.get("last_export"), "jobs": [row(j, exclude={"payload"}) for j in jobs]}}


class ToggleIn(BaseModel):
    enabled: bool | None = None
    limits: dict | None = None
    discover_when_empty: bool | None = None


@router.post("")
def toggle(body: ToggleIn, _: dict = Depends(current_user)):
    st = load_state()
    if body.enabled is not None or body.discover_when_empty is not None:
        from datetime import datetime, timezone
        st["control_at"] = datetime.now(timezone.utc).isoformat()
    if body.discover_when_empty is not None:
        st["discover_when_empty"] = body.discover_when_empty
    if body.enabled is not None:
        st["enabled"] = body.enabled
        st.pop("cooldown_until", None)
        note(st, "autopilot enabled" if body.enabled else "autopilot paused (the current run, if any, continues)")
    if body.limits is not None:
        st["limits"] = body.limits
    save_state(st)
    return {"enabled": bool(st.get("enabled")), "limits": st.get("limits") or {},
            "discover_when_empty": bool(st.get("discover_when_empty"))}


@router.post("/retry/{conjecture_id}")
def retry_parked(conjecture_id: str, db: Session = Depends(get_db), _: dict = Depends(current_user)):
    c = db.get(Conjecture, conjecture_id)
    ap = focus.metadata(c) if c else {}
    if not c or c.status not in focus.ELIGIBLE or not ap.get("parked"):
        raise HTTPException(status_code=404, detail="No eligible parked attack for this problem.")
    if focus.disposition(ap["parked"]) != "interrupted":
        raise HTTPException(status_code=409, detail="Only an interrupted attack can be requeued.")
    c.extraction_details = {**(c.extraction_details or {}), "autopilot": {
        k: v for k, v in ap.items() if k not in ("parked", "precheck")
    }}
    db.commit()
    return {"requeued": True}


@router.post("/export")
def export_now(db: Session = Depends(get_db), _: dict = Depends(current_user)):
    queued = request_export(db)
    db.commit()
    return {"queued": queued}
