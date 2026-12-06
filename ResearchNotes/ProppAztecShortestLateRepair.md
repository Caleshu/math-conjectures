# Bounds on the last shortest repairs of an Aztec diamond

Let M be any nonperfect matching of the order-n Aztec diamond. Write N=n(n+1) and let u be the number of unmatched vertices of each color. The shortest augmenting path has length

```text
O((n+1) log(1+n/u)).
```

In particular no globally shortest policy ever uses a path longer than O(n log n). Starting at any state with u holes of each color, the total edge flips to reach a perfect matching by any globally shortest policy are at most

```text
O((n+1) log binom(n+u,u)).
```

Thus if a near-perfect state has o(n) holes of each color, its difference from every shortest-path completion is o(n²) edges. Any bulk orientation limits already established at such a state would persist to the completed matching. The earlier uniform-tie result reaches O(n²/log n) holes with asymptotically equal bulk orientations, so these results leave a gap between the two proved regimes.

[Levine's 2024 MIT question](https://www.samuelfhopkins.com/docs/jim_problems.pdf#page=4) · [Earlier cutoff result](./ProppAztecUniformShortestPhases.md) · [General expansion approach to short augmentations](https://doi.org/10.1145/73007.73060)

## A fractional matching gives a quantitative Hall bound

In rotated coordinates the two color classes are complementary rectangular parity grids. Swap the axes if needed and index black vertices (i,j) in {1,…,n}×{0,…,n} and white vertices (a,b) in {0,…,n}×{1,…,n}. A black-to-white edge is given by a∈{i−1,i} and b∈{j,j+1}. Switching colors and transposing coordinates preserves this rule.

Define F on {1,…,n}×{0,…,n} by

```text
F(i,i−1)=(n+1−i)/(n+1),  F(i,i)=i/(n+1),
F(i,a)=0 at all other entries.
```

Its row sums are 1 and column sums n/(n+1). Define G=((n+1)/n)Fᵀ and T=F⊗G, with rows indexed by black and columns by white. Its row sums and column sums are all 1. Its positive entries are exactly the diamond edges. This provides a fractional perfect matching.

For S a black subset, let a_w=Σ_(v∈S) T(v,w). Its neighbor set consists of the positive a_w. With K=T Tᵀ and Q(S,Sᶜ)=Σ_(v∈S,v'∉S) K(v,v'), double stochasticity gives

```text
|N(S)|−|S| = Σ_(w∈N(S)) (1−a_w)
            ≥ Σ_w a_w(1−a_w) = Q(S,Sᶜ).
```

Here N(S) denotes the neighbor set, distinct from the board size N. The product K=A⊗B has symmetric stochastic factors A=((n+1)/n)FFᵀ and B=((n)/(n+1))GGᵀ. Its factor entries satisfy

```text
A(i,i+1)=i(n−i)/(n(n+1)),            A(i,i)≥1/2,
B(j,j+1)=(j+1)(n−j)/(n(n+1)),        B(j,j)≥1/4.
```

The diagonal bounds follow from the sum of squares of at most two nonzero entries of known sum in the corresponding F row or column.

Route each ordered pair of black sites by first changing i while holding the initial j, and then changing j while holding the destination i. An undirected edge changing i between i and i+1 lies in at most 2i(n−i)(n+1) such routes. An edge changing j between j and j+1 lies in at most 2(j+1)(n−j)n routes. From the factor bounds each load is at most 8n(n+1)² times the weight K of the undirected edge. Every route from S to Sᶜ uses a crossing edge. Summing these upper bounds on the crossing loads gives

```text
Q(S,Sᶜ) ≥ |S|(N−|S|)/(8n(n+1)²)
         ≥ min(|S|,N−|S|)/(16(n+1)).
```

This proves the same lower bound for Hall surplus. Coordinate transposition proves it for white subsets too.

## Alternating search from both free sets

Set η=1/(16(n+1)). Orient unmatched edges from black to white and matched edges from white to black. Start a forward search at all u black holes. Write S_j for the black sites reachable by a directed walk of length at most 2j. If a white hole is adjacent to S_j there is an augmenting path of length at most 2j+1. Otherwise all whites in N(S_j) have mates. Each such white is reachable from a black root in at most 2j+1 steps. An unmatched incident edge can be used directly. If the adjacent black site is matched to that white, the black site is not a free root. Its only incoming arc is from that white, so the white already precedes it on a shortest walk. The matched black partners of these whites therefore belong to S_(j+1), and are distinct from the u free starting sites. As long as |S_j|≤N/2, it follows that

```text
|S_(j+1)| ≥ (1+η)|S_j|+u.
```

The term u is useful when u is already comparable to n or larger. The corresponding reverse search from the u white holes satisfies the same bound for its reached white sets, by color symmetry. If neither finds an augmenting path first, after

```text
t = ceil(2 η^(-1) log(1+η(N/2+1)/u))
```

steps both reached sets contain more than N/2 sites of their own colors. Indeed add u/η to the recurrence and use log(1+η)≥η/2. From the reverse-reached whites, one extra directed step backward reaches more than N/2 blacks, unless it reaches a free black and already gives an augmentation. Every black neighbor is reached in reverse: an unmatched edge can be used directly, and if the edge is matched then the black endpoint already precedes the white endpoint in the reverse search. Hall's bound gives more than N/2 black neighbors. The two reached black sets intersect. Concatenation gives a directed walk, hence a simple augmenting path, of length at most 4t+1. Since η(N/2+1)≤n and (n+1)log(1+n/u) is bounded below by a positive constant for u≤N, the stated shortest path bound follows.

## Consequences and an example

Each augmentation decreases the free count by exactly one. Summing the bound on the path length over k=u,u−1,…,1 and using

```text
Σ_(k=1)^u log(1+n/k) = log binom(n+u,u)
```

proves the edge-flip bound. The symmetric difference with the starting configuration is at most the number of flips. If u=o(n), the usual binomial bound gives log binom(n+u,u)≤u log(e(n+u)/u)=o(n). A change of o(n²) edges changes every fixed positive-area window's normalized directional counts by o(1), which proves the transfer statement.

For comparison, a linear worst-case lower bound already holds with one hole of each color. Pair horizontally in all rows of the diamond. In a longest row of 2n cells, instead pair the consecutive positions (2,3),(4,5),…,(2n−2,2n−1), leaving the two endpoints free. The endpoints have graph distance 2n−1 and the straight segment joining them is alternating. Thus the shortest augmenting path has length 2n−1 in this example. The worst-case path length on the diamond is between linear and O(n log n).

The integer checker verifies the weight support, row and column sums, and canonical-route load bounds through order 8. It verifies the exact cut inequalities on all 4,158 nontrivial black subsets through order 3. The proof uses Motwani's general expansion-to-augmentation approach. Priority for this Aztec specialization is unverified. [Exact checker](./check-propp-aztec-shortest-late-repair.cjs)

[Completion obstruction: every perfect tiling replaces at least an asymptotic quarter of the matched dominoes at the mixed cutoff](./ProppAztecCompletionFlux.md)
