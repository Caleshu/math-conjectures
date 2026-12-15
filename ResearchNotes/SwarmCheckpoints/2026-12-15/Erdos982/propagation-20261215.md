# Propagating two reflections from opposite ends of an odd polygon

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026. This is a uniform finite restriction for [Erdős 982](https://www.erdosproblems.com/982), independent of any rationality or conic hypothesis. It concerns the stronger rigidity question for odd order. It leaves open general configurations with fewer diameter equalities or without the distance order below.

## 1. Result

Write a strictly convex polygon of odd order \(n=2m-1\), \(m\ge4\), in boundary order
\[
 p=U_1,\quad X=U_2,\quad \ldots,\quad V=U_{m-1},\quad
 r=U_m,\quad B=L_{m-1},\quad \ldots,\quad A=L_1 .
\]
Use juxtaposition for lengths. Say a list is increasing at a pin if the distances from that pin, read in the indicated order, strictly increase.

Assume
\[
 pr=rA=AV=pB=BX=R                                              \tag{1}
\]
and that \(R\) is the diameter of the vertex set. These five diagonals form the path \(V,A,r,p,B,X\). Impose the following order conditions involving just six pins.

| Pin | Increasing lists |
|---|---|
| \(p\) | \(U_2,\ldots,U_m\) and \(L_1,\ldots,L_{m-1}\) |
| \(r\) | \(U_{m-1},\ldots,U_1\) and \(L_{m-1},\ldots,L_1\) |
| \(A\) | \(L_2,\ldots,L_{m-1},r\) |
| \(B\) | \(L_{m-2},\ldots,L_1,p\) |
| \(X\) | \(U_3,\ldots,U_m,B\) |
| \(V\) | \(U_{m-2},\ldots,U_1,A\) |

**Theorem.** If the six pins in the table each see at most \(m-1\) distinct positive distances, the polygon is regular. In particular a nonregular polygon satisfying the geometric hypotheses has at least \(m\) distances at one of these pins. No count hypothesis on the other pins is required.

**Alternative to maximality of \(R\).** Retain (1) without assuming a global diameter. For each \(2\le k\le\lfloor m/2\rfloor\), require that \(L_{m-k}\) sees strictly increasing distances along \(L_{m-k-1},\ldots,L_1,p\), and that \(L_k\) sees strictly increasing distances along \(L_{k+1},\ldots,L_{m-1},r\). Require also at most \(m-1\) distinct distances from these additional pins. The same conclusion holds. In particular one may require simply that the subchains \(p,A,\ldots,B\) and \(A,\ldots,B,r\) each have distances strictly increasing away from any member in either direction, and that no pin in the polygon exceeds \(m-1\) distances, keeping (1) and the rest of the table.

## 2. The angle variables

Normalize \(p=0,r=1\) by a plane similarity, taking the \(U\)-arc above the real axis and the \(L\)-arc below it. Each list in the table has \(m-1\) members, so each exhausts the available positive distances at its pin. In particular
\[
 a_i=pU_i,\quad b_i=rU_i,\quad pL_j=a_{j+1},\quad rL_j=b_j
 \qquad(1\le i\le m,\ 1\le j\le m-1).                            \tag{2}
\]
The \(a_i\) increase strictly from 0 to 1 and the \(b_i\) decrease strictly from 1 to 0. All intermediate vertices have real parts strictly between 0 and 1, by membership in the two closed unit disks at \(p,r\) and strict convexity.

At \(r\), let \(\delta_i\) be the angle from \(rp\) toward \(rU_i\) on the upper side, and \(\epsilon_i\) the angle from \(rp\) toward \(rL_i\) on the lower side. These are nonnegative magnitudes. At \(p\) define \(\alpha_i\) and \(\eta_i\) similarly from \(pr\) toward \(pU_i\) and \(pL_i\). Thus \(\delta_1=\alpha_m=0\). The respective index ranges at \(r,p\) omit \(U_m,U_1\). All magnitudes are less than \(\pi/2\). Each of the two lists at \(r\) increases with its index, and each list at \(p\) decreases, by convexity. Set
\[
 g_i=\epsilon_i-\delta_i,\qquad h_i=\eta_i-\alpha_{i+1}
 \quad(1\le i\le m-1),\qquad \gamma=g_1,\quad\beta=h_{m-1}.
\]
All differences are positive. For \(g_i\) compare \(pL_i>pU_i\) on the same circle at \(r\), and for \(h_i\) compare \(rL_i>rU_{i+1}\) on the same circle at \(p\).

Write \(F,G\) for the two reflections
\[
 F(z)=1+e^{i\gamma}(\bar z-1),\qquad G(z)=e^{-i\beta}\bar z.
\]
Then
\[
 g_j=\gamma\ \Longleftrightarrow\ F(U_j)=L_j,\qquad
 h_j=\beta\ \Longleftrightarrow\ G(U_{j+1})=L_j .                  \tag{3}
\]
Here \(F(p)=A,\ G(r)=B\). The equality \(AV=pB\), using the same lengths at \(r\) on comparing triangles \(rAV,rpB\), says \(\gamma+\delta_{m-1}=\epsilon_{m-1}\). Thus \(g_{m-1}=\gamma\). Similarly \(BX=rA\) implies \(h_1=\beta\). In particular \(F(V)=B,\ G(X)=A\).

## 3. A strict inequality facing the opposite arc

For all \(2\le j\le m-1\),
\[
 |V-\overline{U_j}|>b_j.                                         \tag{4}
\]
To see this first for \(j=2\), we have
\[
 X=(1-e^{-i\gamma})e^{-i\beta},\qquad V=1+(e^{i\beta}-1)e^{i\gamma}.
\]
Expansion gives
\[
 |V-\bar X|^2-b_2^2
 =4(1-\cos\gamma)(1-\cos\beta)>0.
\]
Equivalently its left side is \(|V|^2-1-2\operatorname{Re}((V-1)X)\), yielding the same identity. In general the squared difference has the form
\[
 b_{m-1}\bigl(b_{m-1}-2b_j\cos(\delta_j+\delta_{m-1})\bigr).
\]
The cosine decreases in \(j\). While it is positive, its product with the positive decreasing \(b_j\) decreases. After it becomes nonpositive the expression is certainly positive. This proves (4).

## 4. Induction from the two ends

The reversal of both lists, interchanging \(p,r\), sends \(g_i,h_i\) to \(h_{m-i},g_{m-i}\) respectively and exchanges \(\gamma,\beta\). The conditions and (4) have the corresponding reversed versions.

Suppose \(2\le k\le\lfloor m/2\rfloor\), and all \(g_j,h_j\) at \(j<k\) or \(j>m-k\) already equal \(\gamma,\beta\) respectively. This holds initially by §2.

### First half of the step

We show \(g_k=\gamma\). By (3) we have \(AU_{k-1}=pL_{k-1}=a_k\) and \(AL_{k-1}=pU_{k-1}=a_{k-1}\), counting \(AA=0\) in the initial case. The exhausted increasing list at \(A\) implies \(AL_k\le a_k\). Compare \(AL_k\) to \(pU_k\) using the lengths \(rA=rp=1,\ rL_k=rU_k=b_k\). This gives
\[
 \epsilon_k-\gamma\le\delta_k,\qquad g_k\le\gamma.
\]
If the inequality is strict, then \(VL_k\) is strictly less than the length from \(V\) to the point \(F(U_k)\), by the smaller angle at \(r\). The angle for this latter comparison is at most \(\delta_{m-1}+\epsilon_{m-1}<\pi\) because \(\delta_k\le\delta_{m-1}\) and \(g_{m-1}=\gamma\). Also \(VL_k>|V-\bar U_k|\) since \(g_k>0\). By (4) and the previous matches at \(p\),
\[
 b_k<VL_k<|V-F(U_k)|=BU_k=rL_{k-1}=b_{k-1}.                      \tag{5}
\]
However \(VU_{k-1}=BL_{k-1}=rU_k=b_k\). For \(k\ge3\) the preceding index gives \(VU_{k-2}=b_{k-1}\). At \(k=2\) we use \(VA=1=b_1\). These are adjacent entries of the increasing distance list at \(V\). No distance in (5) is available. This proves \(g_k=\gamma\).

Run the same argument in reverse. We now have **both** \(g_k=\gamma\) and \(h_{m-k}=\beta\). If \(2k=m\) these already close the induction.

### Second half of the step

Suppose \(2k<m\). At \(X\),
\[
 XU_k=AL_{k-1}=a_{k-1},\qquad
 XL_{k-2}=AU_{k-1}=a_k
\]
where for \(k=2\) the second length means \(Xp=a_2\) and the first is 0. The increasing list at \(X\) therefore implies \(XU_{k+1}\le a_k=AL_k\). Compare in triangles at \(p\) using \(pX=pA\) and \(pU_{k+1}=pL_k\). The angular inequality is
\[
 \alpha_2-\alpha_{k+1}\le \eta_1-\eta_k,\qquad h_k\le\beta
\]
since \(\eta_1-\alpha_2=\beta\).

If \(h_k<\beta\), then \(\alpha_{k+1}+\beta>\eta_k\). At \(p\) this gives \(BU_{k+1}>rL_k=b_k\). Now \(BL_{k-1}=b_k\), and the next higher slot at \(B\) is \(BL_{k-2}=b_{k-1}\), using \(Bp=1\) if \(k=2\). Thus \(BU_{k+1}\ge b_{k-1}=BU_k\).

Let \(C=L_{m-k}\). In the strictly convex quadrilateral \(U_k,U_{k+1},B,C\) the sum of diagonals strictly exceeds that of the corresponding opposite sides. Consequently
\[
 CU_{k+1}>CU_k.                                                  \tag{6}
\]
But \(CU_k=1\). Indeed simultaneous reflection of the two arguments by \(G\) gives \(U_{m-k+1},L_{k-1}\). By \(F\) they become \(L_{m-k+1},U_{k-1}\). All matches used are known, including \(h_{m-k}=\beta\) just established. Repeat, reducing \(k\) by one each time until \(L_{m-1},U_1=B,p\) are reached. This proves the equality and contradicts (6) under maximality of \(R\).

For the alternative in §1 the same successive reflections give
\[
 CU_i=b_{k-i+1}\qquad(1\le i\le k).
\]
Indeed \(i-1\) double reflections leave the pair \(L_{m-l},p\) for \(l=k-i+1\). Write \(Z=G F\). The known reflections give \(U_l=Z^{l-1}p\) and \(L_{m-l}=Z^{l-1}B\) for \(1\le l\le k\). For the lower list the step from \(L_j\) to \(L_{j-1}\) uses \(g_j=\gamma,h_{j-1}=\beta\). In particular the final step uses only \(h_{m-k}=\beta\) from the new matches. Since \(G Z G=Z^{-1}\), \(G(r)=B\) and \(G(p)=p\),
\[
 pL_{m-l}=|p-Z^{l-1}G(r)|=|Z^{l-1}p-r|=b_l .
\]
Thus \(C\) sees increasing distances on its \(m-k\) lower targets through \(p\), followed by \(U_2,\ldots,U_k\) strictly increasing up to 1. These \(m-1\) values exhaust its allowance, again contradicting (6).

Hence \(h_k=\beta\). Reversing this second half gives \(g_{m-k}=\gamma\), completing the induction.

## 5. Closure

All matches (3) hold. The reflection \(F\) fixes \(r\) and swaps all pairs \(U_j,L_j\). The reflection \(G\) fixes \(p\) and swaps all pairs \(U_{j+1},L_j\). In boundary indices starting at \(p\) with 0, they act by \(i\mapsto-1-i\) and \(i\mapsto-i\) respectively. Their product \(G F\) advances by one position. It is an orientation-preserving Euclidean isometry acting transitively on the vertices. It is therefore a rotation with a single regular orbit. This proves the theorem.

## 6. Residual cases

Retain the table and the six pin bounds, but drop the equalities \(AV=BX=R\), keeping \(pr=rA=pB=R\). Then
\[
 g_{m-1}\in\{\gamma,2\gamma\},\qquad h_1\in\{\beta,2\beta\}.         \tag{7}
\]
Indeed \(AV>pV=a_{m-1}\) by the strict diagonal inequality on \(p,V,r,A\), since \(rA=rp\). Also \(AL_{m-2}<pL_{m-2}=a_{m-1}\) by comparing at \(r\), because \(\epsilon_{m-2}-\gamma<\epsilon_{m-2}\). So \(AV\) must equal \(Ar\) or \(AB\), the only higher slots. The first case gives \(g_{m-1}=\gamma\) as above. In the second \(\delta_{m-1}+\gamma=\epsilon_{m-1}-\gamma\) at \(r\), giving \(g_{m-1}=2\gamma\). Reverse for \(h_1\).

The second values in (7) and missing increasing lists are genuine limits of this argument. No existence of the required pattern in arbitrary polygons is asserted.
