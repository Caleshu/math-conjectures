# An elementary quantitative replacement for the rich-motion step

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This replaces §2 of free_targets.md. It gives a finite implication for arbitrary strictly convex configurations and uses no noncommutative approximate group theorem.

**Proposition.** Let \(P\) consist of \(n\) vertices of a strictly convex polygon, \(A\subseteq P\), and \(0<c\le1\). Suppose at least \(cn\) distinct plane isometries carry at least \(cn\) points of \(A\) into \(P\). If \(n\ge 2^{75}c^{-53}\), then some circle contains at least
\[
 2^{-281} c^{198} n
\]
points of \(A\). No effort is made to optimise these constants.

## 1. A restricted product set

As in free_targets.md, at most \(64t^{-3}n\) isometries take at least \(tn\) points of \(P\) into \(P\), when \(tn\ge2\). Choose consecutive matches in the induced cyclic orders. At least \(tn/2\) of them have both gaps at most \(4/t\), since the sums of the gaps are at most \(n\) on either side. At most \(n(4/t)\) ordered pairs of a given cyclic orientation are available in each polygon. For each orientation of the isometry the two ordered matches specify at most one isometry with that orientation. This gives the claimed bound, even allowing a factor of two slack.

A prescribed nonzero vector occurs at most twice as a directed difference of vertices. With the vector horizontal, its endpoints have to be the endpoints of a horizontal slice. Three slices of the same width would force equality in the concavity inequality for the width at the middle slice. Both the left and right endpoints would have to interpolate affinely, contrary to strict convexity. Thus for a fixed linear part, images of \(P\) under distinct isometries meet pairwise in at most two vertices. If \(r\) maps of that linear part each give at least \(cn\) matches, Cauchy–Schwarz yields
\[
 (rcn)^2\le n(rn+2r^2),\qquad r\le2/c^2
\]
for \(n\ge4/c^2\).

Take one orientation of the maps in the proposition, composing on the left with a fixed reflection if needed. We obtain direct isometries mapping into the same polygon \(P'\) (original or reflected). Retain one per linear part. Write \(G\) for a retained set of size \(g\ge c^3n/4\), with distinct rotational parts.

Join \(x,y\) in two copies of \(G\) if \(x(A),y(A)\) share at least \(\delta n\) points of \(P'\), where \(\delta=c^2/2\). The graph has at least \(\delta g^2\) edges by Cauchy–Schwarz over the image points, since the sum of all the intersections is at least \(c^2g^2 n\). Every edge product \(x^{-1}y\) belongs to a set \(H\) of size at most \(64\delta^{-3}n\) by the first count with \(t=\delta\).

## 2. Four-edge paths

Put \(\sigma=\delta^2/128\). Call an ordered pair of left vertices bad if they have fewer than \(\sigma g\) common right neighbours. For the neighbourhood \(D\) of a uniform right vertex, \(\mathbb E|D|\ge\delta g\), while the expected number of bad ordered pairs in \(D\) is at most \(\sigma g^2\). Thus we can choose \(D\) with
\[
 |D|-\frac{32}{\delta g}\#\{\text{bad ordered pairs in }D\}\ \ge\ 3\delta g/4.
\]
In particular \(|D|\ge\delta g/2\) and the bad count is at most \(|D|^2/16\). Remove vertices with more than \(|D|/4\) bad partners there. A set \(G'\) of size \(s\ge\delta g/4\) remains. Any two \(x,x'\in G'\) have at least \(|D|/2\) possible middle vertices in \(D\) making both successive pairs good. Thus there are at least \(\delta\sigma^2g^3/4\) four-edge walks between \(x,x'\) through right, left and right vertices.

Each walk writes \(x^{-1}x'=h_1h_2^{-1}h_3h_4^{-1}\) with \(h_j\in H\). For fixed \(x\) the four edge products determine the walk, so distinct walks give different quadruples. For different values of \(x^{-1}x'\) the quadruple sets are disjoint. Hence
\[
 |H'|:=|(G')^{-1}G'|
 \le\frac{4|H|^4}{\delta\sigma^2 g^3}\le K s,
 \qquad
 K=16\left(\frac{256}{c^3\delta^3}\right)^4
       \frac1{\delta^2\sigma^2}=2^{68}c^{-48}.
\]

## 3. Conjugate rotations

For \(k\in H'\), set \(r(k)=|\{x\in G':xk\in G'\}|\). The number of triples \(x,y,k\) with \(x,y,xk,yk\in G'\) is
\[
 \sum_k r(k)^2\ge s^3/K.
\]
The cases \(x=y\) number \(s^2\). For a fixed rotational part of \(x^{-1}y\), at most \(s\) pairs \(x,y\) are possible by distinctness of the rotational parts in \(G'\). For each such pair at most \(s\) choices of \(k\) work. At most \(s/(4K)\) rotational parts occur more than \(4K^2\) times in \(H'\). Discard their triples as well. Since \(s\ge c^5n/32\ge4K\), at least \(s^3/(2K)\) triples remain.

For each such triple, write
\[
 l=x^{-1}y,\qquad l'=(xk)^{-1}(yk)=k^{-1}lk.
\]
These are nonidentity rotations with the same rotational part, and both belong to \(H'\). There are at most \(4K^3s\) possible pairs \(l,l'\). Fix one that occurs at least \(s^2/(8K^4)\) times and denote the respective fixed centres by \(O,O'\). Then \(k(O')=O\), and
\[
 x(O)=(xk)(O').
\]
Here the retained triples give distinct ordered pairs \(x,xk\), since \(l\) specifies \(y=xl\) and \(x,xk\) specify \(k\). By fixing \(xk\) we obtain at least \(s/(8K^4)\) different \(x\in G'\) sending \(O\) to one common point \(Z\).

Each such isometry gives at least \(cn-1\) matches with images other than \(Z\) in \(P'\). For one fixed image point different from \(Z\) its sources lie on a single circle about \(O\). Each source with that image determines at most one direct isometry sending \(O\) to \(Z\). Some such circle therefore contains at least
\[
 \frac{s(cn-1)}{8K^4 n}\ge \frac{c^6n}{512K^4}
 =2^{-281}c^{198}n
\]
points of \(A\), proving the proposition. \(\square\)

In particular, a sequence of sets \(A\) with \(o(n)\) points on every circle uniformly admits only \(o(n)\) isometries carrying a fixed positive fraction of \(n\) from \(A\) into \(P\). This is the only use of the earlier rich-motion step.
