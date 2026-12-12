# One singleton in a regular tournament

**Theorem.** Let \(T\) be any regular tournament on \(r+1\) letters. The tournamented major-index enumerator is unimodal if a distinguished letter \(x\) occurs once and each of the other \(r\) letters occurs twice. Regularity requires \(r\) even; the cases \(r=0,2\) follow from the one-letter polynomial and the [directed-triangle theorem](https://github.com/1337isnot1337/solved-conjectures/issues/1263#issuecomment-7642824779). The argument here handles all \(r\ge4\). It does not assume that the individual terms have the same center.

In the last-occurrence formula of [Bressoud–Goulden, §3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), group by the set \(P\) of ordinary letters whose last occurrence precedes \(x\); write \(p=|P|\) and \(Q\) for the ordinary complement. Write \(O=\{i:x\to i\}\), \(I=\{i:i\to x\}\), and \(e(Q,P)\) for the number of arcs from \(Q\) to \(P\). Let \(Z_U\) enumerate orders of \(U\) by twice their number of backward edges. The group polynomial is
\[
F_P=q^{2e(Q,P)+2|P\cap O|+|Q\cap I|}Z_PZ_Q
  \prod_{j=1}^p[2j-1]_q\prod_{j=p+1}^r[2j]_q.
\]
Indeed, a backward arc contributes the count of its earlier-ending letter; the Gaussian factor for an ordinary letter at ordinary position \(j\) has height one and length \(2j-1\) or \(2j\) according as \(x\) is later or earlier. The Gaussian factor for \(x\) is 1.

The center of \(Z_U\) is \(\binom{|U|}{2}\), by reversal. The ordinary indegree minus ordinary outdegree is \(-1\) on \(O\) and \(+1\) on \(I\), by regularity in the full tournament. Since \(2e(Q,P)-p(r-p)\) is the sum of these imbalances over \(P\), the center of \(F_P\) is
\[
c_P=r^2+\frac{|P\cap O|-|P\cap I|}{2}.
\]
In particular these centers lie in a single interval of width \(r/2\).

Apply the [paired deletion formula](EqualMultiplicityThreeFour.md#the-paired-deletion-formula) separately to \(Z_P\) and \(Z_Q\). At a stage of size \(j\) the shift separation is \(s=2|d^+-d^-|\), while the corresponding interval has length \(L=2j-1\) on the \(P\) side and \(L=2(p+j)\) on the \(Q\) side. In both cases \(s<L\). Use
\[
[L]_q(1+q^s)=[L+s]_q+q^s[L-s]_q
\]
to decompose the resulting polynomial into products of intervals. Both intervals in this decomposition retain the same center, so each product in the \(P\) group retains center \(c_P\). If \(Q\ne\varnothing\), the first deletion from \(Q\) has \(L=2r\). Its degree imbalance is at most \(\min(r-p-1,p+1)\le r/2\): the second bound follows by deleting \(p\) letters from a tournament with ordinary imbalances of absolute value 1. Thus even the shorter interval has length at least \(r\). If \(Q=\varnothing\), the first deletion from \(P\) has \(L-s\ge 2r-3\ge r\). Retain this long interval in each product and combine the remaining intervals into a symmetric unimodal polynomial.

To see why the differing centers do not matter, consider any such translated product \(A(q)=[L]_q R(q)\) centered at \(c\), with symmetric unimodal \(R\) and \(L\ge r\). Monomial shifts may be included in \(R\). Outside the support, extend coefficients by zero. The second difference at \(k\) is
\[
A_{k+1}-2A_k+A_{k-1}=(R_{k+1}-R_k)-(R_{k+1-L}-R_{k-L}).
\]
For \(|k-c|\le L/2\), the first parenthesis is nonpositive and the second nonnegative, since \(R\) is centered at \(c-(L-1)/2\). Thus all these products are concave throughout the entire interval of group centers. Before that interval their first differences are nonnegative and after it nonpositive, by symmetry and unimodality of products of centered intervals. More explicitly an integer \(k\) indexes the comparison between \(k-1\) and \(k\) at midpoint \(k-1/2\); between successive midpoints in the center interval the summed difference cannot increase. Consequently the sign can change from positive to negative at most once. This proves unimodality.

As a check independent of the last-occurrence formula, enumerating all 22,680 words on the five-vertex cyclic tournament by their two-letter major indices gives a unique mode at degree 16, with coefficient 2,508. This check is not needed for the proof. The [unrestricted conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263) and the full irregular one-singleton case remain open here.
