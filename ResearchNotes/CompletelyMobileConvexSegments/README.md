# Completely mobile mutual visibility of segment disjointness graphs

**[Consolidated manuscript](completely-mobile-segment-disjointness.tex).** The nine-page article includes both exact classifications (all convex polygons and all double chains), the sharp full-hull threshold, and the general six-hole bound. The earlier convex-only manuscript remains preserved as `paper.tex`.

**Exact result for every convex polygon**, addressing the completely mobile variant raised in [Ndjatchi et al., arXiv:2612.29284v1, Section 8 item 4](https://arxiv.org/html/2612.29284v1#S8). Write N = n(n-1)/2. The completely mobile mutual-visibility number is N−6 for 12 ≤ n ≤ 16 and N−5 for n ≥ 17. For n = 5,6,7,8,9,10,11 it is respectively 4,8,12,19,28,38,49, exactly the ordinary mobile number from the source.

The [manuscript](paper.tex) proves the upper range n ≥ 19 analytically using three-slide exchanges of labeled robots and reconfiguration of disjoint boundary side holes. It also proves that six holes suffice whenever a general-position planar set contains a convex 14-point subset. The remaining orders are finite exact certificates. The five-hole obstruction is particularly simple: in orders 12–16 no admissible five-hole set can contain a central diagonal.

## Reproducibility

These programs do not require external libraries.

- `node check-small-all.js`: constructs a completely mobile configuration for each n = 5–13 at its claimed bound. Computes exact shortest paths, checks every slide, and merges return-permutation orbits. The reported one orbit and coverage of every original hole certify complete rather than ordinary mobility.
- `node check-central-hole.js`: independently excludes five-hole configurations containing the central diagonal for n = 12–16 via exact branching on unsatisfied visibility constraints (also gives witnesses for n = 17,18).
- `g++ -O3 -std=c++17 check-central-hole-independent.cpp -o check-central; ./check-central`: checks every four-element supplement to that diagonal, independently of the branching implementation. Counts: 677040, 1353275, 2555190, 4598126, 7940751, all with zero admissible.
- `node check-five-holes.js`: replays explicit boundary and diagonal robot transpositions at n = 17,18,19,20,23, checking all encountered hole sets. The first two orders close the finite gap in the analytic proof; the other three are sanity checks.

No claim is made about exact complete mobility for arbitrary nonconvex point sets, nor about the separate ordinary mobility Question 7.7. This is a scoped full theorem, not a resolution of all Section 8. AI-assisted written proof and exact computer verification, not Lean-formalized or peer-reviewed.


**Extension:** [Sharp full-hull threshold](full-hull-threshold.md): five holes suffice whenever the full hull has at least 17 vertices, including arbitrarily many interior points. The value is exact with at most three interior points, and the uniform threshold 17 is sharp.

**Extension:** [Double chains](double-chains.md): the completely mobile number is determined for every double chain of order at least five, including nonconvex examples with only four hull vertices. The value is N−5 at every order at least 14, with exact small-order exceptions; the proof is analytic for orders at least 19.

**Ordinary mobility:** [Separated-block construction](ordinary-separated-blocks.md) improves the universal nine-hole threshold from 412 to 33, gives seven holes from 124, and sharp worst-case five holes from 965. Question 7.7 remains open for orders 10–32.

**Ordinary octagonal hull:** [Eight full-hull vertices suffice for nine holes](ordinary-octagon.md), even at orders 10–24 excluded from the source's general eight-hull threshold. Analytic proof and independent exact replay.

**[Nested-layer reservoir obstruction](layer-reservoir-obstruction.md).** An exact ten-point example with seven hull vertices requires peak nonboundary hole counts 6, 4 and 3 for reservoir budgets 10, 11 and 12, respectively. Exact replay corrects the Lab's restricted classification and confirms a successful nine-hole walk; this does not settle Question 7.7 generally. [Reproducible checker](check-layer-reservoir.js).
