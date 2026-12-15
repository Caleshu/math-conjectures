# An ordinal test with a fixed comparison band

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private note, 15 December 2026, for [Erdős #982](https://www.erdosproblems.com/982). The geometric result below holds for every strictly convex polygon. Its consequence about a necessary density of comparisons in a counterexample uses the separate ordered-density theorem. The comparison result alone does not settle the unrestricted problem.

Let the vertices have boundary indices modulo \(n\), with \(m=n/2\), possibly a half-integer. For a vertex \(p\) let \(\rho(p,x)\) be its unsigned number of boundary steps to \(x\), at most \(m\), and \(d(p,x)\) the Euclidean distance. Define \(b_p\) as in rank-order-20261215.md. That is, it counts the fewest deletions in the cyclic row cut at \(p\) to get a strict rise followed by a strict fall, with no comparison across the split.

## 1. Uniform estimate

Fix a positive integer \(a\). Flag any set of ordered pairs of distinct vertices, with the following property. At a pin \(p\), if both \((p,x),(p,y)\) are unflagged and \(\rho(p,x)\ge\rho(p,y)+a\), then \(d(p,x)>d(p,y)\). The pin itself may also be used as the nearer target without a flag. Denote the number of flagged pairs by \(F\).

Then
\[
                    \boxed{\ \sum_p b_p\le 10an+37F\ }.           \tag{1}
\]
More precisely, delete the row positions where \(\rho(p,x)>m-5a\), and at most \(37F\) additional positions in all. On what remains, **each direction separately** has strictly increasing distances away from its pin. In particular if \(F=0\) the distances out to step \(m-5a\) increase strictly in both directions from every pin.

An example of admissible flags is given by numerical scores at each pin whose strict comparisons imply the corresponding strict distance comparisons. Flag a score if its error relative to the unsigned number of steps is at least \(a/2\). No condition on the ordering of the erroneous scores is necessary.

## 2. Proof by ten comparisons

First delete all flagged pairs and the positions with \(\rho>m-5a\), the latter numbering at most \(10a\) at each pin. For each remaining target \(R\), orient the indices, reversing if needed, so that the pin is \(0\) and \(R\) has index \(r\) with \(m+5a\le r\le n-1\). This range entails \(m\ge5a+1\). Define
\[
  s=a-1,\qquad q=4a,\qquad L=r-a,\qquad
  u=\lfloor(n+r)/2\rfloor+a,\qquad v=\lfloor r/2\rfloor+a.
\]
The index \(u\) can be read modulo \(n\). In the following list, if an ordered pair is a diagonal entry of the distance table, regard it as unflagged.
The next test deletes \(R\) if any of the following ten pairs is flagged.
\[
           (q,L),\ (q,R),\qquad
           (i,j)\quad(i\in\{u,v\},\ j\in\{s,R,L,q\}).              \tag{2}
\]

For each orientation and each fixed test, an observed pair determines the original pin once \(r\) is known. In the first two tests the signed difference of indices determines \(r\) uniquely, since it is linear of slope one on the range of \(r\), read modulo \(n\). In the other eight it takes each value at most twice, since it is a translate of a floor or ceiling of \(\pm r/2\). Thus (2) costs at most \(2(2+8\cdot2)F=36F\) deletions. This gives the count in (1).

Suppose there is still an inversion in the decreasing half in this orientation. In other words there is another retained target \(x\) between \(m\) and \(r\) with
\[
                        d(0,x)\le d(0,R).
\]
By the original unflagged comparison at 0 we must have \(L<x<R\). The same distance inequality holds at \(s\). For \(s=0\) it is given, and for \(s>0\) it even holds strictly by the diagonal inequality on \(0,s,x,R\). The cyclic order \(L,x,R,s,q\) holds since \(0\le s<q<L\). Also \(d(q,L)>d(q,R)\), since the forward steps to \(L,R\) are both at least \(m\) and differ by exactly \(a\).

For the other tests, the unsigned step counts at \(u\) to \(s,R,L,q\) in that order are
\[
 \left\lceil\frac{n-r}2\right\rceil-1,\quad
 \left\lfloor\frac{n-r}2\right\rfloor+a,\quad
 \left\lfloor\frac{n-r}2\right\rfloor+2a,\quad
 \left\lceil\frac{n-r}2\right\rceil+3a.
\]
All lie between 0 and \(m\) by the given range of \(r\). At \(v\) the unsigned step counts to \(q,L,R,s\) in that order are
\[
 \left\lfloor\frac r2\right\rfloor-3a,\quad
 \left\lceil\frac r2\right\rceil-2a,\quad
 \left\lceil\frac r2\right\rceil-a,\quad
 \min\!\left(\left\lfloor\frac r2\right\rfloor+1,\,
                 n-\left\lfloor\frac r2\right\rfloor-1\right).
\]
The last is at least \(\lceil r/2\rceil\), including at the final step of an odd order. All successive gaps in both lists are at least \(a\). By (2) this gives
\[
 d(u,s)<d(u,R)<d(u,L)<d(u,q),\qquad
 d(v,q)<d(v,L)<d(v,R)<d(v,s).                                   \tag{3}
\]

For completeness, place \(L,R\) horizontally from left to right, with \(x\) below the line and \(s,q\) above. The inequality at \(s\) gives \((s-R)\cdot(R-x)<0\) with \(\det(R-x,s-R)>0\). Since the two vectors point upward, \(s-R\) has negative horizontal component. The inequality at \(q\) gives \(q-L\) positive horizontal component. From the squared comparisons in (3), \(u-v\) has positive dot product with \(R-L\) and \(s-R\), and negative dot product with \(q-L\). The first two make both its coordinates positive, contradicting the third. Thus the retained lists have the stated monotonicity in each orientation.

## 3. Counting discordant triples

Let \(B\) count ordered triples \((p,x,y)\) with \(\rho(p,x)>\rho(p,y)\) and \(d(p,x)\le d(p,y)\). This includes ties with different steps. Let \(I_p(x)\) be the number of such comparisons at \(p\) involving \(x\) as either target. At a discordant triple with step gap \(g\) one has
\[
                            I_p(x)+I_p(y)\ge 2g.
\]
The comparison itself contributes twice, and each of the \(2(g-1)\) targets at strictly intermediate steps must give another discordance with at least one of \(x,y\). Hence the flags \(I_p(x)\ge a\) satisfy the hypothesis and number at most \(2B/a\). We have proved the elementary inequality
\[
                 \sum_p b_p\le 10an+74B/a\qquad(a\ge1).
\]

In any failure of the pinned-distance bound, both half-lists of \(\lfloor n/2\rfloor\) targets at every pin have a repeated value. These give distinct discordant triples, so \(B\ge2n\). With \(a=\lceil\sqrt{74B/(10n)}\rceil\) the estimate implies
\[
                           \sum_p b_p<65\sqrt{n B}.
\]
Thus the separate proposed result ordered-density-20261215.md implies \(B>2\cdot10^{-100}n^3\) in any failure. In particular more than \(10^{-100}n^3\) such comparisons must have step gap at least \(5\cdot10^{-101}n\), since smaller positive gaps account for at most \(10^{-100}n^3\) triples by fixing the pin and closer-in-index target. The actual exponents in these numerical consequences have no optimality significance.

The script check_comparison_bands.py checks the test placements, multiplicities and discordance counts and the two-half-list identity of short-singleton-20261215.md. The small-band conclusion for ties of gap at most two in that file uses the separate geometric classification of the first two distance classes.
