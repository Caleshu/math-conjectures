"""Deterministic, resumable proof-route assignments. No model writes the queue."""
GENERIC = (
    "Find an equivalent formulation with a reversible reduction.",
    "Prove a sharp structural decomposition into smaller instances.",
    "Seek a monotone invariant, potential, or explicit injection.",
    "Try an extremal argument around a minimal counterexample.",
    "Investigate an algebraic identity or a useful factorization.",
    "Analyze sharp asymptotics and the interface with finite instances.",
    "Seek one explicit near-counterexample and isolate why it fails.",
    "Look for a non-obvious family that defeats standard heuristics.",
    "Separate genuine boundary cases from those reducible by symmetry.",
    "Build an independent exact verification strategy for a candidate witness.",
    "Test whether a known analogue transfers and prove or refute the transfer.",
    "Isolate a necessary-and-sufficient local lemma for progress.",
)
BRESSOUD_GOULDEN = (
    "Bridge the intermediate coefficient gap of singleton carousels using exponential tilting and relative adjacent differences.",
    "Analyze winding at least three in near-minimal carousel orders; winding two already has the sharp d−1 bound.",
    "Seek an injection of singleton orders across intermediate adjacent-score layers beyond the known adjacent-swap bound.",
    "Derive a sharp weighted cut or score-discrepancy estimate for strongly connected singleton tournaments.",
    "Study dense asymmetric repeated-letter profiles where neither symmetry nor singleton swaps are applicable.",
    "Use q-binomial last-occurrence blocks to control first differences between the known exterior and central sign ranges.",
    "Construct a specific minimal positive dip in a structured non-carousel family, or prove this construction cannot yield one.",
    "Investigate complete unimodality for a strongly connected tournament built from uniform modules; do not confuse a quotient dip with a full dip.",
    "Control intermediate tails in a one-giant-letter family with a growing minority.",
    "Design a genuinely independent exact recurrence or witness certificate; do not repeat published singleton tests through nine.",
    "Use the ordinal-sum interleaving to bridge central and tail signs for a larger family than the existing small-component result.",
    "Find a deterministic replacement for Fourier near-peak approximation that gives relative coefficient differences.",
)
DELIVERABLES = (
    "Give an explicit candidate lemma with a proof or a precise gap.",
    "Try to break this route with the smallest concrete obstruction; if it survives, derive a necessary inequality.",
    "Attack the boundary or equality case first and give a falsifiable certificate.",
    "Start from the original definition and derive an alternative argument independent of existing heuristic steps.",
)


def proof_assignments(title: str, focus: str = "") -> list[tuple[str, str]]:
    normalized = title.lower().replace("–", "-").replace("—", "-")
    routes = BRESSOUD_GOULDEN if "bressoud" in normalized and "goulden" in normalized else GENERIC
    return [
        (f"swarm-{variation * len(routes) + index + 1:02}", f"{route}\n{deliverable}\n"
         f"Shared target: {focus or 'Resolve the stated conjecture or pin down one checkable obstruction.'}\n"
         "This is an independent slot. Return at most two claims and one complete argument. "
         "Separate known literature, evidence, and conjecture. Do not assert that the problem is solved if a gap remains.")
        for variation, deliverable in enumerate(DELIVERABLES)
        for index, route in enumerate(routes)
    ]

ADAPTIVE_SCOUTS = 8
ADAPTIVE_PASSES = 3
GATE_SCHEMA = {
    "type": "object",
    "properties": {
        "decision": {"type": "string", "enum": ["pursue", "stop"]},
        "reason": {"type": "string"},
        "lead": {"type": "string"},
        "gap": {"type": "string"},
        "checks": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["decision", "reason", "lead", "gap", "checks"],
    "additionalProperties": False,
}
GATE_SYSTEM = """You allocate research time, not certify proofs. Prefer stopping over repetitive or
speculative calls. Pursue only one named route if its output contains a new exact result,
explicit witness, or plausible step with a concrete remaining gap. Reject empty reports,
a finite scan with no witness, unsupported broad claims, and gaps already pursued in this
run. If pursuing, choose its exact route ID, state the narrow gap, and give at most two
non-overlapping checks that could resolve it. If stopping, explain precisely why."""
