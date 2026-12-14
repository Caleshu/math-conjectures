"""Conservative, deterministic checks on the separate AI referee's response."""

SCOPES = {"full_statement", "restricted", "unclear"}


def audit_proof(record: dict, review: dict, known_gaps: list | None) -> dict:
    scope = review.get("scope")
    key_check = review.get("key_check")
    record = {**record, "scope": scope if isinstance(scope, str) and scope in SCOPES else "unclear",
              "key_check": key_check.strip() if isinstance(key_check, str) else ""}
    if record["verdict"] == "no_issues_found":
        reasons = []
        if record["scope"] == "unclear":
            reasons.append("The review did not establish the argument's scope.")
        if not record["key_check"]:
            reasons.append("The review did not reconstruct a decisive inference or check a witness.")
        if known_gaps:
            reasons.append("The submitted argument still lists an open gap; save a revised argument before passing it.")
        if reasons or record["issues"]:
            record["verdict"] = "needs_work"
            record["issues"] = [*record["issues"], *({"kind": "unsupported_step", "detail": x} for x in reasons)]
    return record


def proof_review_outcome(proofs) -> str:
    scopes = {
        p.reviewer_feedback[-1].get("scope")
        for p in proofs if p.status == "review_passed" and p.reviewer_feedback
    }
    if "full_statement" in scopes:
        return "Full-statement candidate passed AI review; not formally verified."
    if "restricted" in scopes:
        return "Only a restricted result passed scope-checked AI review."
    if not proofs:
        return "No written proof or disproof candidate recorded."
    if any(p.reviewer_feedback for p in proofs):
        return "No candidate passed scope-checked AI review; see the review for blockers."
    if any(p.status == "awaiting_review" for p in proofs):
        return "Candidate awaiting review; no scope-checked pass yet."
    return "No candidate passed scope-checked AI review."
