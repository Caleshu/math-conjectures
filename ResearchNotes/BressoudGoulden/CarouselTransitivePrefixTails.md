# Carousel tails of order d^(3/2) from transitive prefix blocks

In the singleton carousel on n=2d+1 vertices, put L=d(d+1)/2 and let A(k) count linear orders of backward score k. Define f(x)=x(x−1)/4 on nonnegative integers. Let F(M,j) be the sum of f over the j parts of the balanced integer partition of M into j parts (zeros allowed). Set
G(m) = min_(0≤s≤floor(m/3)) [(s−1)m+s−3 binom(s,2)−1/2+F(m−s+2,s+1)].
Then A(L+r)≤A(L+r+1) whenever 0≤r<G(d)+G(d+1), with the reflected inequality at the other end. This controls at least 2d^(3/2)−O(d) adjacent differences from each end. It does not cover the remaining interval to the known central window.

## Induced carousel subtournaments

In any order of an induced subtournament with m vertices, cut off the shortest prefix inducing a nontransitive tournament and repeat; the final tail is transitive. Suppose there are s cut blocks, whose respective prefix sizes before their last vertex are p_i≥2, and a tail of size t. Fix the vertex sets of the blocks and tail and the last vertex of each cut block. Reordering each of its transitive prefixes leaves every proper prefix transitive and the full block nontransitive, so the rule cuts at the same position. This makes a disjoint partition into classes admitting exactly those independent reorders. The same holds for the free transitive tail.

The vertex at the end of each cut block lies in a directed triangle with two prefix vertices, since a transitive prefix contains no such triangle. It contributes at least one fixed backward edge in its block. Between blocks the score is also fixed. Inside the free parts the inversion enumerators are q-factorials, with centers f(p_i), f(t). Their product is symmetric unimodal: each factor of a q-factorial is an interval polynomial, and symmetric unimodality is preserved by products (decompose each symmetric unimodal sequence into a sum of centered interval sequences).

Choose one directed triangle in each cut block. Every outside vertex has an edge in each direction to the triangle, because a carousel's in-neighborhoods and out-neighborhoods are transitive. If the vertex is outside the entire cut block, it lies before all or after all of the triangle in every order of the class. At least one of those edges thus counts as backward in the fixed inter-block score. Choose one witnessing edge for each such vertex. The choices count Σ_i(m−p_i−1)=(s−1)m+t edges with repetitions. Between a pair of cut blocks a repeat must join their two chosen triangles; there are at most three repeats, one for each vertex of the second triangle in the selection for the first block. Each repeated edge can be chosen only twice in total. The cross-block score is therefore at least (s−1)m+t−3 binom(s,2). Adding the block-end scores and free centers, and using f(t)+t=f(t+2)−1/2, gives at least
(s−1)m+s−3 binom(s,2)−1/2 + Σ_i f(p_i)+f(t+2).
The latter s+1 arguments sum to m−s+2. Discrete convexity gives the stated balanced lower bound, and 3s≤m. The formula includes s=0.

## Put the two halves together

Fix the sets of the first d and last d+1 slots in an order of the full carousel. Regularity gives exactly L backward crossing arcs independent of the sets: total indegree in the first part is d², of which binom(d,2) is internal. The clockwise order attains L. Apply the class decomposition independently in each half. Every resulting class is symmetric unimodal around a center at least L+G(d)+G(d+1), so its first differences are nonnegative for scores j<L+G(d)+G(d+1). Summing both halves' class products proves the theorem, without assuming their centers are equal.

For the asymptotic size, if s≥2√m, then (s−1)m−3 binom(s,2)=(s−1)(m−3s/2)≥(s−1)m/2≥m^(3/2)−m/2. All remaining nonconstant terms are nonnegative there. If s<2√m, Jensen gives F(M,s+1)≥M²/[4(s+1)]−M/4, where M=m−s+2. Since M²≥m²−2ms, the expression is at least (s+1)m+m²/[4(s+1)]−O(m), uniformly in s. The two positive terms sum to at least m^(3/2). Thus G(d)+G(d+1)≥2d^(3/2)−O(d). At d=10 the finite values are G(10)=13 and G(11)=15.5, covering the transitions through r=28.

The transitive-prefix construction was returned by an Astra follow-up in the Proof Swarm and then reviewed separately for the choices, double count, and center comparison. This extends the [exact extreme-tail theorem](CarouselFirstTransition.md) as a sign theorem, not as an exact formula. The [unrestricted major-index conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open.
