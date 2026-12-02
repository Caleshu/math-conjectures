# Focused research workflow

The unit of work is one exact proof gap, not one completed model run. This workflow takes inspiration from the public research process described by [Cinna Davis’s project](https://itsdavis.com/solved-conjectures/results/erdos-general-position-pinned-distances/) without assuming access to its private setup.

1. **Pick a finishable target.** Start from the original paper or pinned formal declaration. Check what has already been proved, and pick one missing lemma or one precise counterexample target. Prefer closing a published claim over extending another finite table.
2. **Pass the math forward.** Give the next attempt the exact statement and hypotheses, proof facts with sources, a link to the prior proof or counterexample, and the shortest description of why the previous route failed. Separate checked facts from leads. A timeout or a new phrasing of the same target is not progress.
3. **Work one target at a time.** Have the solver derive a proof and a separate reviewer reconstruct it or try to break it. Ask for the smallest decisive witness or test. Computation must record its exact bounds and be independently replayable.
4. **Gate status on evidence.** A full proof or valid counterexample can change the homepage status. An exact finite result or scoped lemma belongs in the corresponding proof notes with its limited scope. Lean verification must identify the exact theorem; a runnable checker or an AI review is not the same as Lean verification. Do not claim priority without a separate source check.
5. **Stop a stalled line.** After two attempts without checkable progress, including timeouts, record the obstruction and park that line. Reopen only for a genuinely new idea, source, or witness. This is a review rule for this pilot, not a claim that the live scheduler already enforces it on every failure.

## Handoff template

- **Exact target and source:** the statement, hypotheses, and source link or pinned revision.
- **Already checked:** proof facts, exact ranges and artifacts. State what is not proved.
- **Failed approaches:** what was tried and the concrete reason to not repeat it.
- **Next proof gap:** one statement to prove or disprove and what evidence would close it.
- **Independent review:** replay instructions or the precise step an independent reader must reconstruct.

## Pilot: Wu’s Mersenne prime-pair conjecture (A000225)

Use the [pinned Lean predicate](https://github.com/lefttosolve2/open-math-agents/blob/4cb0811e6d29982e2f1f7b1d24947ea2468caf2e/statements/oeis-a000225.lean), which says *not prime*. At m=1 its only candidate is zero, so that case is settled and must not be reconsidered. The power-of-two direction and the [exact certificates through m=1599](./WuA000225VerifiedRange.md) are starting evidence, not new targets.

For L=m+1=3·2^s, s≥1, prove or disprove that at least one admissible pair j<k gives a prime 2^L−2^j−2^k−1. Only gaps 2^s and 2^(s+1) can work. A finite search is an evidence-producing step, not a proof of the infinite claim. When searching, start beyond the verified range and give a replayable certificate rather than a probable-prime log. A candidate counterexample needs a checkable composite certificate for every admissible candidate. No change to the conjecture's status is warranted until the stated claim is resolved.
