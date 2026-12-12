# One singleton: every strongly connected component of order at most eight can contain it

**Theorem.** In a tournament with one letter occurring once and all other letters occurring twice, the tournamented major-index polynomial is unimodal whenever the strongly connected component containing the singleton has at most eight vertices. The number, size, and internal orientations of all other components are unrestricted. In particular, this covers all tournaments with seven doubled letters and one singleton.

The 40-call MathResearchLab batch identified a proof for a singleton component of order four. This note extends the scope by relaxing its common-center test and checking every possible small core exactly. The [1985 major-index question](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15) and the one-singleton family for arbitrary strongly connected tournaments remain open. The [directed-triangle theorem](https://github.com/1337isnot1337/solved-conjectures/blob/6fc7b596e9ea06cc94b8a5b98a78d5a5e3253f07/research/bressoud-goulden/triangle.md) treats arbitrary multiplicities when all components have order at most three. The [separate large-order result](OneSingletonCutoff.md) covers all orientations with at least 50 doubled letters.

## Why the other components do not create a dip

Use the [ordinal-sum factorization](RecurrenceAndSupport.md#ordinal-sum-reduction) to write the full polynomial as the core polynomial $F$ times a Gaussian multinomial and the internal polynomials of the other components. The multinomial is symmetric unimodal and has integer center: its degree sums the products of the component masses over distinct pairs, and at most one component has odd mass.

The polynomial of a tournament on $j$ doubled letters factors as $G_j Z_j(q^2)$, where $G_j=\prod_{i=1}^j[2i-1]_q$ and $Z_j$ enumerates orders by backward-arc count. It is symmetric unimodal with integer center. To see this inductively, average the recurrences for the first and last vertex of the order. For vertex $v$ with outdegree $d_v$, the shifts of the two terms in $Z_j(q^2)$ are $2d_v$ and $2(j-1-d_v)$. Multiplication by $[2j-1]_q$ leaves a pair of intervals that overlap, since the two shifts differ by at most $2j-2$. That pair is symmetric unimodal about the integer $2(j-1)$, independent of $v$. Each remaining factor $G_{j-1}Z_{j-1}(q^2)$ is symmetric unimodal about the same integer for every deletion, by induction from $j=1$. Convolution and summation at a common center prove the assertion.

Consequently $F$ is multiplied by a symmetric unimodal polynomial $E$ with integer center. Write $E$ as a nonnegative sum of constant intervals supported on integer indices $[a,b]$, all with the same sum $a+b$. Extend the coefficients $f_i$ of $F$ by zero. The difference at degree $k$ after multiplying by an interval is $f_v-f_u$ with $u=k-b-1$, $v=k-a$, and $u+v=2k-1-(a+b)$, the same odd integer for every interval. For this particular $F$, let $S_-$ be the smallest odd $u+v$ giving $f_v-f_u<0$ with $u<v$, and $S_+$ the largest such sum giving $f_v-f_u>0$. If $S_-\ge S_+$, a negative first difference of the product followed by a positive one is impossible: that would require a negative comparison at a strictly smaller sum than a positive comparison. This condition need not fix the mode at the core's mean, and does not require reciprocal coefficients.

## Exact certificate

For each rooted strongly connected core on at most eight vertices, the [checker](./check-small-singleton-components.cjs) evaluates the subset recurrence of [Theorem 3.2](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15). With $r$ doubled letters, exponents lie between $0$ and $D=2r^2$: each pair contributes at most the product of its multiplicities. For odd sums in $[1,2D]$ the checker compares all $u<v$ with at least one index in $[0,D]$, padding with zeros. Odd sums below that range cannot give a negative comparison, and odd sums above cannot give a positive one. Thus these exterior sums cannot make a negative comparison precede a positive one. The test $S_-\ge S_+$ passes for all cores. Only integer arithmetic is used; even the largest total number of words, $15!/2^7$, is below the exact-integer limit of JavaScript.

To cover all rooted cores, first enumerate every labeled ordinary tournament (the root removed); for each as yet unseen mask, mark all its vertex permutations and retain one representative. Then try every orientation of the singleton's incident edges, retaining those with full forward and reverse reachability from the singleton. The nonzero counts of retained representatives by total order are:

| Core order | 1 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tests | 1 | 1 | 8 | 32 | 254 | 2,771 | 50,668 |

For cores of order at most five the checker also directly enumerates the words and scores every two-letter projection, independent of the subset recurrence. A separate replay using the last-occurrence permutation sum agreed on the tests through order eight. This is an exact finite certificate joined to a proof for unrestricted exterior size, not a Lean formalization or a priority claim.

Run `node ResearchNotes/BressoudGoulden/check-small-singleton-components.cjs` from the repository root.

See the [nine-vertex extension](NineVertexSingletonComponents.md), which also removes the restriction on the center of the exterior multiplier.
