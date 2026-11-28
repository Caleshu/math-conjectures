# Erdős #614 at n = 2k: status (2026-11-28)

**Claim.** For every k ≥ 3 (M = k+1 ≥ 4), f(2k, k) = (k−1)(3k−2)/2.
Equivalently, the complement H of any graph on 2k vertices in which every k+2 vertices have maximum degree ≥ k
(that is, H has no k+2 vertices inducing minimum degree ≥ 2) satisfies e(H) ≤ C(M,2) + M − 2.
Equality holds for K_M with M − 2 pendant vertices.

**Status: PROVED (computer-assisted), pending independent re-implementation. Not refereed.**
Proof by GPT-6.2 Astra (Codex), audited line by line by Claude (Opus 5.5):
- §1 U2: reversed core-deletion order plus a completion lemma. Fully proved.
- §3 core reductions (Claude's L1–L3, re-proved).
- §4 minimum degree ≥ 3: analytic for M ≥ 128. For 7 ≤ M ≤ 127, an exact-integer verifier over 7,744 (M, m) pairs,
  by induction on M (maximum bound − target = 0).
- Bases M = 4, 5, 6: exhaustive nauty enumeration (geng -d2 plus a validity checker).
Outstanding: a second verifier written from the text alone; an independent check of the M = 7 enumeration table.

**Earlier results (Claude):**
- The counterexample family Γ_M (K_{M−1} − ab, a vertex v ~ a, b, and a cycle of length M−1 through v):
  valid, with b = M branch vertices and no vertex of degree ≥ M−1. It breaks the step
  "b ≥ M forces a forbidden set" and makes the F/G reduction vacuous.
- Exhaustive maxima for valid graphs C with δ ≥ 2:
  M = 6, m = 8..10: 12, 13, 16; M = 7, m = 9..12: 13, 15, 18, 22 (Astra).

**Scope.** This settles only the endpoint n = 2k. Together with the existing repo result (k+2 ≤ n ≤ (3k+2)/2), the
middle range is claimed separately by an unaudited Astra write-up. Erdős #614 for general n remains open.
