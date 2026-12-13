# Gluing planar unit-distance configurations and the multiplicity question of Erdős

Research draft · 12 December 2026 (New York)

For a finite planar set \(P\) let \(e(P)\) count its unordered pairs at
distance one. Write \(u(n)=\max_{|P|=n} e(P)\) and let \(C(n)\) count
the maximizing point sets up to isometries, including reflections.
Erdős asked whether \(C(n)\) tends to infinity and whether it always
exceeds one for \(n>3\) [1]. The latter fails at four. Five unit
distances are obtained by two equilateral triangles with a common edge,
six are impossible, and the two distinct intersections of the unit
circles at the common edge fix the configuration.

The following argument proves a uniform multiplicity bound at a
specified edge count. It leaves the full limit question open. The
record argument in Section 4 identifies an infinite set of orders
on which the edge threshold falls strictly short.

## 1. The gluing theorem

There are absolute constants \(c>0\) and \(m_0\) with the following
property. For \(m\ge m_0\) and \(1\le s\le m\), there are at least
\[
                c\left(\frac{u(m)}{m}\right)^3
\]
incongruent \((m+s)\)-point sets, each determining at least
\[
                u(m)+u(s+1)+1                                      \tag{1}
\]
unit distances. In particular, if equality holds in the bound
\(u(m+s)\ge u(m)+u(s+1)+1\), the multiplicity conclusion holds for
the maximizers themselves. It suffices for any one split to give equality.

An important special case is
\[
 u(n)-u(n-1)=2 \quad\Longrightarrow\quad
 C(n)\ge c\left(\frac{u(n-1)}{n-1}\right)^3                         \tag{2}
\]
for all large \(n\). More generally, if \(n=m+s\), \(1\le s\le m\),
and some maximizing set contains an \(m\)-point subset losing at most
\(u(s+1)+1\) edges upon deleting its complement, then the same lower
bound \(c(u(m)/m)^3\) holds for \(C(n)\). Indeed, the subset has at most
\(u(m)\) edges, forcing equality in (1).

Even the elementary subset sums of \(k\) rationally independent unit
vectors give \(u(2^k)\ge k2^{k-1}\), so \(u(m)/m\to\infty\).
Independence here means linear independence over the rational numbers
and can be achieved successively by avoiding countable spans.
A stronger quantitative version follows from Lee, Pohoata and Zhu [2,
Theorem 2]. Take the entire constructed set and scale a most frequent
distance to one to obtain \(u(m)\gg m^{1+\delta}\) for some absolute
\(\delta>0\) and every sufficiently large \(m\). Thus our multiplicity
bound is \(\gg n^{3\delta}\) at all the indicated orders.

## 2. A supply of exterior intersection points

We use the point–unit-circle incidence bound
\[
 I(M,R)\ll M^{2/3}R^{2/3}+M+R                                      \tag{3}
\]
for \(M\) points and \(R\) distinct unit circles. To recall a proof,
draw a path along each circle through its incident points in cyclic
order, omitting the closing arc. The resulting graph has at least
\(I-R\) edges and multiplicity at most two since two distinct points
lie on at most two common unit circles. Retaining one copy per edge
gives a simple graph with at least \((I-R)/2\) edges and crossing
number \(O(R^2)\). Two distinct circles meet at most twice, and
multiple intersections can be perturbed using at most one crossing
per pair of arcs at each intersection. The crossing lemma gives (3).
For completeness, a simple graph with \(E\ge4M\) edges on \(M\)
vertices has crossing number at least \(E^3/(64M^2)\). Use a
crossing-minimal drawing with no adjacent crossings, keep vertices
independently with probability \(p=4M/E\), and apply the planar
edge bound after deleting an edge from each surviving crossing.
This yields \(p^2 E\le3pM+p^4\,\mathrm{cr}\).

**Local claim.** If \(Y\) consists of \(M\) distinct points in a unit
square, the set \(Z\) of all intersections of pairs of distinct unit
circles centered at \(Y\) has size \(\gg M^2\) for \(M\ge2\).

Every pair of points of \(Y\) has distance less than two, hence
determines two distinct centers \(x,y\in Z\). Conversely, that pair
of centers determines the original pair of points uniquely. For
\(z\in Z\) put \(h_z=|Y\cap S(z,1)|\), where \(S(z,1)\) is the unit
circle about \(z\), and put \(R=|Z|\). The number of pairs of \(Y\)
accounted for at \(z\) is \(\binom{h_z}{2}\le R-1\), by uniqueness of
the other center. Consequently
\[
 M(M-1)=\sum_{z\in Z}\binom{h_z}{2}
             \le\sum_{z\in Z}\min(h_z^2,R).
\]
From (3), for every sufficiently large \(t\),
\[
 \#\{z:h_z\ge t\}\ll M^2/t^3+M/t .
\]
Sum dyadically for \(h_z\ge T\), where \(T\) is a fixed large constant.
Up to \(\sqrt R\) the dyadic contributions are \(O(M^2/t+Mt)\).
Above this point use the cap \(R\) and the bound at \(\sqrt R\).
The elementary injection of pairs already gives \(R\ge M\), so we
can assume \(\sqrt R\ge T\) for this estimate. Including the smaller
values of \(h_z\) yields
\[
 M(M-1)\ll T^2R+M^2/T+M\sqrt R .
\]
First choose \(T\) sufficiently large, then take \(M\) large. This
forces \(R\gg M^2\), and a change in the constant covers bounded \(M\).

**Global claim.** If \(|A|=m\), \(e(A)=md\), and \(d\) is sufficiently
large, there are \(\gg md^3\) distinct points \(x\notin A\) at unit
distance from at least two points of \(A\).

Tile the plane by half-open unit squares of occupancies \(M_i\).
Use (3) on each square together with its bounded number of neighboring
squares within unit distance. Bounded overlap gives
\[
 md\ll\sum_i M_i^{4/3}
 \le m^{2/3}\left(\sum_i M_i^2\right)^{1/3}
\]
by Hölder. Thus \(\sum_i M_i^2\gg md^3\).
Apply the local claim inside every square of occupancy at least two.
A point belongs to a bounded number of the resulting center sets,
because each relevant square is within distance one of it. Subtract
the contribution of singletons and discard the at most \(m\) points
of \(A\). This proves the global claim.

## 3. Proof of the gluing theorem

Take maximizing sets \(A,T\) of sizes \(m,s+1\), and put \(d=u(m)/m\).
Choose a minimum-degree vertex \(b\) in the unit-distance graph of
\(T\). Then \(\deg_T b=O(d)\) uniformly in \(s\). For \(s+1\le m\),
take \(\lfloor m/(s+1)\rfloor\) disjoint copies of \(T\) to see
\(u(s+1)/(s+1)\le 2d\). For \(s=m\), delete a minimum-degree vertex
from \(T\) to get \((1-2/(m+1))u(m+1)\le u(m)\).

Choose a unit neighbor \(a\) of \(b\) different from the centroid of
\(T\). This is possible for a two-point set. For larger \(T\) its
minimum degree is at least two. Indeed any finite set containing a
unit edge admits an exterior equilateral completion of some unit edge.
Otherwise, from an edge and both its equilateral completions, repeating
reflection across the sides of the resulting unit triangles would
generate the entire triangular lattice. Hence \(u(j+1)\ge u(j)+2\)
for \(j\ge2\), and deletion proves the asserted minimum degree.
Normalize \(T\) in the complex plane by \(a=0,\ b=1\).

For each of the \(\gg md^3\) exterior points \(x\) in the global claim
select distinct unit neighbors \(p,q\in A\), taking \(p\) different
from the centroid of \(A\). Place a congruent copy
\[
                 T_x=p+(x-p)T .
\]
This sends \(a\) to \(p\) and \(b\) to \(x\).
Discard choices for which \(q\in T_x\). Each discarded choice satisfies
\(|p-q|=|a-t|\) for some neighbor \(t\ne a\) of \(b\) in \(T\).
For each positive distance, there are at most \(2u(m)\) ordered
pairs at that distance in \(A\), by rescaling. Given \(p,q\) there
are at most two possible \(x\). Thus the number discarded is
\(O(u(m)\deg_T b)=O(md^2)=o(md^3)\).

For any remaining choice put \(J=A\cap T_x,\ j=|J|\ge1\).
The unit pair \(qx\) belongs to neither individual set, since
\(q\notin T_x\) and \(x\notin A\). Hence
\[
 e(A\cup T_x)\ge u(m)+u(s+1)-e(J)+1 .
\]
If \(j\ge2\), attach a maximizing \(j\)-point set to the union by
identifying just one vertex and rotating the new set about it.
All but finitely many angles avoid further collisions. This gives
exactly \(m+s\) points and recovers at least \(u(j)\ge e(J)\) edges.
In fact it gives continuum many congruence classes. A distance
between a moving point and a fixed point off the pivot takes continuum
many values, whereas each congruence class has a finite distance set.

It remains to consider the case \(j=1\) for every retained choice.
Let \(\mu\) be the centroid of \(A\) and \(\beta\) the centroid of
\(T\setminus\{0\}\), so \(\beta\ne0\) by our choice of \(a\).
For the union of \(A\) with \(p+(x-p)(T\setminus\{0\})\), the sum of
squared pairwise distances equals a term independent of \(p,x\) plus
\[
                     ms\,|p-\mu+(x-p)\beta|^2 .
\]
This follows by expanding the cross sum around the two centroids.
For each fixed \(p\ne\mu\) the expression assumes a prescribed value
at most twice as \(x-p\) ranges over the unit circle. Indeed, the
nonconstant term is a nonzero real linear functional on the circle.
A congruence class therefore accounts for at most \(2m\) retained
choices. Dividing \(\gg md^3\) by \(2m\) proves the theorem.

## 4. Why this cannot settle the limit on its own

Take any \(0<\eta<\delta\) with \(\delta\) from [2].
Put \(a_k=u(k+1)\). The ratios \(a_k/k^{1+\eta}\) are unbounded.
At each strict new record \(k\), for every \(1\le i<k\),
\[
 a_k-a_i-a_{k-i}\ \ge\
 a_k\left[1-(i/k)^{1+\eta}-(1-i/k)^{1+\eta}\right]
 \ \ge\ (1-2^{-\eta})\,\frac{a_k}{k}\min(i,k-i).
\]
For the last inequality, set \(t=\min(i,k-i)/k\le1/2\) and use
\((1-t)^{1+\eta}\le1-t\) and \(t^{1+\eta}\le 2^{-\eta}t\).
Thus at infinitely many \(n=k+1\) the gap between \(u(n)\) and
**every** threshold (1) tends to infinity.

These hard orders have a structural feature. For a maximizing
\(n\)-point set and any nonempty subset of size \(s\le n/2\), the
number of edges to its complement is at least
\[
  u(n)\left[1-\left(\frac{s-1}{n-1}\right)^{1+\eta}
              -\left(\frac{n-s-1}{n-1}\right)^{1+\eta}\right]
 \ \ge\ (1-2^{-\eta})\,\frac{s}{n-1}\,u(n).
\]
The first inequality uses the record bound on each induced subgraph
and \(u(1)=0\). For the second, bound the second power by
\(1-s/(n-1)\) and the first by \(2^{-\eta}(s-1)/(n-1)\).
In particular, at these orders even isolating a single point costs a
number of edges growing as a positive power of \(n\). A method requiring
only a small number of cut edges misses these orders.

## References

1. P. Erdős, [Some Unsolved Problems, p. 5](https://assets.cambridge.org/97805216/07667/excerpt/9780521607667_excerpt.pdf#page=5), 1997. See also [Erdős Problem 668](https://www.erdosproblems.com/668).
2. S. Lee, C. Pohoata, D. G. Zhu, [The Minkowski grid has robustly many repeated distances, Theorem 2](https://arxiv.org/pdf/2607.05374#page=2), 2026.
