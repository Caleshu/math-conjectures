# The two shortest local distances in an equilateral polygon

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. This is a classification under a local multiplicity hypothesis, without a restriction on the length ratio, curvature, arithmetic or initial symmetry. The hypothesis is stronger than failure of the pinned-distance bound.

**Theorem.** In a strictly convex equilateral polygon of order \(n\ge12\), suppose that at each vertex both of its two smallest distinct positive distances, whenever present, occur at least twice. Then the exterior angles have period dividing two. In particular the polygon is regular for odd \(n\), and in all cases some vertex sees at least \(\lfloor n/2\rfloor\) distinct positive distances.

In consequence, an equilateral counterexample at such an order would have a singleton among the first two local classes at some vertex. There is no assertion here excluding that possibility.

Normalize the sides to length 1. Call the positive changes of edge heading the turns \(u_i\), with the turn at vertex \(i\) being from the incoming to the outgoing edge. They are strictly between 0 and \(\pi\) and sum to \(2\pi\). Use cyclically labelled vertices \(v_i\). The span of a chord is its smaller number of boundary steps.

## 1. Inward comparison

For any two vertices \(a,c\) at distance \(d\ge1\) consider the two paths between them. Suppose one path has at least three edges. Denote its first neighbour of \(a\) by \(b\) and its last neighbour before \(c\) by \(e\). In coordinates \(a=(0,0),c=(d,0)\) with this path above their line, write
\[
 b=(\cos\alpha,\sin\alpha),\qquad e=(d-\cos\beta,\sin\beta).
\]
Here \(0<\alpha,\beta<\pi\), and the total turn of the path, excluding its endpoints, is \(\alpha+\beta\). Squaring gives
\[
 |be|^2-d^2
  =4\cos\frac{\alpha+\beta}2
    \left(\cos\frac{\alpha+\beta}2-d\cos\frac{\alpha-\beta}2\right).
\]
The parenthesis is strictly negative. Thus \(|be|<d\) exactly when the interior turns of the path sum to less than \(\pi\). At least one path has this turn bound, since the endpoint turns are positive.

In particular, for any span of at least three we can move the two ends inward along one of the paths and obtain a strictly shorter chord. Its span is no smaller than the original span minus two. The argument only requires a four-point configuration with unit first and last edges, together with the turn bound on the chosen side.

## 2. Removing the shortest diagonals

Every intervertex distance is at least 1. Otherwise let \(d<1\) be the global minimum. The graph of these shortest distances has minimum degree at least two on its support by the first-class condition. No two edges cross, since the diagonals of a convex quadrilateral have larger sum than either pair of opposite sides. It has a simple cycle which must visit its vertices in boundary order. Indeed a chord cutting the other cycle vertices into two nonempty sides would have to be crossed by the path around the rest of that cycle.

Each cycle edge replaces an arc of at least two unit sides with a chord of length less than 1. Each such arc uses more than \(2\pi/3\) turn at its interior vertices. Otherwise projecting its edges on the middle heading gives length at least \(2\cos(\pi/3)=1\). The disjoint arcs consume more than \(2\pi\) in total, a contradiction.

By §1 all unit diagonals now have span two. Their middle vertices have turn \(2\pi/3\) by the formula \(d_2(u)=2\cos(u/2)\) for a two-edge chord. Call these middle vertices exceptional. There are at most two of them. For any two consecutive turns \(u,v\) one has \(u+v<\pi\). To verify this, the three-edge chord has length \(d_3>1\), and
\[
 d_3^2=3+2\{\cos u+\cos v+\cos(u+v)\},\qquad
 d_3^2-1=8\cos(u/2)\cos(v/2)\cos((u+v)/2).                     \tag{1}
\]
Thus both neighbours of each exceptional vertex have turn less than \(\pi/3\). Exceptional vertices cannot have separation two either. Deleting both would make the intervening turn larger than \(2\pi/3\), since replacing the two sides at an exceptional vertex by the unit chord adds \(\pi/3\) to each neighbouring turn. This would make a chord of length less than 1.

Let \(d\) be the second smallest global distance. Such a distance exists by (1). Every vertex incident with an edge of length \(d\) sees it at least twice by the second-class condition, as every vertex has a unit neighbour.

**Claim.** No exceptional vertex can be incident to a chord of length \(d\).

If there is an exceptional vertex, then \(d<\sqrt3\). Indeed a three-edge path with turns \(2\pi/3,v\) where \(0<v<\pi/3\) has length \(2\cos((\pi/3+v)/2)\), strictly between 1 and \(\sqrt3\). At an exceptional endpoint the span-two chords have length greater than \(\sqrt3\) by their small intervening turns. By §1 a chord of length \(d\) and span at least three must have, on some side, a unit chord after moving the endpoints inward. That path must have length three or four in steps, since the other path for the new chord has at least five steps. Four would require an exceptional vertex two steps away, already excluded. Three would involve two internal turns \(u,v\), both nonexceptional and one of them, say \(u\), less than \(\pi/3\). Then \(d_3=d\le d_2(v)\) gives \(\cos u+\cos(u+v)\le-1/2\) by (1), impossible. This proves the claim.

Delete every exceptional vertex. This leaves an equilateral polygon with \(N\ge n-2\ge10\), with every diagonal strictly longer than 1. The graph of its shortest diagonals is precisely the former graph of length \(d\) on its support. Indeed each unit chord between retained vertices is now a side, and all edges of length \(d\) survive.

## 3. A lemma about shortest diagonals

**Lemma.** In any strictly convex equilateral unit polygon of order \(N\ge10\) with all diagonal lengths greater than 1, suppose each vertex incident to a shortest diagonal is incident to at least two. Then every shortest diagonal has span two, and the maximum turn \(U\) is attained on a whole orbit of the index step 2.

Write \(d\) for the shortest diagonal length in this lemma. By §1 every such chord has span two or three, since on one side the inward move must produce a unit side. A two-step occurrence has middle turn \(U\). In a three-step occurrence with turns \(u,v\), compare \(d_3\) with \(d_2(u),d_2(v)\). As above
\[
  \cos u+\cos(u+v)\le-1/2,\qquad
  \cos v+\cos(u+v)\le-1/2 .
\]
Since \(u+v<\pi\) by (1), both turns exceed \(\pi/3\). Mark turns strictly larger than \(\pi/3\), so there are at most five marks. In the presence of any three-step occurrence every shortest diagonal has only marked interior vertices on its short path.

There cannot be four consecutive marks. To prove this take the five successive oriented side vectors with those intervening turns. The wrap gap from the last heading back to the first is \(g>0\). If \(g<\pi/3\), project on the bisector of this gap. The \(N-5\) other sides and the first and last selected sides each contribute at least \(\cos(g/2)\), and the three remaining sides at least \(-1\) each. The sum is strictly positive, contradicting closure. If \(g\ge\pi/3\), place arcs of length \(\pi/3\) centred on the five unit directions on the unit circle. Their interiors are pairwise disjoint. The integral of \((\cos t,\sin t)\) over any one of them is exactly its central unit vector. Thus the sum of the five vectors has norm at most 1, since it is minus the integral over the uncovered part of total length \(\pi/3\). For this last bound project on the direction of the integral. The integral of a cosine over a set of length \(\pi/3\) is largest on the interval of that length centred at its maximum, where the value is 1. This contradicts the diagonal bound.

Suppose a three-step occurrence exists. There are adjacent marks and consequently two consecutive unmarked vertices since \(N\ge10\). Cut the cyclic list between the latter. No shortest diagonal has its short path through the cut, since at least one internal vertex would be unmarked. Name the first endpoint of any shortest diagonal in this linear list 0 and number the rest consecutively. Minimum degree two forces the edges \(02,03\). Vertex 2 needs a further neighbour, so 3 is marked as well as 1 and 2. Thus 4 cannot be marked. Vertex 3 needs a further neighbour, necessarily 1. Vertex 1 now needs the edge \(14\), and vertex 2 needs \(24\). These assertions use only that lengths in steps are two or three and every internal vertex is marked. An index beyond the list would already give a contradiction.

Thus \(1,2,3\) all have turn \(U\), and \(d_3(U,U)=d_2(U)\). From (1) and \(2U<\pi\) this implies
\[
                4\cos^2 U+2\cos U-1=0,\qquad U=2\pi/5 .
\]
The four edges from 0 to 4 are therefore consecutive sides of a regular pentagon. Their chord has length 1, impossible.

Only two-step chords remain. Their graph is a nonempty subgraph of the union of cycles of step 2, with minimum degree two on its support. It includes a whole cycle. Shifting its indices by one shows that a whole orbit consists of maximum turns, as required.

## 4. Completion of the classification

Apply the lemma to the reduced polygon of §2. If any exceptional point was removed, its two neighbours have new turns strictly larger than \(\pi/3\) and are adjacent to each other. At least half the turns are maximum by the lemma, impossible for \(N\ge12\) since the maximum then exceeds \(\pi/3\). For \(N=11\) the orbit covers every vertex. For \(N=10\) there were exactly two removals and the two pairs of affected neighbours are disjoint, each with one vertex outside the given orbit. Thus at least seven turns exceed \(\pi/3\), again impossible.

We are back to the original \(n\)-gon, with no unit diagonals. For odd \(n\) every turn is maximum, so the polygon is regular. For even \(n\), at least one entire parity consists of maximum turns \(U\), whence \(U<4\pi/n\le\pi/3\).

Every chord of span at least three has length greater than 2. Indeed a shortest such chord must have span three or four by §1. The three-step case follows from (1) and \(u,v<\pi/3\). For any four successive edges write \(t_1,t_2,t_3\) for their three internal turns. Pair the first two edges and the last two. Each pair sums to a vector of length greater than \(\sqrt3\), and the angle between these two vectors is
\[
  B=t_2+(t_1+t_3)/2\le\min(2U,\pi-3U/2)\le4\pi/7 .
\]
In fact at least \(n/2-2\ge4\) of the turns \(U\) lie outside the triple, so \(t_1+t_2+t_3\le2\pi-4U\), giving the second bound in the minimum. Projecting on the bisector of the angle \(B\) gives length greater than \(2\sqrt3\cos(2\pi/7)>2\). For the numerical inequality use \(\cos(2\pi/7)>\sin(\pi/5)\) and \(\sin^2(\pi/5)=(5-\sqrt5)/8>1/3\).

At each vertex the two span-two distances, both strictly less than 2, must therefore coincide by the local second-class assumption. Since \(d_2(t)\) is strictly decreasing, \(u_{i-1}=u_{i+1}\) at every index. This proves the classification.

## 5. Pinned distances in the alternating model

For completeness the conclusion in this model has a direct proof. The regular case follows by strict increase of chord lengths out to a half-turn. Write \(n=2m\) and \(\theta=\pi/m\). For alternating turns, shifting by two vertices is a rotation through \(2\theta\), since all side vectors transform by that rotation. Its centre \(O\) is interior by either regular orbit. Consecutive rays from \(O\) are spaced by \(\theta\), since each intermediate vertex is equidistant from its two neighbours and on the angular arc between them.

Let the two radii be 1 and \(s\le1\), after scaling. Strict convexity requires \(s>c=\cos\theta\) from the chord across a shorter radius. If \(m\) is even, opposite largest-radius vertices are antipodes. Every other vertex lies in their closed diameter disk. Along either chain joining them distances from the starting point strictly increase. At any intervening point the angle subtended by the two endpoints is at least a right angle. Replacing the final endpoint by any earlier point beyond the intervening point only increases this angle, and the claim follows from the cosine rule.

If \(m\) is odd start from a smaller-radius point. The squared distance at step \(k\) up to \(m\) is
\[
         s^2+r_k^2-2s r_k\cos(k\theta),\qquad
         r_k=s\ (k\ {\rm even}),\quad r_k=1\ (k\ {\rm odd}).
\]
Each increase from even to odd is strict by increasing angle and nondecreasing radius. For an odd step \(k<m\) one has \(\theta\le t=k\theta\le\pi-2\theta\). The minimum of
\[
               g(t)=\cos t-s\cos(t+\theta)
\]
is at \(t=\pi-2\theta\). In fact the expansion \((1-sc)\cos t+s\sin\theta\sin t\) has positive coefficients so there is no interior minimum, and \(g(\theta)-g(\pi-2\theta)=(1-s)(c+\cos(2\theta))\ge0\). The next squared-distance change is at least
\[
                 s^2-1+2s(sc-\cos(2\theta)).
\]
This is increasing for \(s\ge c\), with value \((1-c^2)(2c-1)>0\) at \(s=c\). The first \(m\) distances in this direction are again strictly increasing.

## 6. Verification and limitation

The argument is analytic. The auxiliary check_short_levels.py tests the identities, the finite combinatorics of the three-step case and exact examples. It is not used as an order cutoff or as a formal verification of the proof.

A counterexample may have many singleton nearest or second-nearest distances. The theorem gives no inequality controlling those singletons by its longer distance classes. Its use of equal sides includes the exact inward comparison, which does not follow from convexity alone.
