# Persistent research checkpoint, 15 December 2026

These are **AI-assisted working drafts from MathResearchLab**, shared for reuse and independent review. They include partial arguments, failed routes, and finite checks. **None of the three open problems is resolved here.** No conjecture status or solved count changes. See the [previous checkpoint](../2026-12-13/) for earlier work.

## Where to start

- **Erdős #982, pinned distances in convex polygons.** [Checkpoint and proof map](Erdos982/PROGRESS25-20261215.md), [Jacobian bound](Erdos982/all-jacobian-20261215.md), [coordinate recovery](Erdos982/all-recovery-20261215.md), and [checker](Erdos982/check_all_recovery.py). The draft bounds the space of infinitesimal motions of a hypothetical counterexample, even without assuming convexity, when no three points are collinear. It does not exclude isolated counterexamples. [Problem statement](https://www.erdosproblems.com/982).
- **Wang–Wang's B₂₁₁ coloring problem.** [Research index](B211/README.md), [one dense independent class with periodic holes](B211/HoleOne.md), [whole missing-color pattern](B211/Hole422.md), and [period-quotient analysis](B211/Period1060.md). The drafts exclude specific periodic structures; the 212-versus-213 question for unrestricted colorings is still open in this work. [Source, §7](https://arxiv.org/html/2609.15081v1#S7).
- **Cassaigne–Finch U(4,b) even terms.** [Research index](Ulam4b/STATUS.md), [missing-residue argument](Ulam4b/missing-three.md), and [finite proof-trace checker](Ulam4b/missing_three.py). For the stated Mersenne-seed setting, the draft rules out a fifth even term preceded by a sufficiently long block missing a residue modulo three. It does not handle the unrestricted tail. [Source, Conjecture 1.1](https://emis.de/ft/51998#page=2).

## Replaying selected checks

From the relevant subdirectory, with Python assertions enabled:

- `Erdos982/`: `python3 -B check_all_recovery.py` (standard library). The replay checked 27,772 subsets, 6,880 deletion prefixes and 19,525 direction-weight cases; it also replayed exact coordinate recovery in test cases.
- `B211/`: `python3 -B vector.py` (standard library). This only replays the associated vector diagnostic, not the full collection of coloring exclusions.
- `Ulam4b/`: `python3 -B missing_three.py` (requires `cadical` on PATH with LRAT support). The replay verified 27 odd-exponent and 21 even-exponent finite cases.

These replays check finite subarguments. They do not independently certify the mathematical reductions. The snapshot contains text notes and source files only; it does not include compiled binaries or private chat logs.

## End-of-run addendum

These drafts were saved after the initial snapshot. They do not resolve the original conjectures.

- **Erdős #982:** [radial-motion and rank restrictions](Erdos982/PROGRESS26-20261215.md), with two checkers.
- **B₂₁₁:** [prime-frequency separation](B211/PrimeSeparation.md), [layer-pattern analysis](B211/HoleLayers.md), and [palette restrictions](B211/HoleLayerPalettes.md).
- **Finch:** [distance-to-support restrictions](Ulam4b/radius.md) and a [checker](Ulam4b/radius_check.py).
