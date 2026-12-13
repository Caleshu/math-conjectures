# Erdős #668: a short proof for the sixteen-point extremizer

**Theorem.** Exactly one congruence class of planar 16-point sets attains the maximum 41 unit distances. Congruence includes reflections. This rederives the already published value C(16)=1 from [Manan Gupta’s November 2026 write-up](https://github.com/mnn31/erdos-notes/blob/6121af6f490d65db87401368c818f36498e15a15/results/0668/WRITEUP.md), which uses a more general exact enumeration of triangle orientations. Here the product structure makes that enumeration unnecessary. This is not a new value, a new u(16) bound, or a resolution of the asymptotic question.

[Alexeev–Mixon–Parshall, Theorem 1 and Appendix A](https://arxiv.org/html/2412.11914v2#A1) supply u(16)=41 and the unique extremal abstract graph (the n=16 graph6 row in Table 2). They describe its displayed realization as a sum of diamonds with a bonus edge. Here is the remaining all-realizations argument, which does not assume an embedding resembles their drawing.

Label the vertices ij of a 4×4 square array with indices 0,1,2,3. In each row and column put the edges D={01,02,03,12,13}, and include the extra edge 22–33. The isomorphism from these 16 cells in row-major order to the paper's zero-based graph6 labels is:

    12 14 7 9  13 15 8 10  4 5 2 0  6 11 1 3

In any injective unit realization, translate p_00 to zero. Every 00,i0,ij,0j for i,j>0 is a unit four-cycle, so it is a rhombus and p_ij=p_i0+p_0j. Indeed its two opposite vertices are the two distinct intersections of the unit circles centered at the other pair; those intersections sum to the two centers. Thus all placements are sums of the two axes, with no geometric assumption beyond the unit edges and injectivity.

Let w=(1+i√3)/2, A=(0,1,w,conjugate(w)). Rotate so p_10=1 and, if needed, reflect so p_20=w. The diamond on the first axis is then forced to be A. The other axis is either zA or z times the entrywise conjugate of A, for |z|=1, since its equilateral triangles at the shared edge 01 have opposite sides. As unlabelled sets, A equals its conjugate, so both produce A+zA. The extra edge 22–33 has vector (w−conjugate(w))(1+εz), where ε=+1 or −1 records the labelling of the second diamond. Its squared length condition is 3|1+εz|²=1, or Re(εz)=−5/6. Therefore z is one of ±((-5+i√11)/6) or the conjugate choices. Replacing z by −z only translates the sum because −A=A−1. Replacing z by its conjugate only reflects the sum because A is conjugation invariant. Hence at most one congruence class.

For existence take z=(-5+i√11)/6 with the ordered second axis zA. A collision between two different columns would force z into Q(i√3), which it is not; within a column A is injective. The 40 Cartesian edges and the extra edge are realized, so the known global upper bound gives extremality.

[Standalone exact checker](check-erdos668-n16.js) decodes the source graph6, independently finds and checks the displayed relabeling, and compares all 120 pairs in Q(√3,√11) by small integer arithmetic. Result: 16 distinct vertices, exactly the 41 intended pairs. Run with Node.js without dependencies. No Lean or absolute-priority claim.

## Avoid duplicated neighboring targets
- Alper Ferudun's [2026-10-17 unrefereed manuscript](https://eulersolve.org/papers/ep-668/) explicitly proves C(20)=2 up to isometry. Do not queue n=20 as a fresh result without first reading and citing it. The general problem remains open.
- C(21) is already known to be continuum: the source paper gives the flexible triangle-plus-wheel maximizing construction and the [working report](https://www.erdosproblemaday.com/report/668) supplies an explicit range with varying diameter.
- For n=22, [certified u(22)=60](https://artwaste.land/strata/the-sixty-first-distance/) and a beam dataset of 35 known examples are not a complete extremal-graph catalogue. The n=16–21 argument cannot silently assume that list is exhaustive.
