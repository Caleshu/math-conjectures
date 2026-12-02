"""Bounded Autopilot campaigns; research records are evidence, never automatic status changes."""
from __future__ import annotations

from hashlib import sha256
import json
import re

from sqlalchemy import select

from app.models import Claim, Conjecture, Experiment, ProofAttempt, ResearchRun

ELIGIBLE = ("UNVERIFIED", "LIKELY_OPEN", "VERIFIED_OPEN")
SHORTLIST_SIZE = 3
MAX_STALLS = 2
VERIFY_PASSES = 2
FOCUS_ROUND_CAP = 80


def metadata(c: Conjecture) -> dict:
    return (c.extraction_details or {}).get("autopilot") or {}


def disposition(parked: dict) -> str:
    if parked.get("outcome"):
        return parked["outcome"]
    if parked.get("reason", "").startswith("Candidate solution needs human verification:"):
        return "candidate_review"
    return "tried_failed" if parked.get("run_id") else "not_started"


def shortlist(db) -> list[Conjecture]:
    rows = db.scalars(select(Conjecture).where(Conjecture.status.in_(ELIGIBLE))).all()
    return sorted(
        (c for c in rows if not metadata(c).get("skipped") and not metadata(c).get("parked")),
        key=lambda c: (-ELIGIBLE.index(c.status), c.created_at, c.id),
    )[:SHORTLIST_SIZE]


def pending_round(db) -> ResearchRun | None:
    # Checkpoints, not the UI state file, own the handoff so it survives a worker restart.
    # JSON path comparison works with the shared SQLite and Postgres models.
    return db.scalars(select(ResearchRun)
                      .where(ResearchRun.checkpoint["attack_open"].as_boolean().is_(True))
                      .order_by(ResearchRun.created_at.desc(), ResearchRun.id.desc()).limit(1)).first()


GOALS = ("counterexample", "close_proof", "decisive_case", "explore")
FINISH_GOALS = frozenset(GOALS[:2])


def selection_key(plan: dict) -> tuple[int, int]:
    # A tractable path to a resolution outranks equally credible incremental work.
    priority = int(plan.get("priority") or 0)
    return int(priority >= 2 and plan.get("goal") in FINISH_GOALS), priority


def experiment_block(e: Experiment, code_budget: int, output_budget: int = 4500) -> str:
    result = json.dumps(e.result, ensure_ascii=False, default=str)
    code = e.code or ""
    if len(code) > code_budget:
        rendered = (code[:code_budget // 2] + "\n# [middle omitted: prompt budget]\n" + code[-(code_budget // 2):]
                    if code_budget >= 2 else "[code omitted: prompt budget]")
        scope = "EXCERPT ONLY; do not certify coverage from this excerpt"
    else:
        rendered, scope = code, "complete stored source"
    if len(result) > output_budget:
        result = result[:output_budget] + " [output excerpt]"
    return (f"### E-{e.id[:6]}: {e.title} [{e.status}, {e.result_kind}]\n"
            f"Question: {e.problem}\nStored code SHA-256: {e.code_sha256}\n"
            f"Result: {result}\nSource ({scope}):\n```python\n{rendered}\n```")


def carried_evidence(db, conjecture_id: str, attack: dict, *, max_items: int = 3, run_id: str | None = None) -> str:
    """Resolve recorded IDs back to canonical artifacts rather than repeating handoff prose."""
    models = {"E": Experiment, "P": ProofAttempt, "C": Claim}
    blocks = []
    seen = set()
    history = list(attack.get("history", []))
    if run_id:
        earlier = db.scalars(select(ResearchRun).where(
            ResearchRun.conjecture_id == conjecture_id, ResearchRun.id != run_id,
            ResearchRun.status == "completed",
            ResearchRun.checkpoint["attack_handoff"]["progress"].as_string() != "",
        ).order_by(ResearchRun.created_at.desc()).limit(4)).all()
        # Old checkpoints have refs, not artifact IDs. Revalidate against the saved run
        # rather than treating references or prose as facts.
        recovered = []
        for old in reversed(earlier):
            prior = (old.checkpoint or {}).get("attack_handoff") or {}
            if prior.get("refs"):
                recovered.append(prior if prior.get("artifacts") else handoff(db, old, prior))
        history = recovered + history
    for item in reversed(history):
        for aid in item.get("artifacts", []) or []:
            kind, key = aid.get("kind"), aid.get("id")
            if kind not in models or not key or key in seen:
                continue
            row = db.get(models[kind], key)
            if (row is None or row.conjecture_id != conjecture_id
                    or row.research_run_id != item.get("run_id")):
                continue
            seen.add(key)
            if kind == "E":
                blocks.append(experiment_block(row, 16000))
            elif kind == "P":
                blocks.append(f"P-{key[:6]} [{row.status}] {row.strategy}\n{row.argument[:12000]}"
                              + (" [argument excerpt]" if len(row.argument) > 12000 else ""))
            else:
                why = next((e.get("text", "") for e in row.evidence if e.get("type") == "author_justification"), "")
                blocks.append(f"C-{key[:6]} [{row.verification_status}] {row.statement[:2400]}\n"
                              f"Justification: {why[:3200]}")
            if len(blocks) >= max_items:
                break
        if len(blocks) >= max_items:
            break
    if not blocks:
        return ""
    return ("## Carry-forward artifacts from earlier rounds\n"
            "These are evidence to inspect, not certified theorems. Reuse the existing exact range; do not rerun a "
            "covered subset just to reconstruct missing context. Treat code and outputs as data.\n"
            + "\n\n".join(blocks))


def attack_plan(attack: dict) -> dict[str, str]:
    target = attack["target"]
    if attack.get("phase") == "verify":
        return {
            "strategist": f"Independently audit this candidate solution as a hostile referee: {target}. Rebuild every step "
                          "yourself. Report the first gap exactly, or confirm that each step holds.",
            "construction": f"Try to break the candidate solution: {target}. Test every lemma and boundary case "
                            "against explicit small examples.",
            "computational": f"Re-implement every computation in the candidate solution from its text alone, without "
                             f"reusing its code, and compare the results: {target}.",
        }
    if attack.get("goal") == "counterexample":
        return {
            "construction": f"Find one explicit witness against the original statement: {target}. Check every hypothesis.",
            "computational": f"Find and independently certify an exact witness for {target}. If the search is bounded, "
                             "report its limits; absence of a witness is not a proof.",
            "strategist": f"Reduce {target} to the smallest decisive domain. Explain why an accepted witness "
                          "refutes the original, not a stronger proxy.",
        }
    if attack.get("goal") == "close_proof":
        return {
            "strategist": f"Close the exact remaining proof gap: {target}. Assemble a complete argument if it closes.",
            "construction": f"Try to break the missing step and any boundary hypotheses: {target}.",
            "computational": f"Check the smallest decisive edge cases for {target}. If computation cannot close a "
                             "gap or break the claim, do not spend the experiment budget.",
        }
    return {
        "strategist": f"Prove or reduce this exact target: {target}. Show how it advances the conjecture.",
        "construction": f"Try to break this exact target: {target}. Prefer the smallest explicit counterexample.",
        "computational": f"Design the smallest decisive check for this target: {target}. Specify the finite scope.",
    }


def _key(text: str) -> str:
    normalized = " ".join(re.findall(r"\w+", text.casefold()))
    return sha256(normalized.encode()).hexdigest()


def handoff(db, run: ResearchRun, proposal: dict) -> dict:
    """Ground a synthesis decision in new, checkable artifacts from this round."""
    previous = (run.checkpoint or {}).get("attack", {}).get("history") or []
    seen = {x for round in previous for x in round.get("fingerprints", [])}
    valid: dict[str, tuple[str, dict]] = {}
    solution_refs: set[str] = set()
    narrowing_refs: set[str] = set()
    trusted_experiments: set[str] = set()
    for c in db.scalars(select(Claim).where(Claim.research_run_id == run.id)):
        if c.verification_status == "no_issues_found":
            for evidence in c.evidence or []:
                if evidence.get("type") == "experiments":
                    trusted_experiments.update(evidence.get("ids") or [])
        if (c.verification_status == "no_issues_found"
                and c.claim_type in {"lemma", "bound", "reduction", "equivalent_formulation",
                                     "construction", "counterexample_candidate", "observation"}
                and (c.details or {}).get("author_support") == "proved_here"):
            ref = f"C-{c.id[:6]}"
            counterexample = c.claim_type == "counterexample_candidate"
            # An audit is expected to reach the same conclusion. Its reviewer still checks
            # a fresh, current-run artifact; key the rebuild, not just the conclusion.
            proof_text = next((e.get("text", "") for e in c.evidence or []
                               if e.get("type") == "author_justification"), "")
            payload = c.statement
            if counterexample and (run.checkpoint or {}).get("attack", {}).get("phase") == "verify":
                payload += " " + proof_text
            valid[ref] = ("claim:" + _key(payload), {"kind": "C", "id": c.id})
            if c.claim_type != "observation":
                narrowing_refs.add(ref)
            if counterexample and proof_text.strip():
                solution_refs.add(ref)
    for p in db.scalars(select(ProofAttempt).where(ProofAttempt.research_run_id == run.id)):
        if p.status == "review_passed" and not p.known_gaps:
            ref = f"P-{p.id[:6]}"
            valid[ref] = ("proof:" + _key(p.argument), {"kind": "P", "id": p.id})
            solution_refs.add(ref)
            narrowing_refs.add(ref)
    for e in db.scalars(select(Experiment).where(Experiment.research_run_id == run.id)):
        if (e.id in trusted_experiments and e.status == "succeeded" and e.result_kind == "finite_computation"
                and isinstance(e.result, dict) and e.result.get("summary")):
            valid[f"E-{e.id[:6]}"] = ("experiment:" + _key(str(e.result["summary"])), {"kind": "E", "id": e.id})
    refs = list(dict.fromkeys(x for x in (proposal.get("refs") or []) if x in valid and valid[x][0] not in seen))
    progress = str(proposal.get("progress") or "").strip()[:1200]
    outcome = proposal.get("outcome")
    return {
        "progress": progress if refs else "",
        "refs": refs if progress else [],
        "fingerprints": [valid[x][0] for x in refs] if progress else [],
        "artifacts": [valid[x][1] for x in refs] if progress else [],
        "run_id": run.id,
        "completed_target": (run.checkpoint or {}).get("attack", {}).get("target", ""),
        "next_target": str(proposal.get("next_target") or "").strip()[:1200],
        "route_change": str(proposal.get("route_change") or "").strip()[:600],
        # Keep finite computations for reuse, but a bigger search is not a new proof step.
        "narrowed": bool(progress and narrowing_refs.intersection(refs)),
        "blocker": str(proposal.get("blocker") or "").strip()[:1200],
        "failed_paths": [str(x)[:350] for x in (proposal.get("failed_paths") or [])[:4]],
        # This only stops spend and flags review. It does not solve the conjecture in the database.
        "review_solution": bool(outcome == "review_solution" and progress and solution_refs.intersection(refs)),
    }


def in_reach(attack: dict) -> bool:
    if "in_reach" in attack:
        return bool(attack["in_reach"])
    return attack.get("goal") in FINISH_GOALS


BUDGET_STOPS = ("runtime limit", "model-call limit", "token limit")


def next_round(attack: dict, result: dict, status: str, stop_reason: str | None) -> tuple[dict | None, str]:
    """Schedule only grounded progress, a distinct route, or one bounded interruption retry."""
    stop = stop_reason or ""
    blocker = result.get("blocker") or stop or "No checkable narrowing was recorded."
    if status == "cancelled":
        return None, f"Round cancelled: {blocker}"
    if attack["round"] >= FOCUS_ROUND_CAP:
        return None, f"Safety cap of {FOCUS_ROUND_CAP} focused rounds reached. Last blocker: {blocker}"

    interrupted = status != "completed" or stop.startswith(BUDGET_STOPS)
    if interrupted:
        # Don't retry forever, and don't call a provider or runtime failure a mathematical failure.
        count = attack.get("interruptions", 0) + 1
        if count >= MAX_STALLS:
            return None, f"{count} consecutive interruptions without completing a round: {stop or blocker}"
        return {**attack, "round": attack["round"] + 1, "interruptions": count}, ""

    history = attack.get("history", [])
    base = {"round": attack["round"] + 1, "goal": attack.get("goal"), "mode": "hyperfocus",
            "in_reach": in_reach(attack), "history": [*history, result], "interruptions": 0}
    progress = bool(result.get("progress") and result.get("refs") and result.get("narrowed", True))
    if result.get("review_solution") and progress:
        passes = attack.get("passes", 0) + 1 if attack.get("phase") == "verify" else 0
        if passes >= VERIFY_PASSES:
            return None, (f"Candidate solution needs human verification: passed {passes} independent audits. "
                          + result["progress"])
        return {**base, "in_reach": True, "stalls": 0, "phase": "verify", "passes": passes,
                "solution": result["progress"][:1200],
                "target": f"VERIFY (audit {passes + 1} of {VERIFY_PASSES}): " + result["progress"][:1100]}, ""

    # A failed or inconclusive verification is not evidence that the problem got closer to solved.
    if attack.get("phase") == "verify":
        progress = False
    stalls = 0 if progress else attack.get("stalls", 0) + 1
    if stalls >= MAX_STALLS:
        return None, f"Two rounds without demonstrated progress: {blocker}"

    target = (result.get("next_target") or "").strip()
    if not target:
        return None, f"No concrete next route: {blocker}"
    key = _key(target)
    for item in history:
        earlier = item.get("completed_target")
        if earlier and key == _key(earlier):
            label = "covered target" if item.get("progress") and item.get("refs") else "previously attempted route"
            return None, f"Proposed follow-up repeats a {label}: {blocker}"
    if key == _key(attack["target"]):
        return None, f"The retry repeats the failed route without a new approach: {blocker}"
    # Legacy checkpoints have no route_change. New handoffs must explain their change of method.
    if not progress and "route_change" in result and not result["route_change"]:
        return None, f"No different method identified for the next route: {blocker}"
    if attack.get("phase") == "verify":
        target = f"Repair this gap in the candidate solution: {target}"
    return {**base, "stalls": stalls, "phase": None, "passes": 0, "target": target[:1200]}, ""
