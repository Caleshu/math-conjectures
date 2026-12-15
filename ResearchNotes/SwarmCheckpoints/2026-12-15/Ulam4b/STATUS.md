# Private status, 2026-12-15

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This file supersedes the earlier investigation log. The exact even-set problem is **unresolved** by the present draft. A distinct pair always means two different Ulam terms and pair counts are unordered unless explicitly called ordered.

## Sources checked

* J. Cassaigne and S. R. Finch, *A class of 1-additive sequences and quadratic recurrences*, Experimental Mathematics 4 (1995), 49–60. [Page 50, Conjecture 1.1](https://emis.de/ft/51998#page=2) cites Finch 1992b, Conjecture 3. For each odd b≥5 the exact even set is conjectured to be {4,2b+4,4b+4}, with 4b²+2b−4 added exactly when b=2^m−1, m≥3. The authors prove the 1 mod 4 case in §4. Conjecture 6.1, pp. 59–60, asks for the first additional even in the exceptional case. Conjecture 1.1(b) also excludes every subsequent even.
* [F. Arévalo's page on regularity](https://fabianarevalo.com/finch-regularity) gives finite certificates, including b in {7,11,19,23,27,35,39,43} among the seeds congruent to 3 mod 4, and bounded checks at larger seeds. See the separate b=7 description in §4 for its fourth term. The full even-set target there is already in 1.1.
* Zixuan He, [*The first extra even term in an exceptional family of Ulam sequences*](https://doi.org/10.5281/zenodo.24798751), preprint dated 3 December 2026, reports an arbitrary-length binary check proving Conjecture 6.1 for all exceptional seeds. With h=b+1 and K=h/4 in that paper, its indices 16K²±4K are shifted down by 2h here, giving h²−3h and h²−h. Its statement leaves the later evens open. The present draft checks occurrence independently. A public literature refresh found no complete resolution of 1.1. This is not a priority claim.

## Proof map and current boundary

1. Read three-delay.md with core.py and bands.py. This is a proposed computer-assisted proof for every b≡3 mod 4, b≥7, where b+1 has an odd divisor greater than 1. Combine with §4 of the original paper for the full 1.1(a). The same binary count gives the first additional even at the exceptional seeds. The lifting argument in §4.1 was corrected during the review to retain 16 positions at the upper end and normalize the anchor before reducing the block number.
2. Read four-delay.md with four_base.py and four_start.py. For b=2^m−1 set T=2b²+b−2 and generate f from f_i=0 for i<0, f_0=1, f_i=[f_{i−2}+f_{i−b−2}+f_{i−2b−2}+f_{i−T}=1] for i>0. The fourth even is 2T. A later candidate is 2b+2n with n>T−b. The earlier proof and the recurrence agree up to any first failure. The finite phase-independent check covers all n for 3≤m≤8. For m≥9 the starting-interval argument proves two distinct odd pairs through n=3T, covering the last possible even-even sum as well.
3. Exact remaining condition at this checkpoint, for every m≥9 and n>3T, is that the count of p with 0≤p<n−p and f_p=f_{n−p}=1 never equals one. Exclusion at all such indices is equivalent to the remaining exact even-set claim. If there were any failure, use the first for that parameter, so that no unproved permanence assumption enters the reduction. A proof of two pairs throughout suffices. For any fixed parameter, the erasure check in four-delay.md §A is only a sufficient criterion. There is no justification yet for extrapolating its finite successes. The exploratory C++ SAT programs are outside the proof dependencies.

## Checks and dependencies

From this directory, use CPython 3.11+ with assertions enabled and the standard library. No network or third-party solver is used for these checks.

    python3 -B core.py
    python3 -B bands.py
    python3 -B four_base.py
    python3 -B four_start.py
    python3 -B audit.py

All five passed on this review. The core search closed with 22,797 states, 5,659 nodes and 43 terminal signatures. The first four implement finite reductions in the two proofs. The fifth performs independent diagnostics including direct Ulam generation, integer convolution of the exceptional prefix, comparisons of the row and anchor lifts, and a separate queue and pair-count implementation of the six finite certificates. Its finite comparisons do not replace the proofs of the reductions. No external review is implied.

For independent verification, derive the grid and the exceptional cutoff directly from the scalar recurrence. Reimplement the binary machine with unmerged ordered summand states and saturating counts at four. Compare its terminal predicates to the interval sums, then reproduce closure over all binary lengths. Check the two insertion rules and the endpoint comparisons in the band proof manually, independently enumerate the ten-bit reverse transition and the two front phases, and check both the row lifts and the strong-pair transport on the four-delay side. For any proposed tail proof verify that all reflected indices are positive when using the recurrence, diagonal pairs are discarded and unordered pairs cannot be counted twice.

## Subsequent extension in this turn

four-extension.md and four_extension.cpp give a further proposed computer-assisted proof for 3T<n≤4T uniformly over all exceptional parameters. Read these after four-delay.md. With assertions enabled the C++17 standard-library checker passed the four finite bases and all 32 spatial phases over the representative times. It includes 53 supplementary cases where a short anchor test by itself was insufficient. Thus the remaining tail now starts at n>4T for m≥9. The files with names grid, cover, seam, chain, adapt and profile are exploratory and are independent of the proof. To check the new step independently, implement the two-column state update with scalar E gates, compare the representative row insertions and the high-to-low phase change, then verify the two disjoint contradiction intervals for every mask.

## Independent arithmetic check and additional identities

The supplementary square.md writes the exceptional prefix on two parity grids as a simple pair of Pascal masks. It derives some necessary identities for a reflected word disjoint from the first T+2C positions. A possible singleton in that range can violate disjointness, and even in its absence the identities leave bits free.

The separate implementation audit_extension.cpp passed all 32 phases and the 53 supplementary cases. It uses the square description to build the initial array, computes the next rows by the grid rule, compares the insertion at h=16384, then runs the exclusion argument on the representative. Its states retain the full 16-bit columns. Its five-step tables are made by scalar exact-one gates. It sorts times by their full known masks to reuse equal prefixes. It also checks selected cases and all 53 supplementary cases with scalar gates directly. There is no shared source code with four_extension.cpp, but both use the same mathematical reduction. The independent run does not include the four finite base sizes checked in four_extension.cpp. The commands were

    clang++ -std=c++17 -O3 audit_extension.cpp -o audit_extension
    ./audit_extension 0 1
    ./audit_extension 2 8
    ./audit_extension 9 15
    ./audit_extension 16 22
    ./audit_extension 23 31

All files are private research material. This second check does not change the remaining range of cases.

## Additional tail work

The remaining range is still m≥9 and n>4T. The following private notes are separate from the computer-assisted proof through that boundary.

* cyclic.md proves a period for the auxiliary three-delay word and records exactly where the fourth input changes it.
* strip-limits.md proves that a relaxation with free boundary data and fixed time height can lose all information across enough layers. It also gives a singleton in the lifted problem when the long-step identification is omitted. Neither is a counterexample to Conjecture 1.1.
* scalar-gap.md and one-more.md derive bounds on gaps in the four-delay word. The sharper of the two excludes T−h consecutive zeros, with h=b+1. The proofs use the position of T relative to C, and the sharper one uses a calculation with binary binomial coefficients.
* two-bits.md proves at least two ones in every T consecutive positions at nonnegative indices. It uses scalar-gap.md. This strengthens the erasure criterion when a possible nonzero reflected position is left over.
* inverse.md and inverse-grid.md treat exact inversion under stated initial and boundary hypotheses. The infinite-column test is for the lifted lattice, where its time −1 boundary and the full inverse direction are assumed. The second note gives the exact scalar parity formulas too. A possible further singleton has not been shown to imply those inverse boundary hypotheses.

To check these notes independently, verify the index identities on the scalar word before counting sites in any lifted array. In the gap arguments in particular check the first level where a prior block overlaps the range being inverted. In the other direction, in any attempted disjointness argument distinguish an entirely disjoint reflected word from one with a single unordered pair and a possible equal-index overlap. The supplementary notes prove neither the required erasure for all exponents nor the impossibility of all such overlaps.

The supplementary state-support.md gives a necessary neighbor condition on the support in any T-bit state. It restricts the separation of two active sites to four residues modulo C or the distance two if those are the only active sites and the last two bits vanish. The supplementary boundary.md gives repeated bits with spacing T−C up to an explicit index depending on the preceding gap. Neither condition yet excludes a later singleton. These notes are independent of the finite certificates and the proof up to 4T.

## Parity and periodicity restrictions

The exact tail remains unresolved. The following additions are independent of the proof through 4T.

* disjoint-extension.md constructs an explicit avoiding array on every independent layer of the lifted recurrence. It identifies the missing scalar wrap that invalidates this construction for the actual sequence.
* parity-filters.md proves both parities of the index occur in every 2T-block, gives a seven-offset same-parity rule and an opposite-parity rule by a binary polynomial identity. These are parities of odd-term indices. All underlying Ulam terms in f are odd.
* short-period.md proves a counterexample at n>4T, m≥9 cannot have a period at most 2h on its length T+2h block ending at n. It also proves residue support bounds in 21T and 23T positions without assuming a period. For independent verification check the signed cycle sums in the graph lemma, the tree minors, the exceptional residues in the translate count, and the two-lane congruences. The arithmetic diagnostics in audit_parity.py passed with python3 -B audit_parity.py. The periodic examples at the end of that code obey a homogeneous recurrence with different starting data and omit a sum modulo a period. They do not contradict the conjecture.

The other recent searches using local SAT, finite periods and linear implications are exploratory only. No step of the proposed proofs requires those programs.

## Input graph

contact-graph.md gives a necessary condition in terms of a bipartite graph drawn on a cylinder. For an oriented pair (p,q) at sum n with b≡3 mod 4, any path from the red p to blue q using the four preceding sums has length at least b²−(b+5)/2. These two vertices need not be connected by the degree constraints alone. The index and degree calculations passed python3 -B audit_contact.py. The remaining range and proof dependencies are unchanged.

## Limits on transport and weight-two states

The auxiliary kernel-limit.md and kernel_check.py rule out a specific class of translation-invariant sum inequalities using the four forward child bits and the current bit on each summand. The hypotheses include cyclic examples with independent delays. They are essential to the stated argument. The check of a rank lower bound modulo 127 passed with python3 -B kernel_check.py. For independent verification recheck the examples from the homogeneous recurrence, form the equations for differences of cyclic scores separately, and compare the rank to the space of the three reindexing identities.

The auxiliary drops.md gives a further necessary condition on a T-bit state which drops to two ones under a shift. For h=2^m≥32 it leaves two possibilities, both requiring a spacing T−3b−2. This is an implication, with no assertion that either possibility is reachable. Check this proof by tracing paths to the first site of the specified interval, paying attention to when a final C or M is allowed and to the positive output requirement in backward steps. The result does not assume any assertion about a later singleton, and it does not resolve the remaining range m≥9, n>4T.

## Reflected windows and triple inputs

The supplemental reflected-window.md constructs arbitrarily long intervals with the scalar recurrence, both parities and the stated gap bounds, and just one distinct pair on reflection. The starting block differs from that of the Ulam sequence. This illustrates why interior equations and some spacing bounds alone do not suffice. For independent verification check the no-carry and injectivity inequalities before applying binomial parity. The scalar recomputation in window_check.py passed.

The additional note triple-inputs.md bounds the corresponding number of pairs in the set of positions with exactly three active inputs. A parity identity relates these numbers to earlier and later sums. Its terms at later sums are uncontrolled. Recheck the diagonal correction by squaring the indicator series modulo four. The diagnostics in triple_check.py passed. Neither supplement changes the remaining range m≥9, n>4T.

## A further restriction on the final block

axes-period.md excludes a local period d on T+d entries ending at a putative n>4T whenever 2 lcm(8,d/gcd(C,d))≤h−7. This includes all divisors of h²/2. The proof uses the paired square and a fixed finite Boolean implication, checked in axes_period.py with 32 branches and 8 second-stage phases. An independent check could build the listed gate boxes and test the twelve relevant single-cell assumptions by a separate SAT solver. The note also quantifies a restricted conclusion when an interval avoids a prescribed repeated mask. No general periodicity or repeated-mask hypothesis for the outstanding indices has been established.

The last section of axes-period.md strengthens that exclusion to lcm(16,d/gcd(C,d))≤h−11, including all d dividing h². The separate supplemental checker axes_robust.py ran successfully with CaDiCaL 3.1.0 on the path. It reconstructs proofs by unit propagation from positive LRAT hints. It is independent of the main results through 4T.

## Growth in the inverse grid

inverse-degree.md gives a ten-site initial set with an exact solution on the free inverse grid. At times t=4·2^m a specific column has binomial degree mt+1 and hence a period greater than mt. This disproves a tentative bound linear in t even for a fixed finite seed. The independent parts to verify are the spatial four-step identity, the finite gate table and the two-block polynomial matrix product in (2). The standard-library finite check and separate small-degree diagnostics in inverse_degree.py passed. This is a limitation on an auxiliary approach, with no assertion that the seed occurs in a scalar Ulam sequence.

## A further restriction on drops

The supplement drop-b.md rules out configuration B from drops.md uniformly for h=2^m≥32. Its fixed seven-row calculation in drop_b.py passed, with 65,536 starting pairs and three final pairs meeting the conditions. For independent verification derive the integer support estimate (2), check all inversions at the initial bit, re-enumerate the seven-row implication and trace the two forced opposite parities of L. After this step only configuration A from drops.md remains possible for a drop to weight two. The separate question about a first fifth even term for m≥9, n>4T remains unresolved.

## A further period class and the exact initial holes

period-bc.md excludes periods d dividing T+M on a block of length T+d ending at n>4T for h≥512. The eight fixed Boolean implications passed python3 -B period_bc.py using the proof-hint reconstruction from axes_robust.py. For independent verification check the fold modulo bC, the eight masks and the vanishing assertions for two consecutive rows.

restart.md classifies exactly the positions with no pair in the initial interval from M through T−b. It also proves a later singleton must have at least three active sites among the T positions ending at that sum. In fact it excludes explicitly described offsets after a drop to two sites. The diagnostics in restart_check.py passed. Verify the binary description of missing sums using both possible carries, and the restart by tracing the first long inputs after the two-site state. These supplementary results leave the general range m≥9 and n>4T unresolved.

## Short periods along b and long gaps modulo three

wave.md proves there are at least two distinct pairs at n>4T for h≥512 if the T+d entries ending at n have period d with d/gcd(d,b)≤h/2. The edge argument is uniform, and the remaining odd periods use a finite floor-profile calculation. The diagnostics in wave_check.py and the exact calculation in wave_odd.py passed. To recheck independently, verify the counting masks for times 1 through 8, the row shifts at the edge, and the enumeration of simultaneous floors.

missing-three.md proves that a block of 5T+2C entries omitting one class modulo three forces eventual periodicity and excludes every later singleton for h≥512. The implications for even and odd exponents are different. The 48 finite implications in missing_three.py passed with reconstruction of proof hints, and a separate mask comparison passed at larger h. Recheck the exact period lengths, the reductions to the smaller recurrences, and the mask lifts before reconstructing the finite implications. In general neither the period hypothesis nor the residue gap has been established, so m≥9 and n>4T remain unresolved.
