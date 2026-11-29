"""Scheduler tests use an isolated database and never call providers, sandbox or GitHub."""
from contextlib import contextmanager

import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app import autopilot
from app.db import Base
from app.models import Claim, Conjecture, Experiment, ResearchRun
from app.research import focus
from tests.test_research import setup  # noqa: F401 - reused scripted-provider fixture


@pytest.fixture
def db_factory(monkeypatch):
    engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)

    @contextmanager
    def scope():
        with Session(engine) as db, db.begin():
            yield db

    monkeypatch.setattr(autopilot, "session_scope", scope)
    monkeypatch.setattr(autopilot, "save_state", lambda state: None)
    monkeypatch.setattr(autopilot, "_request_export", lambda db: None)
    yield scope
    engine.dispose()


def add(db, title, priority=None):
    ap = {} if priority is None else {"precheck": {"verdict": "likely_open", "attack": {
        "target": f"Prove {title} at n=6", "priority": priority,
    }}}
    c = Conjecture(slug=title.lower(), title=title, field="graph_theory", created_by="test",
                   original_statement=title, normalized_statement=title, extraction_details={"autopilot": ap})
    db.add(c)
    db.flush()
    return c.id


def complete(run, proposal=None):
    run.status = "completed"
    run.checkpoint = {**run.checkpoint, "attack_handoff": proposal or {
        "blocker": "The cut estimate is too weak.", "next_target": "Try a sharper cut estimate.",
    }}


def test_shortlist_sticks_through_progress_then_parks_and_switches(db_factory):
    with db_factory() as db:
        a, b, c, outside = [add(db, t, p) for t, p in [("A", 1), ("B", 2), ("C", 1), ("Outside", 3)]]
        assert [q.id for q in focus.shortlist(db)] == [a, b, c]
    st = {}
    autopilot._tick(st)
    with db_factory() as db:
        first = focus.pending_round(db)
        assert first.conjecture_id == b
        assert first.checkpoint["attack"]["round"] == 1
        assert first.limits["max_iterations"] == 1
    autopilot._tick({})  # Even if the state file is stale, a queued run is not duplicated.
    with db_factory() as db:
        assert len(db.scalars(select(ResearchRun)).all()) == 1
        complete(focus.pending_round(db))
    autopilot._tick({})
    with db_factory() as db:
        second = focus.pending_round(db)
        attack = second.checkpoint["attack"]
        assert second.conjecture_id == b and attack["round"] == 2 and attack["stalls"] == 1
        assert attack["target"] == "Try a sharper cut estimate."
        complete(second, {"progress": "Cut bound proved.", "refs": ["P-example"], "next_target": "Use the cut bound."})
    autopilot._tick({})
    with db_factory() as db:
        third = focus.pending_round(db)
        assert third.checkpoint["attack"]["stalls"] == 0
        assert third.checkpoint["attack"]["target"] == "Use the cut bound."
        complete(third)
    autopilot._tick({})
    with db_factory() as db:
        complete(focus.pending_round(db))
    autopilot._tick({})
    with db_factory() as db:
        assert focus.pending_round(db) is None
        parked = focus.metadata(db.get(Conjecture, b))["parked"]
        assert "Two rounds" in parked["reason"] and parked["outcome"] == "tried_failed"
    autopilot._tick({})
    with db_factory() as db:
        assert focus.pending_round(db).conjecture_id == outside


def test_precheck_parks_without_target_and_discovery_is_opt_in(db_factory, monkeypatch):
    with db_factory() as db:
        cid = add(db, "NoTarget")
    monkeypatch.setattr(autopilot, "precheck", lambda _: {
        "verdict": "likely_open", "reason": "No result", "attack": {"target": "", "priority": 0, "blocker": "No usable bound."},
    })
    called = []
    monkeypatch.setattr(autopilot, "promote_candidate", lambda db: called.append("promoted") or "new-id")
    autopilot._tick({})
    st = {}
    autopilot._tick(st)
    with db_factory() as db:
        assert focus.pending_round(db) is None
        assert focus.metadata(db.get(Conjecture, cid))["parked"]["reason"] == "No usable bound."
    assert not called and "Discovery is off" in st["waiting"]
    autopilot._tick({"discover_when_empty": True})
    assert called == ["promoted"]


def test_handoff_requires_current_reviewed_evidence_and_deduplicates(db_factory):
    with db_factory() as db:
        cid = add(db, "Target")
        run = ResearchRun(conjecture_id=cid, checkpoint={"attack": {"history": []}})
        db.add(run)
        db.flush()
        cl = Claim(conjecture_id=cid, research_run_id=run.id, claim_type="lemma", statement="An exact cut bound.",
                   created_by="test", details={"author_support": "proved_here"}, verification_status="needs_work")
        db.add(cl)
        db.flush()
        ref = f"C-{cl.id[:6]}"
        proposal = {"progress": "Cut bound proved", "refs": ["E-faked", ref], "outcome": "review_solution"}
        assert not focus.handoff(db, run, proposal)["progress"]
        cl.verification_status = "no_issues_found"
        db.flush()
        result = focus.handoff(db, run, proposal)
        assert result["refs"] == [ref] and result["review_solution"]
        run.checkpoint = {"attack": {"history": [result]}}
        assert not focus.handoff(db, run, proposal)["progress"]


def test_candidate_solution_stops_but_progress_has_no_round_cap(db_factory):
    with db_factory() as db:
        cid = add(db, "Bound", 3)
    autopilot._tick({})
    with db_factory() as db:
        complete(focus.pending_round(db), {"progress": "Exhibits a counterexample", "refs": ["C-case"],
                                          "review_solution": True})
    for audit in range(1, focus.VERIFY_PASSES + 1):  # a candidate is re-audited, not parked at once
        autopilot._tick({})
        with db_factory() as db:
            run = focus.pending_round(db)
            assert run.checkpoint["attack"]["phase"] == "verify"
            assert "independently audit" in focus.attack_plan(run.checkpoint["attack"])["strategist"].lower()
            complete(run, {"progress": "Exhibits a counterexample", "refs": [f"C-audit{audit}"], "review_solution": True})
    autopilot._tick({})
    with db_factory() as db:
        c = db.get(Conjecture, cid)
        assert c.status in focus.ELIGIBLE
        parked = focus.metadata(c)["parked"]
        assert parked["outcome"] == "candidate_review" and "human verification" in parked["reason"]
    follow, reason = focus.next_round({"round": 6, "stalls": 0, "target": "t"},
                                      {"progress": "partial", "refs": ["P-case"], "next_target": "Close gap"}, "completed", None)
    assert follow["round"] == 7 and not reason


def test_orchestrator_focus_uses_target_and_carries_failed_paths(setup):
    from app.research.orchestrator import Orchestrator
    from app.db import session_scope

    rid, script = setup({"max_iterations": 1, "max_experiments": 0})
    with session_scope() as db:
        run = db.get(ResearchRun, rid)
        run.checkpoint = {"attack_open": True, "attack": {"round": 2, "target": "Check exact Q6 cut inequality",
                           "stalls": 1, "history": [{"failed_paths": ["Naive parity failed for n=4"]}]}}
    assert Orchestrator(rid).run()["status"] == "completed"
    roles = {role for role, _ in script.calls}
    assert {"strategist", "construction", "reviewer", "orchestrator"} <= roles
    assert "literature" not in roles and "extremal" not in roles
    assert all("Naive parity failed for n=4" in prompt for role, prompt in script.calls if role == "strategist")
    with session_scope() as db:
        run = db.get(ResearchRun, rid)
        assert "Focused attack" in run.report_markdown
        assert run.checkpoint["attack_handoff"]["progress"] == ""


def test_api_exposes_focus_and_requeues_only_an_interrupted_attack(db_factory, monkeypatch):
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from app.api import autopilot as routes

    with db_factory() as db:
        active_id = add(db, "Active", 3)
        parked_id = add(db, "Parked", 1)
        autopilot._park(db, db.get(Conjecture, parked_id), "Need a sharper lemma.", outcome="tried_failed")
        interrupted_id = add(db, "Interrupted", 1)
        autopilot._park(db, db.get(Conjecture, interrupted_id), "Provider stopped.", outcome="interrupted")
        db.add(ResearchRun(conjecture_id=parked_id, status="completed", checkpoint={"attack_handoff": {
            "progress": "Exact finite range checked", "refs": ["E-recorded"], "review_solution": False,
        }}))
    autopilot._tick({})

    def provided_db():
        with db_factory() as db:
            yield db

    app = FastAPI()
    app.include_router(routes.router)
    app.dependency_overrides[routes.get_db] = provided_db
    app.dependency_overrides[routes.current_user] = lambda: {"id": "test"}
    monkeypatch.setattr(routes, "load_state", lambda: {})
    with TestClient(app) as client:
        data = client.get("/api/autopilot").json()
        assert data["focus"]["id"] == active_id
        assert data["focus"]["target"] == "Prove Active at n=6"
        assert data["parked"][0]["parked"]["reason"] == "Need a sharper lemma."
        assert data["recent_results"][0]["progress"] == "Exact finite range checked"
        assert data["recent_results"][0]["review_solution"] is False
        assert client.post(f"/api/autopilot/retry/{parked_id}").status_code == 409
        assert client.post(f"/api/autopilot/retry/{interrupted_id}").json() == {"requeued": True}
        data = client.get("/api/autopilot").json()
        assert data["parked"][0]["id"] == parked_id and data["queue"][0]["id"] == interrupted_id

def test_prior_round_carries_real_source_and_ignores_foreign_evidence(db_factory):
    with db_factory() as db:
        cid = add(db, "Carry")
        other = add(db, "Foreign")
        run = ResearchRun(conjecture_id=cid, checkpoint={"attack": {"target": "Original case"}})
        db.add(run)
        db.flush()
        proof_code = "# header\n" + ("# search branch\n" * 400) + "print('final checked result')"
        exp = Experiment(conjecture_id=cid, research_run_id=run.id, status="succeeded",
                         title="Exact search", problem="Check n=11", code=proof_code, code_sha256="digest",
                         result_kind="finite_computation", result={"summary": "No strict improvement"})
        db.add(exp)
        db.flush()
        cl = Claim(conjecture_id=cid, research_run_id=run.id, statement="No strict improvement",
                   claim_type="observation", verification_status="no_issues_found", created_by="test",
                   evidence=[{"type": "experiments", "ids": [exp.id]}])
        db.add(cl)
        db.flush()
        out = focus.handoff(db, run, {"progress": "Search complete", "refs": [f"E-{exp.id[:6]}"]})
        context = focus.carried_evidence(db, cid, {"history": [out]})
        assert out["completed_target"] == "Original case"
        assert proof_code in context and "complete stored source" in context
        assert not focus.carried_evidence(db, other, {"history": [out]})
        assert "EXCERPT ONLY" in focus.experiment_block(exp, 1500)


def test_prefers_finish_target_and_parks_exact_repetition(db_factory):
    with db_factory() as db:
        busy = add(db, "Bounded", 2)
        decisive = add(db, "Decisive", 2)
        c = db.get(Conjecture, decisive)
        meta = focus.metadata(c)
        c.extraction_details = {"autopilot": {"precheck": {
            **meta["precheck"], "attack": {**meta["precheck"]["attack"], "goal": "counterexample"}
        }}}
        assert focus.shortlist(db)[0].id == busy
    autopilot._tick({})
    with db_factory() as db:
        run = focus.pending_round(db)
        assert run.conjecture_id == decisive
        assert "exact witness" in focus.attack_plan(run.checkpoint["attack"])["computational"]
    following, reason = focus.next_round({"round": 3, "stalls": 0, "target": "new",
                                         "history": [{"completed_target": "Audit old case!", "progress": "done",
                                                      "refs": ["E-valid"]}]},
                                        {"next_target": "audit old case"}, "completed", None)
    assert following is None and "covered target" in reason

def test_hyperfocus_runs_one_solver_then_separate_review(setup):
    from app.research.orchestrator import Orchestrator
    from app.db import session_scope

    rid, script = setup({"max_iterations": 1, "max_experiments": 0})
    with session_scope() as db:
        run = db.get(ResearchRun, rid)
        run.checkpoint = {"attack_open": True, "attack": {"round": 8, "target": "Close the induction",
                          "mode": "hyperfocus", "stalls": 0, "history": []}}
    assert Orchestrator(rid).run()["status"] == "completed"
    assert {role for role, _ in script.calls} == {"strategist", "reviewer", "orchestrator"}


def test_legacy_rate_limit_does_not_revive_a_tried_problem(db_factory):
    with db_factory() as db:
        first = add(db, "Old", 3)
        second = add(db, "Fresh", 2)
        autopilot._park(db, db.get(Conjecture, first), "No way through.", outcome="tried_failed")
        db.add(ResearchRun(conjecture_id=first, status="failed", error="HTTP 429",
                          checkpoint={"launched_by": "autopilot"}))
    autopilot._tick({})
    with db_factory() as db:
        assert focus.pending_round(db).conjecture_id == second


def test_no_route_stops_without_manufacturing_a_retry():
    attack = {"round": 1, "stalls": 0, "target": "Try the cut"}
    follow, reason = focus.next_round(attack, {"blocker": "Not enough edges"}, "completed", None)
    assert follow is None and "No concrete next route" in reason
    follow, reason = focus.next_round(attack, {"next_target": "Try the cut!"}, "completed", None)
    assert follow is None and "repeats the failed route" in reason


def test_in_reach_problem_is_never_parked_for_stalls_and_gaps_reopen_solving():
    attack = {"round": 1, "stalls": 0, "target": "Close the last case", "goal": "close_proof", "history": []}
    for _ in range(focus.FOCUS_MAX_STALLS - 1):
        attack, reason = focus.next_round(attack, {"blocker": "Stuck on case 3"}, "completed", None)
        assert attack and not reason and "different method" in attack["target"]
    attack, reason = focus.next_round(attack, {"blocker": "x"}, "failed", "runtime limit")
    assert attack and attack["target"].startswith("Attack the same obstacle")  # interruption: same target again
    attack, _ = focus.next_round(attack, {"progress": "Claims proof", "refs": ["P-1"], "review_solution": True},
                                 "completed", None)
    assert attack["phase"] == "verify" and attack["passes"] == 0
    attack, _ = focus.next_round(attack, {"next_target": "Lemma 2 fails for n=5"}, "completed", None)
    assert attack["phase"] is None and "Lemma 2 fails" in attack["target"]


def test_out_of_reach_candidate_solution_is_also_verified():
    follow, reason = focus.next_round({"round": 2, "stalls": 0, "target": "t", "goal": "explore"},
                                      {"progress": "Found witness", "refs": ["E-1"], "review_solution": True},
                                      "completed", None)
    assert follow["phase"] == "verify" and follow["in_reach"] and not reason
