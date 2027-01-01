# Research notes

These write-ups record scoped results and obstructions separately from the repository's conjecture status tables. Partial answers do not mark their parent problems solved. Proofs are not Lean-formalized or human-refereed unless stated, and no claim of literary priority is made.

| Topic | Result |
|---|---|
| [Allagan–Gao–Testart Problem 7.3: higher Lehmer stabilization](LehmerHigherStabilization.md) | A unique local coloring characterizes stabilization by each k in both domains (indeed for any integer word). |
| [Adamczewski–Klostermeyer’s smaller Gamma–Theta example question](GammaThetaSmallerExample.md) | A 45-vertex example has domination and eternal domination numbers 3 and clique-cover number 5; the earlier refutation is credited. |
| [Antimagic counting quasiperiods](AntimagicQuasiperiods.md) | Exact unbounded periods for once-subdivided stars; Beck–Farahmand Theorem 2 is false. [Checker](check-antimagic-periods.py). |
| [Three-probe directional localization](DirectionalLocalizationCubic.md) | All subcubic graphs and triangle-covered quartic graphs; general Q6.3 remains open. [Checker](check-q63-median.cpp). |
| [Erdős #614, orders 104–114](Erdos614/) | Ten exact values at k=3 and n=104–113; audited interval at 114, not exact. |
| [Directional localization of clique products](DirectionalLocalizationProducts.md) | Full answer to Jones–Kinnersley Q6.1; mixed alphabet formula. |
| [Full-feedback directional localization](DirectionalLocalizationFullFeedback.md) | Full affirmative answer to Jones–Kinnersley Q6.4, unbounded even at diameter two. |
| [Erdős #934, degree four](Erdos934/) | The first missing positive exact edge count is 51: every size 1–50 occurs, and a computer-assisted census gives 122 isomorphism classes at 50. Sizes 52–70 occur exactly at 52, 53, 54, 56, 60 and 70. The at-least threshold 71 was already known; the general problem remains open. |
| [Two-digit Pell family](DigitalAnomalyPellFamily.md) | Shorter verification of the previously recorded all-rational-fractions theorem, with prior credit. |
| [Strong list edge coloring of block chains](StrongListBlockChains.md) | Eight-list extension over two consecutive blocks; exact cyclic-chain indices. Scoped result toward Problem 14; not a full solution. [Checker](check-strong-list-block-chains.py). |
| [Upper total versus Z-Grundy equality](UpperTotalZGrundyEquality.md) | Smallest counterexample to sufficiency of Proposition 17; exact structural criterion and corrected join formula. [Checker](check-upper-total-z-grundy.js). |
| [Closed and L-Grundy equality](ClosedLGrundyEquality.md) | Remaining two variants of Dravec’s CALDAM 2024 Problem 3; obstruction and path characterization, polynomial recognition. [Checker](check-closed-l-grundy-equality.js). |
| [Radić’s k-limited domination equality](RadicLimitedDominationEquality.md) | Full Open Problem 2: recursive structural characterization, fixed-k polynomial recognition and coNP-completeness. [Checker](check-radic-limited-domination-equality.js). |
| [4-regular Grundy total domination equality](FourRegularGrundyTotalDomination.md) | Full 2016 Problem 4, precisely two extremal graphs; earlier bipartite announcement credited. [Checker](check-four-regular-grundy-total-domination.js). |
| [Cubic Grundy total domination equality](CubicGrundyTotalDomination.md) | Full answer to 2016 Problem 3: exactly three extremal cubic graphs. [Checker](check-cubic-grundy-total-domination.js). |
| [Extremal Grundy total domination](GrundyTotalDominationEquality.md) | Complete answer to 2016 Problem 1 with unique-matching and path/leaf-pair descriptions; polynomial-time recognition. [Checker](check-grundy-total-domination-equality.js). |
| [Growth of single-pattern cycle-avoidance](CycleAvoidanceGrowth.md) | Saddle-point equivalent for one forbidden cycle; explicit leading constant and factorial-logarithmic equivalent for forbidden permutations with several cycles. |
| [Smallest singleton lifts](CycleWilfSingletonLift.md) | Exact preservation and reflection of cycle-Wilf equivalence, with the first differing host size shifted by the number of anchors. |
| [Nontrivial cycle-Wilf equivalence](CycleWilfNontrivial.md) | Elizalde–Quail–Rombach Question 7.1, full affirmative answer by a cycle-support-preserving bijection. [Article](CycleWilfNontrivial.tex), [checker](check-cycle-wilf.js). |
| [Real-rooted averaged orientation determinants](AverageMatchingRealRooted.md) | Mira-Albanés Conjecture 6.6 for every graph; stronger multivariate stability. [Article](AverageMatchingRealRooted.tex), [checker](check-block-determinants.py). |
| [Quantitative timing of the last Litt-game reversal](LittGameReversals/late-reversal-timing.md) | For Laschos’s coin pair, the last reversal is $(\sqrt2-1)/(8\delta)+O(1)$ at excess bias $\delta$ over the critical bias. Independent quantitative refinement; not a new resolution of the earlier question. [Exact checker](LittGameReversals/check-late-reversal.js). |
| [Rajchgot-index generating-function denominator](RajchgotDenominator.md) | Dugan–Park–Selover equation (6) proved for all nonnegative deficit pairs, with a finite numerator procedure. [Article](RajchgotDenominator.tex), [checker](check-rajchgot-denominator.js). |
| [Grid coloring without bichromatic paths on six vertices](GridP6ColorBound.md) | Every d-dimensional grid admits d+2 colors for k≥6; odd-dimensional parity-independent P5 construction obstructed; general P5 remains open. [Checker](check-grid-P6-colors.js). |
| [Edge-distinguishing thresholds and counts of two-generator circulants](CirculantEdgeDistinguishingCounts.md) | Both parts of Slimani §12 direction 4 answered for every source-defined graph and subdivision: [threshold formula](CirculantEdgeDistinguishingThreshold.md), exact counts, five exceptional polynomials. [Article](CirculantEdgeDistinguishing.tex), [threshold checker](check-circulant-edge-threshold.js), [count checker](check-circulant-edge-counts.js). |
| [Counterexamples to recursively doubled chromatic equality](VoloshinDoublingCounterexamples.md) | Gionfriddo–Voloshin Problem 2 disproved at every h≥11; exact feasible set {h−1,h}, minimal order 2047. [Article](VoloshinDoublingCounterexamples.tex), [construction certificate](check-voloshin-doubling.js), [minimality checker](check-voloshin-1023.js). |
| [Rainbow-partition anti-Ramsey formula](RainbowPartitionAntiRamseyLargeOrders.md) | Janjić–Kamčev–Tukara Question 6.1 proved for every n≥20 and n=16; remaining small orders open. [Exact finite checker](check-rainbow-partition-finite.js). |
| [Sharp four-point two-cover bound](MinimalFourPointTwoCovers.md) | Bai–Gu–Patkós–Zang Conjecture 2.1 for p=i=2: sharp asymptotic k^4/16 and exact even-k bound. General parameters remain open. |
| [Exact five-vertex degree-monotone saturation](DegreeMonotoneP5Saturation.md) | All-order formula, four remaining residues and n=9 exception. [Article](DegreeMonotoneP5Saturation.tex) and [checker](check-dm5-saturation.js). |
| [Exact Aldous eigenvalue transition](LvZhouAldousTransition.md) | Full solution of Lv–Zhou Problem 7.2: strict transition, no equality and sublinear prefix recurrence. [Article](AldousTransition.tex). |
| [One-leaf certified domination counting](OneLeafCertifiedDominationCounting.md) | Full resolution of Gałązka–Wdowicka's bipartite fixed-leaf question, including connected subcubic bases. [Article](OneLeafCertifiedDominationCounting.tex). |
| [Dynamic Seidel switching: arbitrary multipartite periods](DynamicSeidelMultipartitePeriods.md) | Every positive period occurs with floor(5k/2)−1 or any larger part count and O(kℓ) vertices. Exact spectra through twelve parts over all moduli; minimum part counts for periods 3,4,5,6,8 are 6,5,11,8,11 (not monotone). [Article](MultipartiteSwitchingPeriods.tex). General minimum-part function remains open. |
| [Dynamic Seidel switching: unbounded fixed-rule fan periods](DynamicSeidelFanPeriods.md) | Every fan F_(8t+7) under T_(3,4) is periodic with equal labeled/isomorphism periods at least 4t+5; exact polynomial criterion and parity. [Consolidated article](MultipartiteSwitchingPeriods.tex). Full fan spectrum remains open. |
| [Dynamic Seidel path periods and transients](DynamicSeidelPathPeriodParity.md) | All even orders: exact transient congruences, squarefree polynomial criterion and period parity. All odd orders: advancing-frontier bound on transient plus period, exact fixed-state criterion. General direct period formula remains open. [Even checker](check-even-path-seidel.js), [odd checker](check-odd-path-seidel.js). |
| [Litt’s game: strict-half partial results](LittGameReversals/strict-half-partial.md) | Two uniform-in-horizon analytic regimes for Laschos’s Question 1 (strong bias without a heavy-only cross-extension, and distinct single non-heavy letters); the unrestricted question was proved in [Laschos v2](https://arxiv.org/abs/2612.29309v2). |
| [Litt’s game: multiple reversals](LittGameReversals/) | Independent proofs of multiple reversals and uniform boundedness, both already proved in [Laschos v2, §14](https://arxiv.org/html/2612.29309v2#S14); additional examples and arbitrary-delay theorem. |
| [Completely mobile convex segment disjointness graphs](CompletelyMobileConvexSegments/) | Exact completely mobile number for every convex polygon; six-hole bound for any convex 14-point subset [sharp five-hole threshold at 17 full-hull vertices, exact with at most three interior points](CompletelyMobileConvexSegments/full-hull-threshold.md), and [complete classification for every double chain of order at least five](CompletelyMobileConvexSegments/double-chains.md); [ordinary mobility universal nine-hole bound from 33 points](CompletelyMobileConvexSegments/ordinary-separated-blocks.md). |
| [Ordinary mobility: nine and eleven convex points](CompletelyMobileConvexSegments/ordinary-nonagon.md) | Analytic N−9 for a convex nonagon and sharp uniform N−6 for a convex eleven-point subset, arbitrary additional points; Question 7.7 remains open in general. |
| [Nested-layer reservoir obstruction](CompletelyMobileConvexSegments/layer-reservoir-obstruction.md) | Exact peak 6/4/3 for supports of 10/11/12 segments on one seven-hull configuration; corrected finite classification; not a counterexample to Question 7.7. |
| [Ordinary mobility: eight-vertex hull](CompletelyMobileConvexSegments/ordinary-octagon.md) | Nine holes suffice at every order n≥10 whenever the full hull has at least eight vertices; explicit analytic move sequence and independent exact replay. |
| [Mukherjee–Ray greatest-tree threshold](MukherjeeRayGreatestTreeThreshold.md) | Full proofs of 6.1 and 6.2: exact cutoff for every p ≥ 6, with no gaps below it. |
| [Mukherjee–Ray maximal-tree classification](MukherjeeRayMaximalFrontier.md) | All-order maximal polynomials and graph counts for six, seven, and eight leaves. |
| [Ordered crossing for trees](TreeConnectedZeroForcingSingleCrossing.md) | Two crossings in either orientation at every order from eight; credits the earlier refutation for a fixed orientation. |
| [Unicyclic graphs with one attachment](UnicyclicConnectedZeroForcingSingleAttachment.md) | Unimodality for one attachment, exact one-leaf extrema, triangle path attachments, and minimum order seven for unicyclic failure of log-concavity. |
| [Unicyclic unimodality](UnicyclicConnectedZeroForcingUnimodality.md) | Exact certification through order eighteen; proofs for equal pendant paths and arbitrary bundles of at least two leaves. |
| [Unicyclic extrema](UnicyclicConnectedZeroForcingExtrema.md) | Complete least/greatest existence classification for every feasible order and leaf count. |
| [Subcubic dissociation equality](LiYangXuJinMinimumOrderDissociationEquality.md) | Classifies equality in inequality (3) of Li–Yang–Xu–Jin. |
| [Exactly-once patterns](MansourExactlyOnceCompositionsMultisets.md) | Classifies all 541 length-five order patterns into 273 exactly-once classes for fixed multisets and fixed-sum compositions. |
| [Rational q-FiboCatalan positivity](RationalQFiboCatalanPositivity.md) | Nonnegative integer coefficients in the coprime and gcd-two cases. |
| [So spectral uniqueness](SoSpectralUniquenessLargePrimeDyadic.md) | A large-prime dyadic family, not the unrestricted question. |
| [Thawinrak magic positivity](ThawinrakMagicPositivityAlternate.md) | Alternate counterexample with the prior disproof credited. |
| [Gordon game search](GordonGameSearch/) | Replayable order-23 witness with credit for the known winning color, plus a reproducible search packet. |
| [McNew–Setty covering submultiplicativity](McNewSettyCoveringSubmultiplicativity.md) | Coprime submultiplicativity and scoped extensions, with credit for earlier exact formulas. |
| [Tree zero-forcing unimodality](TreeZeroForcingFewLeaves.md) | Holds when the order is at least L(L−1), where L is the number of leaves; arbitrary trees remain open. |
| [Musin’s two-dimensional-fiber Sperner problem](MusinFourSphereSeventeen.md) | [At least eighteen for the smooth four-sphere](MusinFourSphereEighteen.md) and [at least sixteen in every covered dimension](MusinSpernerSixteen.md), including geometric convex polytopes. The bounds are not known to be attained. [Earlier fifteen-face reduction](MusinFifteenFaceReduction.md). |
| [Ulrigg’s genus-two dot-product route](UlriggGenusTwoDotProducts.md) | Planar cores and nonalternating toroidal attachments are ruled out. The alternating case remains open; no core appears in the catalogued orders 20–26 checked. |
| [Graffiti.pc #418b](Graffiti418bVertexCoverProof.md) | Alternate vertex-cover proof of the additive path-cover bound; credits earlier full proofs and does not change the tally. |
| Proper conflict-free five-coloring, maximum degree four | [Three-edge-cut reductions](PCFThreeEdgeCut.md), [matching four-edge cuts with terminal cycles](PCFAlignedFourEdgeCut.md), and [four-edge cuts with repeated endpoints](PCFTwoCapFourEdgeCut.md). The full conjecture remains open. |
| [Sun’s zero-sum conjecture 1.1(i)](SunZeroSumConjecture11i.md) | Includes the [case of even modulus with at most three odd entries](SunZeroSumThreeOdd.md). Unrestricted parity counts remain open. |
| Sinclair’s radial log-concavity (Conjecture B) | [All simple matroids of rank at most four](SinclairRadialLogConcavityRankFour.md) and [a separated rank-five family](SinclairRadialLogConcavitySeparatedRankFive.md). The general conjecture remains open. |
| [Erdős #614](Erdos614/) | Exact extremal number and equality cases throughout the ERSS band; a further range for large $k$. |
| [Erdős #556, nine-cycle case](Erdos556C9NeighborhoodObstruction.md) | A four-vertex neighborhood restriction for hypothetical counterexamples; unrestricted colorings are not settled. |
| [Calkin–Wilf](CalkinWilf.md) | Small-digit monotonicity, the first binary exception, eventual monotonicity for product-form digit sets, and exact lower growth below the first linear cap. |
| [Mandal's modified totient](MandalPhiPlus.md) | No second solution with at most four distinct primes; finiteness for each fixed prime count. |
| [Evnin's continuum question](EvninContinuum.md) | A nonlocal quartic obstruction and a Gaussian finite-rank criterion. |
| [Raney zero runs](RaneyZeroRuns.md) | Exact eventual families of possible and record run lengths; closed form for prime-power parameters. |
| [Hypercube prescribed paths](HypercubePrescribedPath.md) | A nonextendable path despite all vertices passing the local degree test. |
| [Scramble number and screewidth of Q₆](HypercubeScrambleNumberQ6.md) | sn(Q₆) = scw(Q₆) = 30, two below gon(Q₆) = 32. |
| [Gonality of polytope graphs](PolytopeGonality.md) | The 24-cell has first gonality 16 and [second gonality 24](24CellSecondGonality.md) for all positive edge lengths. Ten of 13 Archimedean graph gonalities are exact; the other three have bounds. |
| [Gonality of demicubes](DemicubeGonality.md) | Exact gonalities 14, 28, 56, and [112](EightDemicubeGonality.md) in dimensions 5–8, including for arbitrary positive metric edge lengths. |
| [Modular queens](ModularQueensLineSums.md) | Exact common line sums and optimal uniform partitions, with a polynomial-in-translations proof. |
| [Small modular queens boards](ModularQueensSmallBoards.md) | Exact packings and colorings for side lengths 4 and 6, and an exact count of maximum packings on the side-5 cube. |
| [Side-five modular queens](ModularQueensSideFiveEven.md) | Exact packing and coloring in every even dimension, with a uniform-marginal criterion for equality. |
| [Side-five affine queens](ModularQueensSideFiveAffine.md) | Exact affine classification in dimensions 4 and 6 and odd-cycle constructions in every even dimension at least six. |
| [Exact-length fourth powers](FourthPowerExactLength.md) | Eventual threshold of sixteen positive terms, with a certified bounded check of exceptions. |
| [Dorward’s Conjecture 4.1](Dorward112Unimodality.md) | Full proof of unimodality for the statistic on words containing 112 exactly once. |
| [Dorward’s Question 5.2: all-multiplicity Wilf equivalence](DorwardAllKWilf.md) | Full affirmative answer, with an infinite family of strongly equivalent pairs. |
| [A000521 coefficient ratios](A000521StrictRatios.md) | Strict ratio decrease to 1, with prior attribution and an independent proof. |
| [Sun’s truncated j-series](A000521TruncationLogConcavity.md) | Both coefficientwise nonnegativity assertions hold at every order, with exact positive support. |
| [A000521 perfect powers](A000521PerfectPowersThrough20000.md) | Exact exclusion through index 20,000; [all-index valuation tests](A000521StructuralValuations.md) exclude additional infinite families. The general conjecture remains open. |

- [Propp’s Aztec-diamond Conjecture 4](ProppAztecConjecture4FullProof.md): exact periods at every power of two, starting at the first board.
- [Propp’s domino-and-square Conjectures 1 and 2](ProppAztecConjectures1And2ModuloThirtyTwo.md): both fail at modulus 32; the exact period is 96.

- [A356514 by reflection](ProppAztecStraightSkewSquareDivisibility.md): reduced-graph count and exact criterion for sharpness.

- [Exact sharpness classes for A356514](ProppAztecThreeTetrominoSharpness.md): the lower bound is attained outside 6, 7 and 8 modulo twelve.

- [A356514 second lift](ProppAztecThreeTetrominoSecondLift.md): exact exponents in eleven of the twelve residue classes.
