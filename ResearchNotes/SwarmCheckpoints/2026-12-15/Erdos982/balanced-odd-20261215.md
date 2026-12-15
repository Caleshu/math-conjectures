# Balanced runs in odd order

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This extends balanced-runs-20261215.md and uses its local fan lemma, finite recurrence argument and a signed moment test. It does not use the large-order reduction. It is a sufficient condition for [Erdős #982](https://www.erdosproblems.com/982) and for the stronger odd-order rigidity question.

## 1. Statement

Let \(n=2m+1\) and number the strictly convex vertices \(V_i\) in counterclockwise boundary order. A pin is balanced when the distances to the next \(m\) targets and the preceding \(m\) targets are equal as multisets. For coverage we require just equality of sets. Put
\[
                     P_i=V_i,\qquad Q_i=V_{i+m+1}.
\]
Suppose both pins are covered and have exterior turns at most \(\pi/12\) for every \(-8\le i\le32\), with balance for \(0\le i\le24\).

**Theorem.** The polygon is regular. In particular it satisfies the floor bound. Hence every nonregular odd polygon has at least \(\lceil n/82\rceil-23\) unbalanced vertices. Indeed no interval of 41 consecutive indices can consist of balanced pairs with small turns, each exceptional vertex covers at most 82 interval starts, and at most 23 vertices have turns above the threshold.

The turn assumption forces \(n\ge25\) when \(n\le41\), so we always have \(m\ge12\). The proof of the fan lemma in balanced-runs-20261215.md §2 works unchanged using the two disjoint halves. It only uses that in an arc of length at most \(m\) each internal vertex has its predecessors in one half and successors in the other. Thus there are arcs of the form
\[
          P_i=C+a_{i\bmod2}\lambda^i,\qquad
          Q_i=D+b_{i\bmod2}\mu^i\qquad(0\le i\le24),
\]
with \(0<\arg\lambda,\arg\mu\le\pi/12\) and positive real ratios between the two \(a\)'s and the two \(b\)'s, as in §3 there.

## 2. Common centre and step

Use the signed target measure at **any** index \(i\),
\[
   \nu_i=\sum_{j=i+1}^{i+m}\delta_{V_j}
               -\sum_{j=i+m+1}^{i+2m}\delta_{V_j},
          \qquad M_i=\int z\,d\nu_i.
\]
Balanced pins give zero moments of all powers of the distance from \(V_i\). We have
\[
       \nu_{i+m+1}=-\nu_i+\delta_{P_i}-\delta_{Q_i},\qquad
       \nu_{i+1}=\nu_i+2\delta_{Q_i}-\delta_{P_i}-\delta_{P_{i+1}}.   \tag{1}
\]
Thus when \(P_i,Q_i\) are both balanced,
\[
 \int |z-P_i|^2d\nu_i=0,\qquad
 \int |z-Q_i|^2d\nu_i=|P_i-Q_i|^2,
 \qquad 2(P_i-Q_i)\cdot M_i=|P_i-Q_i|^2 .
\]
Consequently \(|M_i|=|M_{i+m+1}|\). Applying this at the next half-turn, starting from the \(Q_i\) pin, gives \(|M_{i+m+1}|=|M_{i+1}|\) when \(P_{i+1}\) is also balanced. The 25 values of \(|M_i|\) on the run are constant.

Summing two steps of (1) expresses \(M_{2k}\) as
\[
         H+4k(D-C)+F\lambda^{2k}+G\mu^{2k}.
\]
Both \(F,G\) are nonzero since the coefficients of the increments contain the nonzero factors \(1+\lambda\), \(a_0+\lambda a_1\), \(b_0+\mu b_1\). The order-13 recurrence argument of balanced-runs-20261215.md §3 thus gives \(C=D\) and \(\lambda=\mu=e^{\mathrm i\alpha}\). Translate the common centre to 0.

In the moment extraction of §4 there replace \(\Delta\) by
\[
     \Delta=2\delta_{Q_0}+2\delta_{Q_1}
                        -\delta_{P_0}-2\delta_{P_1}-\delta_{P_2}.
\]
This is the new increment \(\nu_2-\nu_0\). For the same reason as there, using \(\nu_{2k}\) at \(0\le k\le11\),
\[
 \{|a_0|,|a_1|\}=\{|b_0|,|b_1|\},\qquad
 \int z^u\bar z^v d\nu_0
   =\frac{\int z^u\bar z^v d\Delta}{\lambda^{2(u-v)}-1}
                           \qquad(0\le v<u\le5).                  \tag{2}
\]
The same identity at 1 in rotated coordinates uses the shifted coefficients and follows either from (1) or by the extraction at \(1,3,\ldots,23\).

## 3. The two possible radii coincide

Rotate so \(a_0=A>0,\ a_1=B>0\). Suppose \(A\ne B\). Reversing the indices and reflecting the plane if necessary, we may arrange
\[
                   b_0=B e^{\mathrm i\phi},\qquad
                   b_1=A e^{\mathrm i\phi}.
\]
Indeed take \(P'_j=\overline{P_{24-j}},\ Q'_j=\overline{Q_{23-j}}\), allowing a common rotation. The shift by one in the second formula gives the required pairing and swaps just the two initial \(b\) radii. This supplies the needed 25 first pins and 24 second pins. One needs only \(Q_0,\ldots,Q_{22}\) for the two moment extractions. Write \(c=\cos\alpha,\ b=\sin\alpha,\ d=\cos\phi,\ e=\sin\phi\), \(0\le\phi<2\pi\).

Here are details of the short algebra. In general with \(b_0=U e^{\mathrm i\phi},\ b_1=V e^{\mathrm i\phi}\), (2) gives
\[
 M_0=\frac{e^{\mathrm i\phi}(\lambda^{-1}U+V)-c A-B}{\mathrm i b}.
\]
Substitute in \(2(P_0-Q_0)\cdot M_0=|P_0-Q_0|^2\). Multiplication by \(b\) gives \(b(U^2-A^2)+2(AV-BU)e=0\). Hence in the swapped case \(e=b/2\).

Write \(t=|z|^2,\ S_j(i)=\int t^j d\nu_i\), and define
\[
 L_{hk}=\Re\int z^h t^k d\nu_0
   =\frac{(U^r\cos(h\alpha)+V^r)\sin(h\phi)}
          {\sin(h\alpha)}-U^r\cos(h\phi),\qquad r=h+2k .
\]
This follows by (2) for \(h\ge1,\ h+k\le5\). Balance of the first two squared-distance moments at \(P_0=A\) gives
\[
 S_1(0)=2A L_{10},\qquad
 S_2(0)=4A(L_{11}-A^2 L_{10})-2A^2 L_{20}.
\]
The expression for \(S_2(1)\) exchanges \(A,B\) and \(U,V\). Using \(U=B,V=A,e=b/2\), subtract the identity \(S_2(1)-S_2(0)=2U^4-A^4-B^4\) from (1). After multiplying by \(c\) the residual equals
\[
        (A^2-B^2)\big[(A^2+B^2)(c+d)+4ABc(c-2d)\big] .          \tag{3}
\]
This must vanish. The factorisation follows by \(\sin(2\phi)=bd,\ \cos(2\phi)=2d^2-1,\ \sin(2\alpha)=2bc\).

If \(d>0\), then \(0<\phi<\alpha\). The four vertices \(P_1,P_3,Q_0,Q_2\) lie on one circle of radius \(B\) in that polygonal order. But their angular order on the circle starts \(Q_0,P_1,Q_2,P_3\), a contradiction. The orientation of any triple on a common circle is its circular order. If \(d<0\), the bracket in (3) is positive. In fact \(A^2+B^2\le3AB\) since their ratio is a ratio of cosines of half-turns of size at most \(\pi/12\), and \(c+d\ge c-1>-1/2\), while \(4c(c-2d)>4c^2>3\). Finally \(d=0\) is excluded by \(e=b/2\). This proves \(A=B\).

## 4. Separating the halves

Scale the common radius to 1. We have \(P_i=\lambda^i,\ Q_i=e^{\mathrm i\phi}\lambda^i\). At \(i=0\) and also at \(i=1\) after rotating by \(\lambda^{-1}\), formula (2) gives
\[
  \Re\int z^h t^k d\nu_0=m_h
        =\frac{\sin(h(\phi-\alpha/2))}{\sin(h\alpha/2)}
                     \qquad(h\ge1,\ h+k\le5)
\]
in the coordinates of the corresponding pin. In particular the complex version of (2) gives \(\int z f(t)d\nu_i=0\) for every polynomial of degree at most four with \(f(1)=0\). Exactly as in §5 of the even-order argument,
\[
                    \int t(t-1)^2d\nu_i=14m_1+10m_2+2m_3.        \tag{4}
\]
If \(m_1\ne0\), the expression has its sign since
\[
 |m_2|\le |m_1|/\cos(\alpha/2),\qquad
 |m_3|\le |m_1|/(1-\tfrac43\sin^2(\alpha/2)).
\]
Both factors are less than \(11/10\) by \(0<\alpha\le\pi/12\).

Use \(i=1\), with \(P_1\) rotated to 1. The last forward and first backward targets are \(Q_0,Q_1\) at angles \(\phi-\alpha,\phi\). We have \(\alpha<\phi<2\pi\) by the order on the known common circle of \(P_0,P_1,Q_0\).

If \(\phi<\pi\), use the separating chord to \(Q_1\). If \(\phi>\pi+\alpha\), use the chord to \(Q_0\). In the respective case let \(\theta=\phi\) or \(\phi-\alpha\). The functional \(\ell(z)=\Re(e^{-\mathrm i\theta/2}z)-\cos(\theta/2)\) is nonnegative on the positive targets and nonpositive on the negative targets by strict convexity. At the endpoint on the line its value is zero. Consequently \(\int \ell(z)t(t-1)^2d\nu_1\ge0\). Yet it equals \(-\cos(\theta/2)\) times (4), strictly negative since \(\cos(\theta/2)\) and \(m_1\) have the same strict sign in both cases.

This leaves \(\pi\le\phi\le\pi+\alpha\). The real axis through \(P_1\) now separates the two open halves, because the last forward and first backward targets straddle that axis on the negative side. More explicitly, the segment between them meets the negative real ray, so the line from \(P_1\) meets the opposite boundary on that segment. Its only possible vertex there is one of these two known unit-radius targets. Apply the imaginary-part functional to \(\int z(t-1)^2d\nu_1=0\). Every term is nonnegative, strictly positive off the circle except possibly on the line. Thus all vertices lie on the circle.

At a balanced pin on a circle each target has a partner in the other open half. Distances to points of the circle have multiplicity at most two, and pairs are mirror images in the radius line. The two consecutive pins \(P_0,P_1\) therefore give two reflections of the entire polygon whose composition acts on the indices by adding two. This operation is transitive at odd order. The polygon is regular, as claimed.

No conclusion about configurations without the stated runs follows here.
