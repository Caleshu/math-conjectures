# Math Conjectures

Conjectures I'm working on, each with an informal write-up and a formal statement in
[Lean 4](https://lean-lang.org) using [Mathlib](https://github.com/leanprover-community/mathlib4).

See [Research notes](ResearchNotes/) for scoped proofs, counterexamples, and reproducible checks.

**[Allagan–Gao–Testart Problem 7.3: higher Lehmer stabilization](ResearchNotes/LehmerHigherStabilization.md).** A unique local coloring characterizes stabilization by each k in both domains (indeed for any integer word).

**[Adamczewski–Klostermeyer’s smaller Gamma–Theta example question](ResearchNotes/GammaThetaSmallerExample.md).** A 45-vertex example has domination and eternal domination numbers 3 and clique-cover number 5; the earlier refutation is credited.

**[Beck–Farahmand antimagic quasiperiods](ResearchNotes/AntimagicQuasiperiods.md).** The period-at-most-two and bipartite polynomial claims are false. The once-subdivided star family has least quasiperiod lcm(1,…,r−1) for weak counts and lcm(1,…,r) for injective positive counts.

**[Jones–Kinnersley Question 6.3, scoped](ResearchNotes/DirectionalLocalizationCubic.md).** Three probes suffice for every connected subcubic graph, for quartic graphs with each edge in a triangle, and for line graphs of subcubic graphs. The unrestricted maximum-degree question remains open.

**[Erdős #614, k=3](ResearchNotes/Erdos614/).** Ten exact values at orders 104–113; independently audited range 5818 ≤ f(114,3) ≤ 5820. The general problem remains open.

**[Jones–Kinnersley Question 6.1](ResearchNotes/DirectionalLocalizationProducts.md).** Exact partial-feedback number n for Qₙ, and 1 + Σ(qᵢ−1) − min(qᵢ−1) for products of complete graphs.

**[Jones–Kinnersley Question 6.4](ResearchNotes/DirectionalLocalizationFullFeedback.md).** Affirmative and unbounded: diameter-two examples have exact full-feedback number k+1 for every k≥1.

**[Erdős #934, maximum degree four](ResearchNotes/Erdos934/).** The first missing positive exact edge count is 51: every size 1–50 occurs, and a computer-assisted census gives 122 isomorphism classes at 50. Sizes 52–70 occur exactly at 52, 53, 54, 56, 60 and 70. The at-least threshold 71 was already known; the general problem remains open.

**[Two-digit digital anomalies](ResearchNotes/DigitalAnomalyPellFamily.md).** Shorter proof of the existing all-nonsquare-fractions theorem; Patel's earlier one-half case credited. Not a newly counted result.

**[Upper total versus Z-Grundy equality](ResearchNotes/UpperTotalZGrundyEquality.md).** The eight proposed necessary conditions are insufficient, with a smallest eight-vertex counterexample and a corrected all-order characterization.

**[Closed and L-Grundy extremal graphs](ResearchNotes/ClosedLGrundyEquality.md).** Complete answer to the remaining two variants in Dravec’s CALDAM 2024 Problem 3, with polynomial-time recognition.

**[Radić’s k-limited domination equality question](ResearchNotes/RadicLimitedDominationEquality.md).** Complete structural test in the intermediate degree range and a fixed-k polynomial algorithm; uniform recognition is coNP-complete.

**[Exactly two extremal 4-regular graphs for Grundy total domination](ResearchNotes/FourRegularGrundyTotalDomination.md).** Independent full classification of Problem 4 (2016), with the bipartite announcement credited.

**[Exactly three extremal cubic graphs for Grundy total domination](ResearchNotes/CubicGrundyTotalDomination.md).** A full answer to Brešar–Henning–Rall (2016), Problem 3: only orders 4, 8 and 12 can attain their lower bound (except excluded K3,3).

**[Grundy total domination: the extremal graphs](ResearchNotes/GrundyTotalDominationEquality.md).** A complete characterization of Problem 1 from Brešar–Henning–Rall (2016), with a polynomial-time equality test.

**[An affirmative answer to Elizalde–Quail–Rombach’s cycle-Wilf question](ResearchNotes/CycleWilfNontrivial.md).** Two six-label patterns have the same avoidance counts at every size, despite not being related by the usual symmetries.

**[Mira-Albanés’s real-rooted matching-determinant conjecture](ResearchNotes/AverageMatchingRealRooted.md) is proved for every graph.** In fact the multivariate average is real stable; a block-matrix derivative turns independent random labels into an exact stable polynomial.

**[Dugan–Park–Selover’s rational Rajchgot generating-function conjecture](ResearchNotes/RajchgotDenominator.md) is proved for every pair of nonnegative deficits.** The insertion-history cutoff and compression give the exact conjectured denominator bound.

**[Both parts of Slimani’s edge-distinguishing circulant question](ResearchNotes/CirculantEdgeDistinguishingCounts.md) are answered.** Exact thresholds and counting formulas for all connected two-generator circulants and their source-defined subdivisions, including explicit polynomials for five exceptional graphs.

**[Gionfriddo’s 2002 chromatic-number equality conjecture](ResearchNotes/VoloshinDoublingCounterexamples.md) is false.** A counterexample exists at every order 2^h−1 for h≥11, with smallest counterexample order 2047 (exact exclusion of order 1023); the chromatic-number difference is unbounded within recursively doubled systems.

**[Exact five-vertex degree-monotone path saturation](ResearchNotes/DegreeMonotoneP5Saturation.md) is settled at every order.** Four remaining residue classes determined, with the unique exception at nine vertices.

**[Lv–Zhou’s exact eigenvalue transition (Problem 7.2)](ResearchNotes/LvZhouAldousTransition.md) is settled.** A fast explicit recurrence finds the adjacent transition words and proves no equality can occur for sufficiently large n.

**[Gałązka–Wdowicka’s one-leaf counting question](ResearchNotes/OneLeafCertifiedDominationCounting.md) is settled.** Counting minimum certified dominating sets is #P-complete even on connected bipartite bases of degrees two and three.

**[Litt’s game: independent reversal proofs and arbitrary delay](ResearchNotes/LittGameReversals/).** Laschos’s [earlier v2 (December 18, 2026), §14](https://arxiv.org/html/2612.29309v2#S14) already establishes multiple reversals and an explicit uniform bound. This note gives independent proofs and examples, including an arbitrarily late second or later reversal.

**[Completely mobile convex segment disjointness graphs](ResearchNotes/CompletelyMobileConvexSegments/).** Exact number for every convex polygon: five holes suffice from 17 vertices, whereas six are necessary and sufficient for 12–16. [Five holes also suffice for arbitrary point sets with at least 17 full-hull vertices](ResearchNotes/CompletelyMobileConvexSegments/full-hull-threshold.md), exactly with up to three interior points. [The exact completely mobile number is now determined for every double chain (N−5 from order 14)](ResearchNotes/CompletelyMobileConvexSegments/double-chains.md). [For ordinary mobility, nine convex points suffice for N−9 and eleven suffice for the sharp uniform N−6 bound](ResearchNotes/CompletelyMobileConvexSegments/ordinary-nonagon.md), scoped improvements to Question 7.7. [Universal bound N−9 now holds from 33 points, N−7 from 124, and sharp worst-case N−5 from 965](ResearchNotes/CompletelyMobileConvexSegments/ordinary-separated-blocks.md). [Nine holes suffice for every set with at least eight full-hull vertices](ResearchNotes/CompletelyMobileConvexSegments/ordinary-octagon.md).

**[Two crossings for connected zero forcing on trees](ResearchNotes/TreeConnectedZeroForcingSingleCrossing.md).** Neither ordering works at any order eight and up; True Turing’s earlier refutation of the literal ordered claim is credited.

**[Mukherjee–Ray’s greatest-tree threshold](ResearchNotes/MukherjeeRayGreatestTreeThreshold.md).** Proves Conjecture 6.2: the exact threshold is p + 3 + floor(p/3) for every leaf count p ≥ 6.

**[Mukherjee–Ray’s no-gaps conjecture](ResearchNotes/MukherjeeRayGreatestTreeThreshold.md#no-gaps-below-the-cutoff-conjecture-61).** A greatest tree exists at every feasible order before the cutoff.

**[Mukherjee–Ray maximal-tree frontiers](ResearchNotes/MukherjeeRayMaximalFrontier.md).** Complete all-order lists and periodic counts for six, seven, and eight leaves.

**[Unicyclic connected zero forcing: one attachment](ResearchNotes/UnicyclicConnectedZeroForcingSingleAttachment.md).** Unimodality holds for every single attachment, the one-leaf maximal polynomials are classified, and the smallest unicyclic failure of log-concavity has seven vertices.

**[Unicyclic unimodality](ResearchNotes/UnicyclicConnectedZeroForcingUnimodality.md).** Proved for equal pendant paths and arbitrary bundles of at least two leaves, and certified for all graphs through order eighteen. The general question remains open.

**[Unicyclic connected zero forcing extrema](ResearchNotes/UnicyclicConnectedZeroForcingExtrema.md).** Complete fixed-order, fixed-leaf-count classification: with at least two leaves, no graph minimizes or maximizes every coefficient. Credits the prior five-vertex case.

**[Li–Yang–Xu–Jin’s dissociation equality question](ResearchNotes/LiYangXuJinMinimumOrderDissociationEquality.md) is settled.** Every equality graph has minimum order; on each pentagon its exposed dissociation vertex pairs by a bridge with the exposed vertex of another pentagon.

**[Mansour’s exactly-once extension](ResearchNotes/MansourExactlyOnceCompositionsMultisets.md).** All 541 length-five order patterns fall into 273 exactly-once classes both on fixed multisets and on compositions of fixed total.

**[Bergeron–Ceballos–Küstner’s rational q-FiboCatalan positivity](ResearchNotes/RationalQFiboCatalanPositivity.md) is proved.** The coefficients are dimensions of the graded pieces of a finite complete intersection.

**[Musin’s nine-face Sperner conjecture (6.4)](ResearchNotes/MusinSpernerNineFaceSharpness.md) is false.** In the two-dimensional-fiber case, [at least sixteen fully labeled faces are necessary](ResearchNotes/MusinSpernerSixteen.md), including for geometric convex polytopes. The smooth four-sphere case needs [at least eighteen](ResearchNotes/MusinFourSphereEighteen.md).


**[McNew–Setty’s covering-function conjecture](ResearchNotes/McNewSettyCoveringSubmultiplicativity.md) is proved.** The bound holds for all coprime integers, with strict inequality when both are greater than one.

**[Ulfarsson’s reverse-reply conjecture](ResearchNotes/PermutationAvoidanceReverseStrategy.md) is proved in full.** The strategy wins for all sufficiently long permutations, with an explicit bound and no computer search needed for the proof.

**[Chapoton’s Hochschild facet conjecture (9.2)](ResearchNotes/ChapotonHochschildFourFacets.md) is proved.** The predicted face-counting identity holds in every dimension, and exactly four facets realize it in each dimension three and up. The [separate proposed core-label-order partnership](ResearchNotes/ChapotonCorollaShuffleNotTransmuted.md) fails in every dimension three and up.

**[Independent verification of Chapoton’s four corolla generating-series identities](ResearchNotes/ChapotonCorollaGeneratingSeries.md).** The Ehrhart, zeta, M-triangle, and Laplace formulas were previously proved by [Liu and Tang](https://arxiv.org/abs/2605.08968).

**[Independent verification of a 13-gon Ehrhart counterexample](ResearchNotes/PolygonOrderPolytopeEhrhartCounterexample.md).** [True Turing previously certified the same negative coefficient](https://the-omega-institute.github.io/trureturing-mdbook/Problems/crown-order-polytope-ehrhart-nonnegativity.html). The linked checker also confirms all smaller polygons have positive coefficients.

**[Graffiti.pc Conjecture 138: smaller counterexample and unbounded-gap family](ResearchNotes/Graffiti138SquaredDegreeDistanceCounterexample.md).** An earlier refutation is recorded by the catalogue; this construction improves the reported order. An 11-vertex tree has largest induced path of order 9 against the proposed lower bound of 12. The construction gives an unbounded gap even among trees.

**[Graffiti.pc Conjecture 217: an alternate proof](ResearchNotes/Graffiti217StructuralProof.md).** A structural argument replaces the classification of 39 degree sequences. Kenta Kitamura’s earlier Lean proof settled the conjecture; this is not a new solve.

**[Graffiti.pc Conjecture 208](ResearchNotes/Graffiti208HamiltonianPath.md) is proved.** A connected graph has a Hamiltonian path if its matching number is at least one-half plus one-third of its missing-edge count. The independent closure proof checks the remaining small cases by hand; the note credits Ehud Tamir’s earlier Lean proof.

**[Graffiti.pc Conjecture 76](ResearchNotes/Graffiti76TriangleTreeCounterexample.md) is false.** Agarwal gave an earlier disproof. The independent 18-vertex tree of triangles here has no induced tree on nine vertices, and the note gives a 3-connected cubic counterexample family.

**[Graffiti.pc Conjecture 354](ResearchNotes/Graffiti354OpenNeighborhoodCounterexample.md) is false.** A 36-vertex tree gives 14 against the proposed lower bound of 15. The sharp asymptotic replacement coefficient for two-center trees is 4/5.

**[Graffiti.pc Conjecture 242](ResearchNotes/Graffiti242TreeDiameter.md) is true.** A diameter-path argument gives a sharp strengthening of the mean-eccentricity bound.

**[Graffiti.pc Conjecture 398](ResearchNotes/Graffiti398TwoDominationCounterexample.md) is false.** A five-vertex counterexample has 2-domination number 3 against a bound of 1; the gap is unbounded.

**[Graffiti.pc Conjecture 435](ResearchNotes/Graffiti435PathCounterexample.md) is false.** The four-vertex path has 2-independence number 3, against the literal bound of 2. The note credits the earlier erratum.

**[Graffiti.pc Conjecture 416](ResearchNotes/Graffiti416CriticalIndependentSets.md) is true.** The subtraction of two is unnecessary, and stars attain the stronger bound.

**[Graffiti.pc Conjecture 343](ResearchNotes/Graffiti343TreeAnnihilation.md) is true.** A two-color construction proves the tree inequality, with equality for an infinite family.

**[Graffiti.pc Conjecture 232](ResearchNotes/Graffiti232RadiusPeriphery.md) is true.** A three-vertex tree lemma bounds the radius plus distance from the periphery by twice the total domination number.

**[Graffiti.pc Conjecture 302](ResearchNotes/Graffiti302EvenDistanceCounterexample.md) is false.** A 22-vertex graph gives total domination 8 against a bound of 7, and the gap is unbounded.

**[Graffiti.pc Conjecture 247 fails in degree seven](ResearchNotes/Graffiti247RegularPathCover.md).** The construction works in every regular degree at least seven, improving the prior degree-eight construction.

**[Graffiti.pc Conjecture 287](ResearchNotes/Graffiti287HavelHakimiCounterexample.md) is false.** An independent 27-vertex tree gives 18 > 4 + 13, and the gap is unbounded even among trees; an earlier disproof is credited.

**[Graffiti.pc Conjecture 267: the sharp distance factor is 2](ResearchNotes/Graffiti267SharpDistanceFactor.md).** The ratio approaches two even for bipartite graphs of arbitrarily large prescribed girth.

**[Graffiti.pc Conjecture 281](ResearchNotes/Graffiti281TotalDominationCounterexample.md) is false.** A 15-vertex graph gives 9 > 7 + 1, and an infinite family makes the gap arbitrarily large.

**[Graffiti.pc Conjecture 325](ResearchNotes/Graffiti325DoubleUniversal.md) is true.** On five or more vertices its condition forces two nonadjacent vertices that are each adjacent to every other vertex, plus a degree-two common neighbor.

**[Graffiti.pc Conjectures 317, 318 and 320](ResearchNotes/Graffiti317-318-320-WellTotalDomination.md) are true.** Under each of the three hypotheses, every minimal total dominating set has exactly two vertices.

**[Graffiti.pc Conjecture 348: a sharp tree bound](ResearchNotes/Graffiti348TotalDominationTrees.md).** The sharp total-domination bound ⌈(3|B|+2−2ρ)/4⌉ holds for connected graphs, with equality families for every cycle rank ρ.

For [Graffiti.pc Conjecture 157](ResearchNotes/Graffiti157RadialCircleLeaves.md), a direct breadth-first proof gives the exact sharp bound in terms of pendant vertices and radial-circle edges. The note credits a prior proof of the original conjecture.

For Erdős #668, the exact numbers of unit-distance maximizers up to congruence are **[14 at 17 points](ResearchNotes/Erdos668SeventeenPointCongruence.md), [35 at 18 points](ResearchNotes/Erdos668EighteenPointCongruence.md), and [6 at 19 points](ResearchNotes/Erdos668NineteenPointCongruence.md)**. A [short independent proof of the previously known 16-point uniqueness](ResearchNotes/Erdos668SixteenPointCongruence.md) uses the exact product-grid structure. These finite values do not settle the asymptotic question.

A [sharp common-neighbor closure rule](ResearchNotes/DunklMatchingCodegreeClosure.md) proves Dunkl matching ultra-log-concavity for every complete multipartite graph. For balanced complete bipartite graphs with a matching removed, including crown graphs, there is also an [exact Hilbert series and proof of ultra-log-concavity](ResearchNotes/DunklBipartiteDeletedMatchings.md). The unrestricted conjecture remains open.

**Bressoud–Goulden, one-singleton case:** [unimodality holds for every tournament when one letter occurs once and all other letters occur twice](ResearchNotes/BressoudGoulden/arbitrary-core-one-singleton/). The proof combines two exact certificates with the analytic large-order bound. The major-index conjecture for unrestricted multiplicities remains open.

For Bressoud–Goulden, [the tournamented major-index coefficients are eventually unimodal near the peak](ResearchNotes/BressoudGoulden/CentralUnimodality.md) for arbitrary tournaments and multiplicities. [Full-support unimodality holds in several growing-alphabet regimes](ResearchNotes/BressoudGoulden/GrowingAlphabetUnimodality.md). There is also a [far-tail monotonicity bound](ResearchNotes/BressoudGoulden/TailMonotonicity.md) for every singleton tournament. [Three and four copies of every letter](ResearchNotes/BressoudGoulden/EqualMultiplicityThreeFour.md) give unimodal polynomials for every tournament. [The five-copy case](ResearchNotes/BressoudGoulden/EqualMultiplicityFive.md) also holds for every tournament. [Together with the published two-copy and at-least-ten-copy cases, every common multiplicity of at least two is covered](ResearchNotes/BressoudGoulden/EqualMultiplicity.md). The unrestricted conjecture remains open.

Three OEIS-linked cycle conjectures are proved: [nested cycle partitions have mean component count asymptotic to e^(−γ/2) √n](ResearchNotes/NestedCyclePartitionMean.md), while [distinct and total cycle counts both average asymptotically √(2n) when all cycle sizes up to the largest are required](ResearchNotes/InitialCycleSizeMeans.md).

For hypercube chip-firing, [a written proof using Huang’s signed matrix](Conjectures/GonalityQ6/SIGNED_CUBE_PROOF.md) shows **gon(Q₆) = 32** without exhaustive searches. The method also yields [**56 ≤ gon(Q₇) ≤ 64**](ResearchNotes/HypercubeGonalityQ7LowerBound56.md) (computer-assisted lower bound); the exact Q₇ value is not resolved here.

For Lionel Levine’s 2024 MIT conference problem, see the [nonfreezing theorem for random maximal matchings](ResearchNotes/ProppAztecRandomMaximalMatching.md). An [exact certificate proves the limiting matched fraction exceeds 90%](ResearchNotes/ProppAztecCoverageAboveNinety.md); the exact density remains open. After completing to a perfect matching, [one path-selection rule freezes](ResearchNotes/ProppAztecFrozenCompletion.md) and [another does not](ResearchNotes/ProppAztecUnfrozenCompletion.md). Outcome counts can [depend on how shortest paths are chosen](ResearchNotes/ProppAztecLengthThreeTies.md), and with uniform tie-breaking, the bulk stays mixed [until all but a vanishing fraction of cells are covered](ResearchNotes/ProppAztecUniformShortestPhases.md). Even from that nearly full state, [every perfect completion must replace at least an asymptotic third of its dominoes](ResearchNotes/ProppAztecCompletionOneThird.md). Whether the final perfect tiling freezes remains open for globally shortest-path completion.

For the ordinary queens questions, see the [exact affine classification](ResearchNotes/OrdinaryAffineQueens.md). The unrestricted questions remain open.
See also the [complete classification of two-digit anomaly fractions](ResearchNotes/DigitalAnomalyFractions.md).

Plouffe’s numerically fitted polynomial for the theta ratio at 289i is [proved exact and minimal, of degree 136](ResearchNotes/PlouffeTheta289MinimalPolynomial.md). This is separate from the classical A000122 evaluation. A [square-lattice symmetry](ResearchNotes/PlouffeOddThetaFactorization.md) explains the square factors at every odd index and certifies the other five odd-index examples. The [completed appendix audit](ResearchNotes/PlouffeTheta36And100MinimalPolynomials.md) certifies all ten printed minimal polynomials. The [power-of-two degree theorem](ResearchNotes/PlouffeDyadicThetaDegrees.md) gives the exact degree at every level.

<!-- problems:begin (generated from problems.toml and MathResearchLab; edit problems.toml, not this block) -->

## Status at a glance

| ✅ Proved (true) | ❌ Disproved (false) | ⏳ Open |
|:-:|:-:|:-:|
| **75** | **33** | **29** |

*Verification* says how a result is known. **Lean-verified**: checked by the Lean kernel. **Computer-assisted / computer-checked**: an exact computation, reproducible from the folder. **AI research**: produced by MathResearchLab's AI agents and not yet checked by a human. Treat it as a lead, not a theorem. Problems marked 🤖 were found and researched by MathResearchLab (`platform/`). New folders are picked up automatically. To change a problem's category or summary, edit `problems.toml`.

## ✅ Proved — true

| Problem | Result | Verification |
|---|---|---|
| [Allagan–Gao–Testart Problem 7.3: higher Lehmer stabilization](Conjectures/LehmerHigherStabilization/) | A unique local coloring characterizes stabilization by each k in both domains (indeed for any integer word). | AI-assisted written proof; archived Lean 4.19.0 check; independently audited proof |
| [Adamczewski–Klostermeyer’s smaller Gamma–Theta example question](Conjectures/GammaThetaSmallerExample/) | A 45-vertex example has domination and eternal domination numbers 3 and clique-cover number 5; the earlier refutation is credited. | AI-assisted mathematical proof and exact attack checks |
| [Jones–Kinnersley Question 6.1: directional localization on hypercubes](Conjectures/DirectionalLocalizationProducts/) | Exact partial-feedback number n for Qₙ, and 1 + Σ(qᵢ−1) − min(qᵢ−1) for products of complete graphs. | AI-assisted written proof; independently checked mathematically; not Lean-verified or refereed |
| [Jones–Kinnersley Question 6.4: full-feedback directional localization](Conjectures/DirectionalLocalizationFullFeedback/) | Affirmative and unbounded: diameter-two examples have exact full-feedback number k+1 for every k≥1. | AI-assisted written proof; independently checked mathematically; not Lean-verified or refereed |
| [Brešar–Cornet–Dravec–Henning Problem 3: upper total versus Z-Grundy equality](Conjectures/UpperTotalZGrundyEquality/) | Eight necessary conditions fail at order 8 (smallest possible); exact incidence-transversal characterization and corrected join formula. | Written proof; independently checked 28,263 graphs and 64 join cases; not Lean-verified |
| [Dravec Problem 3: extremal closed and L-Grundy domination](Conjectures/ClosedLGrundyEquality/) | Complete obstruction characterizations of closed and L-Grundy upper equality; polynomial-time recognition and a unique path-family description for closed equality. | Written proof; independently checked 33,867 closed and 28,263 L cases; not Lean-verified |
| [Radić Open Problem 2: intermediate-degree k-limited domination equality](Conjectures/RadicLimitedDominationEquality/) | Complete recursive structural characterization of γₖᴸ=n−k when δ≤k<Δ; strict bound without isolates or universal vertices; fixed-k polynomial recognition and coNP-completeness when k is input. | Written constructive proof; independently checked 77,432 graph–parameter pairs; not Lean-verified |
| [Brešar–Henning–Rall Problem 4: 4-regular Grundy total domination equality](Conjectures/FourRegularGrundyTotalDomination/) | Exactly two connected 4-regular equality graphs for γᵗ_gr(G)=n/3: K₂,₂,₂ and the independent-pair blow-up of C₆. Earlier bipartite classification announcement credited. | Written structural proof; independent exact checks of 1,561 connected graphs; not Lean-verified |
| [Brešar–Henning–Rall Problem 3: cubic Grundy total domination equality](Conjectures/CubicGrundyTotalDomination/) | Exactly three connected cubic equality graphs for γᵗ_gr(G)=n/2: K4, the cube Q3, and a 12-vertex edge-switched pair of K3,3 graphs. | Written structural proof; independent exact checks of all 621 connected cubic graphs through order 14; not Lean-verified |
| [Brešar–Henning–Rall Problem 1: extremal Grundy total domination](Conjectures/GrundyTotalDominationEquality/) | Complete structural characterization of equality γᵗ_gr(G)=n−δ+1 via uniquely matchable residual bipartite graphs, with polynomial-time recognition. | Written proof; independent exhaustive checks on 28,263 graphs; not Lean-verified |
| [Elizalde–Quail–Rombach, Question 7.1: nontrivial cycle-Wilf equivalence](Conjectures/CycleWilfNontrivial/) | Two six-label patterns have the same cycle-avoidance counts for every size, but are not related by the trivial symmetries. | Written all-order bijection; independently checked through size eight; not Lean-verified |
| [Mira-Albanés Conjecture 6.6: averaged acyclic-orientation matching determinants](Conjectures/AverageMatchingRealRooted/) | Real-rooted for every finite graph; multivariate determinant average is real stable. Supported weighted matching representation (zeros allowed). | Written proof via block derivatives and discrete-label limit; exact 150 checks; not Lean-verified. |
| [A common right descent decreases the length-thirteen Kazhdan–Lusztig coefficient by at most four](Conjectures/CommonRightDescentDecreases/) 🤖 | **Proved, sharp**: the maximum coefficient drop is four (PatternMiner B.4.7). | Computer-assisted proof; two exact replays |
| [A000032: Forberg’s and Purath’s Lucas divisibility observations](Conjectures/A000032LucasNumbersBeginning/) | All four normalized clauses hold. Purath’s second observation is a forward implication; its converse fails at p=401. | Lengyel and Vinson; finite-field proof of the forward implication |
| [A000122: Plouffe’s Jacobi theta special value](Conjectures/A000122ExpansionJacobiTheta/) | The exact sum equals π^(1/4)/Γ(3/4), a classical theta value cited in Romik’s paper. | Classical evaluation (Romik, equations (1) and (3)); Euler reflection |
| [A000188: Yanev’s square-multiple identity](Conjectures/A0001881NumberSolutions/) | For every positive n, the number of roots of x² ≡ 0 mod n equals the number of squares among n, 2n, …, n². | Published proof (Fried, Theorem 1) |
| [A000254: Detlefs’s four Stirling-number congruences](Conjectures/A000254UnsignedStirlingNumbers/) | Sela Fried proves all four congruences, with n=4 excluded from the first. | Published proof (Fried, Theorem 1) |
| [A392215: Riedel’s total cycle-count mean](Conjectures/A392215InitialCycleCount/) | Mean total cycle count is asymptotic to √(2n) under the initial-interval condition. | Written asymptotic proof; exact recurrence spot checks |
| [A392471: Riedel’s nested cycle partition mean](Conjectures/A392471NestedCyclePartitionMean/) | Mean component count is asymptotic to e^(−γ/2) √n. | Written asymptotic proof; exact recurrence spot checks |
| [A393036: Riedel’s distinct cycle-size mean](Conjectures/A393036DistinctInitialCycleSizes/) | Mean number of distinct cycle sizes is asymptotic to √(2n) under the initial-interval condition. | Written asymptotic proof; exact recurrence spot checks |
| [Blum’s right-triangle matching divisibility (Propp Problem 30)](Conjectures/ProppRightTriangleProblem30/) | Matching count divisible by 3; exact 2-adic exponent n/4 at n ≡ 0 (mod 4), and 0 at n ≡ 3 (mod 4). | Binary adjacency proof for the remaining case; other cases by Dunkelberg |
| [Calkin–Wilf CW7: digit sets below 4b](Conjectures/CalkinWilfSmallDigitMonotonicity/) | Exact monotonicity criterion for nontrivial digit sets containing zero and with all digits below 4b in base b. Arbitrary sets are not classified. | Mathematical proof |
| [Chapoton’s Hochschild facet conjecture (9.2)](Conjectures/ChapotonHochschildFacets/) | Exactly four facets realize the required face-counting identity in each dimension at least three; all facets work in dimensions one and two. | Written proof; independent finite checks through dimension eight |
| [Dorward’s Conjecture 4.1: unimodality for exactly one 112 pattern](Conjectures/Dorward112Unimodality/) | The coefficient sequence is unimodal at every length, proving Conjecture 4.1 as stated. The stronger Sperner claim is separate. | Mathematical proof via the isotropic Grassmannian and hard Lefschetz |
| [Dorward’s Question 5.2: all-multiplicity Wilf equivalence](Conjectures/DorwardAllKWilf/) | Yes: the distinct patterns 1121 and 1211 have matching occurrence-count distributions at every length. More generally, reversing the two positive runs of 1 around a singleton 2 preserves all multiplicities. | Combinatorial proof by a length-preserving involution |
| [Equi-independence number α₌(Qₙ) of the hypercube (Sagols–Morales-Luna)](Conjectures/EquiIndependenceNumberHypercube/) | Ben Barber’s Theorem 1 gives the exact maximum in every positive dimension. In particular Q₆ = 20 and Q₇ = 44. | Published proof (Barber, Theorem 1) |
| [Exactly sixteen positive fourth powers: eventual threshold](Conjectures/FourthPowersExactSixteen/) | Every sufficiently large integer is a sum of exactly 16 positive fourth powers, but not every sufficiently large integer is a sum of 15. Complete small-exception lists are not claimed. | Corollary of Wang–Zhao; exact bounded checks |
| [Gonality of Q_6](Conjectures/GonalityQ6/) | **gon(Q_6) = 32** (written proof using Huang’s signed matrix) | Written proof; original computational proof retained |
| [Gałązka–Wdowicka’s one-leaf certified-domination counting question](Conjectures/OneLeafCertifiedDominationCounting/) | Exact counting is #P-complete even on connected bipartite bases of degrees two and three; the reduction from #BIS preserves the count. | Written proof; independent AI proof audit; not Lean-verified |
| [Graffiti.pc Conjecture 157](Conjectures/Graffiti157/) | Radial-circle edges and pendant vertices give a sharp spanning-tree leaf bound. | Earlier proof credited; independent proof and sharpness |
| [Graffiti.pc Conjecture 208](Conjectures/Graffiti208/) | A matching-number bound in terms of the missing edges forces a Hamiltonian path. | Earlier Lean proof credited; independent written proof |
| [Graffiti.pc Conjecture 232](Conjectures/Graffiti232/) | A radius–periphery bound follows from total domination. | Written proof; independent mathematical check |
| [Graffiti.pc Conjecture 242](Conjectures/Graffiti242/) | A diameter-path argument gives a sharp stronger tree bound. | Written proof; independent mathematical check |
| [Graffiti.pc Conjecture 317](Conjectures/Graffiti317/) | Under the conjecture’s hypothesis, every minimal total dominating set has size two. | Earlier proof submission credited; independent proof |
| [Graffiti.pc Conjecture 318](Conjectures/Graffiti318/) | The conjecture’s hypothesis forces every minimal total dominating set to have size two. | Earlier published proof credited; independent proof |
| [Graffiti.pc Conjecture 320](Conjectures/Graffiti320/) | Under this separate hypothesis, every minimal total dominating set has size two. | Earlier proof submission credited; independent proof |
| [Graffiti.pc Conjecture 325](Conjectures/Graffiti325/) | The hypothesis forces every minimal total dominating set to have size two. | Earlier positive report credited; independent proof |
| [Graffiti.pc Conjecture 343](Conjectures/Graffiti343/) | The tree inequality follows by constructing two total dominating sets; equality occurs infinitely often. | Written proof; independent mathematical check |
| [Graffiti.pc Conjecture 348](Conjectures/Graffiti348/) | A stronger total-domination bound holds with sharp equality families. | Earlier proof credited; independent proof and sharpness |
| [Graffiti.pc Conjecture 393a](Conjectures/Graffiti393a/) | A maximum matching gives the stated pendant-neighborhood bound for 2-domination. | Written proof; not Lean-verified |
| [Graffiti.pc Conjecture 393b](Conjectures/Graffiti393b/) | The edge count among leaf neighbors gives the stated 2-domination bound. | Written proof; not Lean-verified |
| [Graffiti.pc Conjecture 393c](Conjectures/Graffiti393c/) | The closed-neighborhood count around the leaves gives the stated 2-domination bound. | Written proof; not Lean-verified |
| [Graffiti.pc Conjecture 412a](Conjectures/Graffiti412a/) | The bipartite strengthening follows by adding private leaves to an independent set outside the support neighborhood. | Written proof; not Lean-verified |
| [Graffiti.pc Conjecture 412b](Conjectures/Graffiti412b/) | Swapping leaves for degree-two support vertices proves the bipartite strengthening. | Written proof; not Lean-verified |
| [Graffiti.pc Conjecture 412e](Conjectures/Graffiti412e/) | A leaf swap in a maximum independent set proves the support-neighborhood degree bound. | Written proof; not Lean-verified |
| [Graffiti.pc Conjecture 416](Conjectures/Graffiti416/) | A sharp stronger inequality removes the subtraction of two. | Written proof; independent mathematical check |
| [Kuca's conjecture, V(2,5)](Conjectures/KucaV25/) | **Proved** for n = 5: even terms are 2, 10, 52 (period 694 from 2131) | Computer-assisted; Lean formalization in progress |
| [Local Irregularity Conjecture, subcubic](Conjectures/LocalIrregularity/) | **Proved, sharp**: every decomposable subcubic graph has a locally irregular edge-coloring with at most three colors. | Independent proof audit; Lean-checked local certificates |
| [Lv–Zhou Problem 7.2: exact Aldous eigenvalue transition](Conjectures/LvZhouAldousTransition/) | Explicit O(n^(2/3))-step integer recurrence locates the lexicographic transition; equality is impossible for sufficiently large n in the exceptional regime. | Written proof; exact arithmetic replays; independent AI audit; not Lean-verified |
| [Mandal's modified totient: at most four distinct primes](Conjectures/MandalPhiPlusFourPrimeRange/) | 4 is the only composite solution within this prime-factor range. General existence remains open. | Proof and exhaustive exact finite reduction |
| [Li–Yang–Xu–Jin’s dissociation equality question](Conjectures/LiYangXuJinDissociationEquality/) | Every equality graph has minimum order; on each pentagon its exposed dissociation vertex pairs by a bridge with the exposed vertex of another pentagon. | Written structural proof and independent review; not Lean-verified |
| [Bergeron–Ceballos–Küstner’s rational q-FiboCatalan positivity](Conjectures/RationalQFiboCatalanPositivity/) | For gcd(m,n) equal to 1 or 2, the rational q-FiboCatalan polynomial has nonnegative integer coefficients. | Written graded complete-intersection proof; independently reviewed, not Lean-verified |
| [Mansour’s corrected length-five exactly-once classification](Conjectures/MansourLengthFiveComplete/) | All 52 patterns are classified: five nonsingleton 1-Wilf classes and 41 singleton classes. This is the corrected classification, not the original four-class claim. | All-length equivalences and exact distinguishing counts |
| [Mansour’s length-four exactly-once classification (Research Direction 6.6)](Conjectures/MansourLengthFourExactlyOnce/) | Exactly two nontrivial 1-Wilf classes: {1121, 1211} and {1223, 1234}. The full length-four claim is proved; lengths five and higher are separate. | All-length proofs for the equivalent pairs and exact distinguishing counts for all other pairs |
| [McNew–Setty’s covering-function conjecture (4.4)](Conjectures/McNewSettyCoveringSubmultiplicativity/) | The covering function c is submultiplicative on all coprime positive integers, strictly when both factors exceed one. | Written Chinese remainder theorem and Euler-product proof; not Lean-verified |
| [Mukherjee–Ray’s exact greatest-tree cutoff (6.2)](Conjectures/MukherjeeRayGreatestTreeThreshold/) | The exact cutoff is p + 3 + floor(p/3) for every leaf count p ≥ 6. | Written proof with exact small cases; not Lean-verified |
| [Mukherjee–Ray’s no-gaps conjecture (6.1)](Conjectures/MukherjeeRayGreatestTreeNoGaps/) | A greatest tree exists at every feasible order before the cutoff, and never at or above it. | Written proof using the cutoff exchanges; not Lean-verified |
| [Modular queens: exact common line sums](Conjectures/ModularQueensLineSums/) | Classifies all common queen-line sums; constructs optimal uniform partitions. | Mathematical proof |
| [Modular queens: exact packings on small sides](Conjectures/ModularQueensExactPackings/) | Exact packing and coloring for sides 4 and 6 in every dimension d ≥ 2, and for side 5 in even dimensions; exactly seven queens fit in the side-5 cube. | Proof and exhaustive check for the side-5 cube |
| [Propp’s 2-adic continuity question for triangular matchings (A071093)](Conjectures/ProppTriangularMatchingContinuity/) | **Proved** for every index and every modulus 2^a; the least periods are determined. | Independently audited analytic proof; exact checks for least periods |
| [Propp’s Aztec-diamond parity observations (four square-containing palettes)](Conjectures/ProppAztecSquareContainingParity/) | The tiling count is 1 at order 1 and even at every higher order for all four patterns listed in §5. | Combinatorial proof; exact cross-checks |
| [Propp’s Aztec-diamond parity observations (square-free palettes)](Conjectures/ProppAztecSquareFreeParity/) | All 21 listed square-free parity patterns hold at every order; in fact every square-free palette closed under diagonal reflection has an even count. | Combinatorial proof by fixed-point-free diagonal reflection |
| [Propp’s Conjecture 3: exact 2-adic valuation of Aztec-diamond tilings (A356513)](Conjectures/ProppAztecConjecture3/) | With square and horizontal skew tetrominoes, the exact exponent of 2 is n−1 for even n and (n−1)/2 for odd n, at every positive order. | Signed planar matching determinant and exact Gram matrix congruences |
| [Propp’s Conjecture 4: periodicity of normalized Aztec-diamond tiling counts](Conjectures/ProppAztecConjecture4/) | Both normalized sequences have exact period 2^k modulo 2^k for k ≥ 2, from the first board. | Mathematical proof with exact finite base checks |
| [Propp’s exact 2-adic valuation of triangular matchings (A071093)](Conjectures/ProppTriangularMatchingValuation/) | For every admissible triangular side length n, the matching count has exact exponent ⌊(n+1)/4⌋ of 2. Odd-part periodicity is separate. | Planar Pfaffian and nonsingular binary form; exact cross-checks |
| [Propp’s horizontal-tetromino parity conjecture (A356523)](Conjectures/ProppAztecHorizontalTetrominoParity/) | At every positive order n, the parity is Fibonacci F_(n−1) modulo 2, so the count is even exactly when n is 1 modulo 3. | Combinatorial proof by quadrant reduction and a forced staircase |
| [Propp’s three-tetromino divisibility conjecture (A356514)](Conjectures/ProppAztecThreeTetrominoDivisibility/) | For every order n, the count with square, horizontal straight, and horizontal skew tetrominoes is divisible by 2^⌊n/2⌋. | Exact binary nullity and planar matching divisibility |
| [Ranđelović’s exact five-vertex degree-monotone saturation question](Conjectures/DegreeMonotoneP5Saturation/) | For n=6t+r, t≥1, exact values are 7t+(0,2,4,5,6,7)[r], except h(9,5)=11; small orders determined. | Written structural proof and exact finite certificates; not Lean-verified |
| [Slimani’s edge-distinguishing circulant question (direction 4)](Conjectures/CirculantEdgeDistinguishing/) | Exact edge-distinguishing thresholds and inequivalent-coloring counts for every connected two-generator circulant and its source-defined subdivisions. | Written all-order formula proofs, explicit finite polynomials, independently checked examples; not Lean-verified |
| [Dugan–Park–Selover’s Rajchgot generating-function denominator conjecture](Conjectures/RajchgotDenominator/) | For every fixed nonnegative i,j, (1−2x)^(i+1)(1−x)^j V_{i,j}(x) is an integer polynomial. | Written all-parameter cutoff and compression proof; independent exact coefficient checks; not Lean-verified |
| [Raney numbers: exact families of zero-run lengths](Conjectures/RaneyZeroRunFamilies/) | The lengths modulo each prime form computable exponential families plus finitely many individual lengths. | Mathematical proof |
| [Side-five modular queens: affine packings in dimensions 4 and 6](Conjectures/ModularQueensAffine54And6/) | Exactly 2,700 and 9,975,000 affine maximum subsets, respectively; does not classify nonlinear packings. | Proof in dimension 4; exact enumeration in dimension 6 |
| [Square-free Hamiltonian cycles in every hypercube of dimension at least eight](Conjectures/HypercubeSquareFreeAllDimensions/) | Every Q_n for n ≥ 8 has a Hamiltonian cycle containing no opposite edge pair of any square. | Combinatorial induction with exact finite base checks |
| [Sun’s Conjecture 3: truncated j-series](Conjectures/SunJTruncationLogConcavity/) | Both truncation families have strictly positive log-concavity differences on their exact degree supports, for every order. | Coefficient identity using Li’s ratio theorem; independent exact checks |
| [Ulfarsson’s reverse-reply strategy conjecture (2.9)](Conjectures/PermutationAvoidanceReverseStrategy/) | For every k ≥ 3, reversing the opponent’s move wins for the second player whenever n ≥ k + (k+1)^2(k−1)^2 + 1. | Written combinatorial proof; not Lean-verified |

## ❌ Disproved — false

| Problem | Result | Verification |
|---|---|---|
| [Gionfriddo–Voloshin’s recursively doubled chromatic equality (Problem 2)](Conjectures/VoloshinDoublingCounterexamples/) | **False** for every h ≥ 11: a recursively doubled system of order 2^h−1 has feasible set {h−1,h}; 2047 is the smallest counterexample order in this class, and the chromatic-number difference is unbounded. | Written construction and exact integer certificate; independent AI audit; not Lean-verified |
| [A000364: Bala’s pure periodicity conjecture for secant numbers](Conjectures/A000364EulerOrSecant/) | Modulo 27, a(1) ≡ 1 and a(19) ≡ 10, although φ(27)=18. Pure periodicity holds exactly when no odd prime cube divides the modulus. | Prior formal refutation; checked independently |
| [A320140: Plouffe’s weighted theta evaluation](Conjectures/A320140PlouffeThetaValue/) | The printed Gamma expression equals the reciprocal of the weighted sum; the sequence itself is correct. | Exact theta and Gamma identities; independent algebraic checker |
| [Alkin–Khromin–Skopenkov spatial linking conjecture (4.5)](Conjectures/AlkinKhrominSkopenkovLinking45/) | Every embedding of a sufficiently large complete graph contains three disjoint triangles whose pairwise linking numbers are all even. | Written Ramsey-parity proof |
| [Altitude of the hypercube](Conjectures/AltitudeQ4/) | **f(Q_d) = d fails for every d ≥ 4**: f(Q_d) ≤ d − ⌊d/4⌋ for all d (product bound + explicit Q_4 ordering); f(Q_3) = f(Q_4) = 3 | Lean-verified |
| [Beck–Farahmand’s antimagic counting-period bound (Theorem 2)](Conjectures/AntimagicQuasiperiods/) | **False**: a once-subdivided star with r arms has least weak counting quasiperiod lcm(1,…,r−1), unbounded even for diameter-three trees. Distinct positive labels have least quasiperiod lcm(1,…,r). | Written exact counting and rational-function proof; independent finite checks; not Lean-verified |
| [Blitvić–Kammoun–Steingrímsson’s five-term packing cutoff](Conjectures/PatternPackingFirstFive/) | Two patterns agree through five prescribed copies but differ at six, 174 versus 132. No universal finite cutoff works. | Written counting proof and independent exact linear-extension check |
| [Calkin–Wilf: unrestricted coordinate criterion](Conjectures/CalkinWilfUnrestrictedCoordinateRule/) | False as an unrestricted extension; binary digits {0,1,2,3,4,5,7,10} are monotone although the coordinate test rejects them. | Proof; exact check of binary minimality |
| [Chapoton’s proposed Hochschild core-label-order partnership](Conjectures/ChapotonHochschildCoreLabelOrder/) | The proposed zeta and M-triangle equalities both fail in every dimension at least three. | Written proof; exact checks in dimension three |
| [Clarke’s dimension-three obstruction question (6.7)](Conjectures/ClarkeDimensionThreeObstruction/) | No three-dimensional lattice polytope of involution type (2,0,1) has both a polynomial equivariant h*-series and an obstructing face. | Written proof using the second Ehrhart coefficient’s period |
| [Digital anomalies (Seraj)](Conjectures/DigitalAnomalies/) | **Conjecture 4.6 false; infinitely many two-digit anomalies** (Pell family x = B²/2) | Lean-verified |
| [Evnin: polynomial recurrence for a nonlocal quartic model](Conjectures/EvninNonlocalQuarticRecurrence/) | No fixed-width polynomial-coefficient linear recurrence for the specified Gaussian-field perturbation. The broader question for local interactions remains open. | Mathematical proof |
| [Graffiti.pc Conjecture 247](Conjectures/Graffiti247/) | A two-hub construction refutes the bound in every regular degree at least seven. | Earlier disproof credited; improved degree threshold |
| [Graffiti.pc Conjecture 267](Conjectures/Graffiti267/) | The sharp distance-to-total-domination ratio is two, even at arbitrarily large prescribed girth. | Earlier disproof credited; sharp extension |
| [Graffiti.pc Conjecture 281](Conjectures/Graffiti281/) | A 15-vertex counterexample beats the proposed total-domination bound. | Earlier disproof credited; smaller explicit witness |
| [Graffiti.pc Conjecture 287](Conjectures/Graffiti287/) | A 27-vertex tree refutes the Havel–Hakimi total-domination bound. | Earlier disproof reported; independent explicit counterexample |
| [Graffiti.pc Conjecture 302](Conjectures/Graffiti302/) | A 22-vertex graph disproves the even-distance bound; the gap is unbounded. | Explicit counterexample and written check |
| [Graffiti.pc Conjecture 354](Conjectures/Graffiti354/) | A 36-vertex tree gives 14 against a proposed lower bound of 15, with an unbounded gap. | Explicit disproof and sharp asymptotic replacement bound |
| [Graffiti.pc Conjecture 398](Conjectures/Graffiti398/) | A five-vertex graph gives 2-domination number 3 against a proposed bound of 1. | Explicit counterexample and written check |
| [Graffiti.pc Conjecture 435](Conjectures/Graffiti435/) | The four-vertex path has 2-independence number 3 against the conjectured bound of 2. | Earlier erratum credited; independent literal counterexample |
| [Graffiti.pc Conjecture 76](Conjectures/Graffiti76/) | An 18-vertex tree of triangles refutes the induced-tree claim. | Earlier disproof credited; independent construction |
| [Hypercube path extension: local degree test](Conjectures/HypercubePathLocalDegreeCriterion/) | The local degree test is insufficient; counterexamples exist in every dimension at least four. | Explicit construction and proof |
| [Inscribed squares in hypercube Hamiltonian cycles (Sagols–Morales-Luna)](Conjectures/HypercubeSquares/) | **False**; square-free Hamiltonian cycle of Q_8 (also Q_9, Q_10); true for n ≤ 6 | Lean-verified |
| [Leading KL coefficient in genus-zero Bruhat intervals (PatternMiner B.6.1)](Conjectures/LeadingKLCoefficientGenus/) 🤖 | **False**: a connected, uncompressible genus-zero interval of length 13 has leading coefficient four. | Explicit witness; independently computed exactly |
| [Mansour’s proposed length-five exactly-once list (Research Direction 6.6)](Conjectures/MansourLengthFiveProposedList/) | The list misses {12232, 12322}. The corrected classification has five nonsingleton classes, not four. | Counterexample by a bijection; exact counts distinguish it from the listed classes |
| [Musin’s nine-face Sperner conjecture (6.4)](Conjectures/MusinSpernerNineFaceSharpness/) | At least [sixteen counted faces for every n ≥ 2](ResearchNotes/MusinSpernerSixteen.md), including geometric convex polytopes; at least [eighteen for smooth S⁴ → S²](ResearchNotes/MusinFourSphereEighteen.md). | Written proof and exact enumeration; not Lean-verified |
| [Order sequences of equal-order simple groups (Cameron–Dey Q8.5)](Conjectures/OrderSequenceSimple/) | **Answered: no**; PSp(6,5) and Ω(7,5) (also PSp(8,3), Ω(9,3)) have incomparable order sequences | Computer-assisted (GAP, cross-checked) |
| [Parity vectors of Hamiltonian cycles of Qₙ are the balanced vectors (Sagols–Morales-Luna)](Conjectures/ParityVectors/) 🤖 | The 'if' direction is false: in $Q_3$ with $k=4$ the balanced vector 0011 is never a parity vector (for $k=2^{n-1}$ every parity vector alternates) | Elementary proof + exhaustive computer check (n ≤ 4) |
| [Propp’s 110001 tiling pattern modulo four (all-order extension)](Conjectures/ProppAztec110001ModuloFour/) | Orders 1–8 are 2 modulo 4 as observed in §5, but order 9 is 0 modulo 4. | Symmetry reduction and independently cross-checked exact enumeration |
| [Propp’s Conjecture 1: domino-and-square Aztec periodicity](Conjectures/ProppAztecConjecture1/) | Modulo 32, the order-1 and order-33 counts are 3 and 19; the exact least period is 96. | Antichain proof and exact counterexample check |
| [Propp’s Conjecture 2: domino-and-square Aztec reflection](Conjectures/ProppAztecConjecture2/) | Modulo 32, orders 3 and 26 sum to −3, but their tiling counts sum to 16, not 0. | Antichain proof and exact counterexample check |
| [Tightness of the bound α₌(Qₙ) ≥ 2ⁿ⁻² for even n (Sagols–Morales-Luna)](Conjectures/AlphaEqLowerBoundTightness/) 🤖 | False at $n=6$: an explicit balanced independent set of size 20 in $Q_6$ gives $\alpha_=(Q_6)\ge 20>16$ | Explicit witness, computer-checked |
| [Unimodality of the radial defect (Sinclair, Conjecture C)](Conjectures/SinclairDefectUnimodality/) | **False**: a simple binary rank-six matroid on 12 elements has defect (0, 1, 0, 5, 0, 0, 0). | Explicit witness; three exact reproducible checks |

## ⏳ Open

| Problem | Progress so far | Verification |
|---|---|---|
| [A combinatorial interpretation of Kazhdan–Lusztig coefficients](Conjectures/CombinatorialInterpretationKazhdanLuszti/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A combinatorial interpretation of Kronecker coefficients](Conjectures/CombinatorialInterpretationKroneckerCoef/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A combinatorial interpretation of ordinary Schubert structure constants](Conjectures/CombinatorialInterpretationOrdinarySchub/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A combinatorial interpretation of symmetric-group character-table row sums](Conjectures/CombinatorialInterpretationSymmetricGrou/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A zero–one bound for the top permitted Kazhdan–Lusztig coefficient when $G=0$](Conjectures/ZeroOneBoundTop/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A000041: a(n) is the number of partitions of n (the partition numbers).](Conjectures/A000041NNumberPartitions/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A000166: Subfactorial or rencontres numbers, or derangements: number of permutations of n elements with no fixed points.](Conjectures/A000166SubfactorialOrRencontres/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A000215: Fermat numbers: a(n) = 2^(2^n) + 1.](Conjectures/A000215FermatNumbersN/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [A000225: Wu’s Mersenne prime-pair criterion](Conjectures/A000225N2N/) | Power-of-two direction proved; 1,590 prime certificates verify the converse through m=1599. The unrestricted converse remains open. | Attributed Lean direction and exact finite certificates |
| [A000330: Square pyramidal numbers: a(n) = 0^2 + 1^2 + 2^2 + ... + n^2 = n*(n+1)*(2*n+1)/6.](Conjectures/A000330SquarePyramidalNumbers/) | Six terms suffice whenever 8 does not divide r−2, and for all 3 ≤ r ≤ 121. The three-term conjecture remains open. | Affine identities and exact checks |
| [A000521: Coefficients of modular function j as power series in q = e^(2 Pi i t). Another name is the elliptic modular invariant J(tau).](Conjectures/A000521CoefficientsModularFunction/) 🤖 | AI research run in progress. | AI research (not human-reviewed) |
| [A000705: n-th superior highly composite number A002201(n) is product of first n terms of this sequence.](Conjectures/A000705NThSuperior/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [Additive colouring of bipartite graphs](Conjectures/AdditiveColouring/) | η ≤ 2 in every order if one bipartition side has maximum degree ≤ 3; verified for all connected bipartite graphs on ≤ 15 vertices. | Partial proof and exact computation |
| [Can holonomic equations for Feynman diagrams be derived from the underlying functional integral?](Conjectures/CanHolonomicEquationsFeynman/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [Chromatic vectors of Hamiltonian cycles of Qₙ (Sagols–Morales-Luna)](Conjectures/ChromaticVectors/) 🤖 | New necessary condition $\sum_{i\in S}c_i\ge 2^{\lvert S\rvert}$; with evenness it characterises chromatic vectors for $n\le 4$ (exhaustive) and $n=5$ (CP-SAT). Open for $n\ge 6$ | AI research + computation (not human-reviewed) |
| [Chromatic-segment vectors δᵢ(h) of Hamiltonian cycles of Qₙ (Sagols–Morales-Luna)](Conjectures/ChromaticSegmentsVectors/) 🤖 | First AI research run stopped at its runtime limit before review (31 unreviewed claims); being re-run | AI research (not human-reviewed) |
| [Classifying board sizes that admit a full placement of modular hyperplane queens](Conjectures/ClassifyingBoardSizesAdmit/) | Exact maximum 2 at side n=2^d, and p at odd n=2^d+r when the least prime factor p exceeds r (e.g. 23 at d=9, n=529). At d=3, n=49, at least 33 fit; additive digit blocks cannot reach 49. Full classification remains open. | Mathematical proofs of the stated ranges and construction obstruction; exact finite checks |
| [Counting full placements of modular queens](Conjectures/CountingFullPlacementsModular/) | Exact unrestricted toroidal counts for sides 11, 13, 17 and 19; exact periodic subclasses and an all-dimension asymptotic for minimum-direction quotients. General count open. | Exact enumeration and mathematical proofs |
| [Critical exponents of morphic images (Currie Conj. 1)](Conjectures/CurrieExponent/) | 4 of 10 morphisms proved, the rest reduce to two words; numerics consistent | Partial proof |
| [Erdős #151: K₄-free clique transversal](Conjectures/ErdS151CliqueFree/) | Verified when H(n) ≤ 12 and n ≠ 53, hence at every order through 60 except 53. The all-orders K₄-free variant remains open. | External Lean proof with published Ramsey inputs (partial range) |
| [Erdős Problem 366 — weaker](Conjectures/ErdS366Weaker/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [Erdős Problem 614](Conjectures/Erdos614/) | Exact in the full ERSS band k+2 ≤ n ≤ 2k; exact beyond 2k through the five-halves transition for k ≥ 660. For k=3, exact at n=104–113; 5818 ≤ f(114,3) ≤ 5820. The all-n problem remains open. [Proofs](ResearchNotes/Erdos614/). | Earlier range Lean-verified; exact finite checks and separately audited scoped bounds |
| [Erdős Problem 64 (Erdős–Gyárfás conjecture)](Conjectures/Erdos64/) | Statement formalized | Statement formalized in Lean |
| [Full non-toroidal placements for all sufficiently large board sizes](Conjectures/FullNonToroidalPlacements/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [Hypercubes with distant faulty vertices (Gregor–Škrekovski)](Conjectures/DistantFaults/) | Holds for n ≤ 6 in both forms (exhaustive) | Computational evidence |
| [Lollipop graphs maximize the hitting time index among connected n-vertex graphs](Conjectures/LollipopGraphsMaximizeHitting/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |
| [Proper conflict-free colouring, Δ = 4](Conjectures/PCFColouring/) | No counterexample on ≤ 12 vertices (exhaustive) | Computational evidence |
| [Schur positivity of monomial immanants of Jacobi–Trudi matrices](Conjectures/SchurPositivityMonomialImmanants/) | All skew Jacobi–Trudi matrices of size ≤ 10 are covered. All-size results include hook or at-most-two-column immanant indices and coefficient partitions with second part ≤ 2. | Published change of basis and exact graded computation (partial) |
| [Van Rees's obstruction for full queen placements on a non-toroidal cube](Conjectures/VanReesSObstruction/) 🤖 | AI research run finished; see the folder's report. | AI research (not human-reviewed) |

## 📝 Notes and handoffs

- [Graffiti.pc #382e](Conjectures/Graffiti382e/): A 29-vertex graph has 2-domination number 6, but Maxine plus domination equals 5. Earlier disproof; independent construction.

- [Graffiti.pc #382d](Conjectures/Graffiti382d/): A 21-vertex graph has 2-domination number 11 against a proposed upper bound of 10.5. Earlier disproof; independent construction.

- [Graffiti.pc #382c](Conjectures/Graffiti382c/): A 35-vertex graph has 2-domination number 17 against a proposed upper bound of 16.5. Earlier disproof; independent construction.

- [Graffiti.pc #351](Conjectures/Graffiti351/): A 44-vertex tree has total domination number 20 against the claimed lower bound 21. Earlier disproof; smaller witness.

- [Graffiti.pc #138](Conjectures/Graffiti138/): An 11-vertex tree has longest induced path of order 9, below the proposed 12; the gap is unbounded in a family of trees. Earlier disproof; smaller witness.

- [Litt’s game: independent reversal results](Conjectures/LittGameReversals/): Laschos’s December 18 revision proved both parts first; independent proofs, examples and arbitrary-delay strengthening retained.

- [A000247: Unit-primitive matrix identity](Conjectures/A000247N2N/): Resolved by a short walk count; listed as a reference identity, not as a new research result.
- [A000332: Adamson’s generating-function product](Conjectures/A000332BinomialCoefficientBinomial/): Resolved by telescoping the finite geometric sums; listed as a reference identity.
- [Clarke’s coefficientwise Ehrhart inequality (8.5)](Conjectures/ClarkeCoefficientwiseEhrhart/): Alternate cone-subdivision and zonotope proof; Jaime Nistal’s earlier proof uses a twisted lattice bipyramid.
- [Clarke’s effectiveness-of-dilates conjecture (8.7)](Conjectures/ClarkeEffectiveDilates/): Independent representation-ring derivation; Jaime Nistal’s earlier odd-dilate proof and Stapledon’s even-dilate result are credited.
- [Erdős #614: ERSS-range research note](Conjectures/Erdos614ERSSBand/): Partial result on Erdős #614: exact value and equality cases for k+2 ≤ n ≤ 2k. The full problem remains open.
- [Handoff from a parallel session](Conjectures/Handoff2026-11/): Kuca/Finch V(a,b), U(a,b) cases, Litt's game, knight sequence; unverified here

- [Two crossings for connected zero forcing on trees](Conjectures/TreeConnectedZeroForcingSingleCrossing/): Stronger orientation-independent counterexamples to a previously refuted claim.

<!-- problems:end -->

## Layout

```
Conjectures/<Name>/README.md   informal statement, motivation, progress, notes
Conjectures/<Name>/Main.lean   formal statement (and eventually the proof)
Playground.lean                scratch space
templates/conjecture/          template for new conjectures
scripts/new-conjecture.sh      creates a new conjecture folder
platform/                      MathResearchLab: web app for finding, recording and testing conjectures (see platform/README.md)
```

## Adding a conjecture

When adding a fully resolved problem, publish its proof or counterexample, `Conjectures/` entry, `problems.toml` status, and regenerated counts together. Keep partial results and independent rechecks of already resolved problems labeled separately; do not add them to the totals as fresh resolutions.

```sh
scripts/new-conjecture.sh MyConjecture "My Conjecture"
```

## Building

```sh
lake exe cache get   # download prebuilt Mathlib (first time only)
lake build
```

Unproven conjectures use `sorry`, which Lean reports as a warning, not an error.
