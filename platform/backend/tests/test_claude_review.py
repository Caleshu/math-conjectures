import pytest

from app.db import session_scope
from app.llm.base import LLMResult
from app.models import AgentTask, Conjecture, LLMUsage, ProofAttempt, ResearchRun
from app.research import claude_review


def test_opt_in_review_is_separate_and_preserves_proof_status(monkeypatch):
    with pytest.raises(ValueError, match="Usage credits"):
        claude_review.review("dummy", "dummy")
    monkeypatch.setattr(claude_review, "require_subscription", lambda _: None)

    class Reviewer:
        def __init__(self, *_): pass

        def complete_json(self, **kw):
            assert "Local proof text" in kw["prompt"]
            assert "Private unrelated data" not in kw["prompt"]
            return LLMResult(provider="claude_code", model="test-model", data={
                "verdict": "gap", "scope": "Partial", "analysis": "Gap.", "first_check": "Try the boundary.",
            })

    monkeypatch.setattr(claude_review, "ClaudeCodeProvider", Reviewer)
    with session_scope() as db:
        c = Conjecture(slug="claude-review-test", title="T", field="test", original_statement="S",
                       normalized_statement="S", created_by="test")
        db.add(c)
        db.flush()
        r = ResearchRun(conjecture_id=c.id, limits={"provider": "codex", "max_model_calls": 50})
        db.add(r)
        db.flush()
        p = ProofAttempt(conjecture_id=c.id, research_run_id=r.id, strategy="check",
                         argument="Local proof text", status="awaiting_review", created_by="agent:swarm-01")
        db.add(p)
        db.flush()
        rid, pid = r.id, p.id
    tid = claude_review.review(rid, pid, credits_off=True)
    assert claude_review.review(rid, pid, credits_off=True) == tid
    with session_scope() as db:
        task = db.get(AgentTask, tid)
        assert task.status == "completed" and task.output["verdict"] == "gap"
        assert db.get(ProofAttempt, pid).status == "awaiting_review"
        assert db.query(LLMUsage).filter_by(subject_id=rid).count() == 0
        assert db.query(LLMUsage).filter_by(subject_id=tid).one().cost_usd == 0
