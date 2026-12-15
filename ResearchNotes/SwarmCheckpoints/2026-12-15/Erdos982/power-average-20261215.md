# A quantitative reduction for the Fishburn sum and a positive fraction of good vertices

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft, 15 December 2026. This replaces the segment and limiting arguments of average-20261215.md, using the new estimates moving-centres-20261215.md and ten-centres-20261215.md. The main additional counting inequality appears in §2. The algebraic, incidence and motion dependencies are substantial and remain subject to independent mathematical review. No claim of publication or of an all-orders solution is intended.

## 1. Proposed consequences

Let \(P\) be the vertices of a strictly convex \(n\)-gon, let \(D_P(p)\) count the distinct positive distances from \(p\) to the other vertices and put \(T(P)=\sum_p D_P(p)\). For
\[
 n\ge 2^{10^{40}},\qquad \sigma=2^{-6008},
\]
we propose the following statements.

* \(T(P)\ge\binom n2\), hence \(\max_p D_P(p)\ge\lfloor n/2\rfloor\).
* If \(T(P)\le(1/2+\sigma)n^2\), then for some regular or alternating-radius model \(Q\) of order \(q\), with \(d=|P\triangle Q|\), one has
\[
 T(P)-\binom n2\ \ge\ 0.248\,n d .
\]
* Equality in the first inequality occurs exactly for regular odd polygons and the two parity-specific alternating models of average-grid-20261215.md, §2. The equality cases for the maximum are given in maximum-stability-20261215.md, §3.
* Unless \(P\) is a regular odd polygon, at least \(2\sigma n\) vertices have \(D_P(p)>(n-1)/2\). Thus the odd-order conclusion is stronger than the usual Erdős target for nonregular polygons in this large-order range.

The hypotheses on \(n\) are essential to this proof. The remaining interval cannot feasibly be checked by enumeration. The second assertion is a stability estimate under a hypothesis on the sum alone.

## 2. A counting inequality

For finite subsets \(Z\subseteq R\) of a polygon write \(T(R,Z)\) for the sum over pins \(p\in R\) of the numbers of different positive distances to \(Z\). Write \(r=|R|,\ z=|Z|\). Let \(I\) be the number of unordered equidistant pairs of targets in \(Z\) counted with their pins in \(R\). Let \(S\) be the number of incidences among these lists which are singleton classes. Suppose for some \(0\le f\le1/4\) and nonnegative errors \(E_1,E_2\) that
\[
 S\ge (1/2-f)z^2-E_1,\qquad
 I\le (1-2f)z^2+E_2.                                        \tag{1}
\]
Then
\[
 T(R,Z)\ge rz/2+rz/96-E_1-2E_2-z.                           \tag{2}
\]

For a proof take \(z>0\). After keeping \(S\) singletons, Cauchy–Schwarz on the other class sizes gives, with \(h=z(r-1)\),
\[
 T(R,Z)\ge G(S,h,I),\qquad
 G(S,h,I)=S+\frac{(h-S)^2}{h-S+2I}.
\]
Use the continuous interpretation at \(h=S,\ I=0\). For \(0\le S\le h,\ I\ge0\), this function is nondecreasing in each of \(S,h\) with both partial derivatives at most one, and nonincreasing in \(I\) with absolute derivative at most two. First replace \(h\) by \(zr\), at a cost at most \(z\). The substitutions of (1) now cost at most \(E_1+2E_2\) using these monotonicities.

Put \(t=(r-z)/z,\ s=1/2-f,\ u=1-2f\). The resulting \(G/z^2\) exceeds \((1+t)/2\) by
\[
 \frac{t^2-t/2+1/2+f(5t-3)+8f^2}{2(1+t-s+2u)}.
\]
The numerator is at least \(t^2-t/2+7/32\), since \(8f^2-3f\ge-9/32\), and this is at least \((1+t)^2/16\) by completing the square. The denominator is at most \(6(1+t)\). This proves (2).

## 3. Separating the large circles

Use \(L=2^{300},\lambda=1/L,\theta=L^{-20},\sigma=\theta/256,\epsilon=\sigma/2\) and the three-stage partition in power-stability-20261215.md, §§2–4. Its prerequisites and exact dependencies are listed there, including the three-curve and four-direction arguments. In addition we use moving-centres-20261215.md and ten-centres-20261215.md with the same parameters. In the notation of the partition,
\[
 R=P\setminus E=A\sqcup Y,\qquad
 |E|\le\sigma n,\qquad Y=N_0\sqcup C_0\sqcup C_1 .
\]
The set \(A\) is sparse at level \(D_0\). Write \(B=N_0\). Split the circular layers of \(Y\) into those with at least \(L^{-100}n\) vertices, with union \(C\), and the rest, with union \(H\). Write
\[
 Z=A\sqcup B\sqcup H=R\setminus C,\qquad
 b=|B|,\ c=|C|,\ h_0=|H|,\ z=|Z|,\ r=|R|.
\]

We record the applicable incidence estimates. All errors below refer to the full original \(n\).

1. The triples with a pin in \(R\) and two distinct equidistant targets in \(Y\) number at most \(4\sigma n^2\), **after excluding** targets on the same assigned circular layer and the case of a circular pin in \(C\cup H\) with both targets in \(B\). For pins in \(A\) this is power-stability-20261215.md, §4, and for the other pins this is the three-curve bound. Unordered pairs suffice throughout.
2. Pairs of targets on the same small circular layer give at most \(\sum_{H_i\subset H}|H_i|^2\le L^{-100}n^2<\sigma n^2\) triples over all pins, by the perpendicular bisector quota. Combining this with 1 gives a bound \(5\sigma n^2\) after excluding just same large layers and the circular-pin exception. In particular this bound covers **all** triples with two targets in \(B\cup H\) at least one of which is in \(H\).
3. A class containing a target in \(C\) and another in \(A\) has an incidence with that \(C\)-target covered by ten-centres-20261215.md, §3, assertion 2. There are at most \(L^{100}\) large circles. Thus the number of such classes is below \(\sigma n^2\). Combining with 1 gives
\[
 T(R,R)\ge T(R,C)+T(R,Z)-5\sigma n^2.                       \tag{3}
\]
4. Any repeated incidence with target in \(A\), apart from \(\sigma n^2\) exceptions, has \(|(x-p)\cdot\tau_x|<\epsilon|x-p|\) by moving-centres-20261215.md. For an incidence with target \(x\notin A\) tied to a target in \(A\), the same assertion holds with another \(\sigma n^2\) exceptions by ten-centres-20261215.md, §3, assertion 1.

For a large layer \(C_i\) with centre \(o_i\), let \(m_i(p)\) count its points whose reflection in the line \(po_i\) is absent in that layer. Centre pins were omitted. Its separate list contributes at least \((|C_i|+m_i(p))/2\), less one if \(p\in C_i\) to remove zero. Indeed equal-distance pairs on a circle are reflected, and a fixed point of reflection, if present, only helps. By estimate 1 the loss in merging the large layers is at most \(4\sigma n^2\). Consequently
\[
 T(R,C)\ge rc/2-c+\frac12\sum_{p\in R,i}m_i(p)-4\sigma n^2. \tag{4}
\]

## 4. Singleton incidences and the cost of the circular-pin exception

Apply §2 to the lists from \(R\) to \(Z\). We show that for \(z>0\) the hypotheses hold with
\[
 f=bh_0/z^2\le1/4,\qquad E_1=20\sigma n^2,\qquad E_2=5\sigma n^2.
\]

Use only the ordered pairs of distinct points inside \(Z\) for the singleton count. If \(|(x-p)\cdot\tau_x|<\epsilon|x-p|\), the unit chord from \(p\) to \(x\) lies within \(2\epsilon\) of the outward normal \(\nu_x\), by the supporting half-plane. One such direction on an unordered pair gives \(1-\nu_p\cdot\nu_x\ge1-2\epsilon\), and two give at least \(2-4\epsilon\). Summing over all these pairs gives at most \(z^2/2\) for the weight sum, since it equals \((z^2-|\sum\nu_x|^2)/2\). Thus at least
\[
 z(z-1)-z^2/(2(1-2\epsilon))
\]
ordered incidences meet the complementary angular threshold.

By §3, estimate 4, those with any tie involving \(A\) cost at most \(2\sigma n^2\) exceptions. Estimates 1–2 handle the others at a cost of at most \(10\sigma n^2\) incidences, since each unordered pair accounts for at most two incidences. Here the pin is in \(Z\), and ties are required only among targets in \(Z\). The sole uncovered case is a pin in \(H\) with both targets in \(B\). Discard all \(h_0 b\) incidences from \(H\) to \(B\). This gives the claimed singleton lower bound, including the diagonal and angular errors.

Crucially the loss \(bh_0\) is compensated in the **pair count**, without any angular assumption on the exceptional incidences. At all pins in \(R\), pairs with both targets in \(B\cup H\) and one in \(H\) cost at most \(5\sigma n^2\). Every other unordered target pair can be counted at most twice. Hence
\[
 I\le z(z-1)-2bh_0-h_0(h_0-1)+5\sigma n^2
    \le (1-2f)z^2+5\sigma n^2 .
\]
This proves (1). Combining (2) with (3)–(4), and using \(n\ge1/\sigma\), gives
\[
 T(P)\ge n^2/2+\frac{rz}{96}
          +\frac12\sum_{p\in R,i}m_i(p)-42\sigma n^2.        \tag{5}
\]
Indeed the incidence errors before replacing \(r^2/2\) by \(n^2/2\) sum to at most \(39\sigma n^2\), and \(-c-z=-r\ge-\sigma n^2\). The same (5) is immediate when \(z=0\) by (4).

## 5. Exact comparison and equality

Suppose \(T(P)\le(1/2+\sigma)n^2\). Equation (5) implies \(z\le5000\sigma n\) and \(\sum_{p\in R,i}m_i(p)\le86\sigma n^2\). Thus \(c\ge(1-4\lambda)n\) and the sum restricted to \(p\in C\) is at most \(5\lambda n^2\). This is exactly the input for the finite circular orbit extraction and centre comparison in effective-20261215.md, §§4,7, with \(\ell=2^{-15}\). It gives a regular or alternating-radius model \(Q\), \(q\ge10^7,\ d=|P\triangle Q|\le7\ell^2 n\le10^{-6}q\).

For clarity, the sum comparison can be sharpened. Put \(a=|Q\setminus P|,\ g=|P\setminus Q|\). By the full-model count and the collision bound of maximum-stability-20261215.md, the retained model pins contribute at least
\[
 \binom q2-aq/2-a^2+g(q-a-336(a+1))-g(g-1).
\]
The collision calculation there applies to all retained pins, regardless of which attain the maximum. Each new pin sees at least \(q/4-a/2\) distances to the retained points of one circle, by the two-intersection bound, since the centre is interior. Subtraction then gives
\[
 T(P)-\binom n2\ge
 a(q/2-1/2-1.5a)+g(q/4-334.5-1.5g-336.5a)
 \ge0.248\,n d .
\]
For \(P=Q\) use the full-model equality analysis of average-grid-20261215.md, §2. If \(T(P)>(1/2+\sigma)n^2\) the sum bound itself is immediate. The maximum equality classification follows separately from maximum-stability-20261215.md since a maximum at the floor threshold ensures the sum hypothesis.

## 6. Many pins

When the sum exceeds \((1/2+\sigma)n^2\), the asserted lower bound \(2\sigma n\) on the number of pins above \((n-1)/2\) follows by bounding their contributions by \(n-1\) and the rest by \((n-1)/2\).

In the other case, first suppose \(d>0\). At least \(q/2-a\) retained pins originally attained \(\lfloor q/2\rfloor\) in the model. Their counts in \(P\) are at least \(\lfloor q/2\rfloor+g-h_p\) with nonnegative losses summing to at most \(337d^2\), again by maximum-stability-20261215.md. A pin failing to exceed \((n-1)/2\) has \(h_p\ge(d+1-(q\bmod2))/2\ge d/2\). Thus at most \(674d\) such pins among them fail. The others number at least \(q/2-a-674d>.49 n\). If \(d=0\) at even order, at least half the pins attain \(n/2\). At odd order \(d=0\) means the excluded regular polygon. This completes the proposed large-order argument.

The proof uses the new rank lemmas in both directions of a mixed incidence. It has no implication that arbitrary small configurations admit the sparse and algebraic decomposition with the same relative errors.
