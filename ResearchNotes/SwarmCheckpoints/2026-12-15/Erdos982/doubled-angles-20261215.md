# Rigidity from one pair of arcs, without prescribed diameters

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This extends propagation-20261215.md and excludes all its remaining doubled-angle cases under explicit chain conditions. This is a restricted theorem, not a proof at every order for unrestricted polygons.

## 1. The restriction

Let \(2m-1\ge7\) points in strictly convex position have cyclic order
\[
 p=U_1,\ X=U_2,\ldots,V=U_{m-1},\ r=U_m,\
 B=L_{m-1},\ldots,A=L_1 .
\]
A list has the increasing-distance property if from every one of its points the distances increase strictly in either direction away from that point along the list, with each direction taken separately.

**Theorem.** If each of
\[
 (p,U_2,\ldots,r),\qquad (p,L_1,\ldots,L_{m-1}),\qquad
 (L_1,\ldots,L_{m-1},r)                                           \tag{1}
\]
has this property, then the polygon is regular or some pin sees at least \(m\) distances.

In fact it suffices to use the lists in the table and the alternative lower-list assumptions of §1 of propagation-20261215.md. No diameter or prescribed length hypotheses are needed. The pin-count assumptions are needed only at the pins used there. In particular §1 also applies to any polygon with an odd subset as in (1) when the sought conclusion follows from \(m\) distances at one of those pins. For an additional point off a regular odd subset its own distances to the subset suffice unless it is the centre, which cannot be an extreme point of the enlarged set.

Assume every relevant pin sees at most \(m-1\) distances. The increasing lists of \(p,r\) each have \(m-1\) targets on both sides, forcing all matches (2) of propagation-20261215.md. In particular \(pr=rA=pB\), normalised to 1, and its angle variables are defined. The \(X,V\) lists in that note end in \(B,A\) respectively. Those final increases follow from the strict diagonal inequalities \(XB>Xr,\ VA>Vp\) on comparing with \(pr=pB,\ rp=rA\). Thus (1) supplies the table and the alternative lower-list assumptions.

Use all the notation of propagation-20261215.md, including \(a_i,b_i,\delta_i,\epsilon_i,\alpha_i,\eta_i,g_i,h_i,\gamma,\beta\), the coordinates \(p=0,r=1\), and the reflections \(F,G\). Also set
\[
 a=pA=2\sin(\gamma/2),\quad b=rB=2\sin(\beta/2),\quad
 z=e^{i\gamma},\quad w=e^{i\beta}.
\]
Here \(a,b<1\), so \(0<\gamma,\beta<\pi/3\). By §6 of the preceding note,
\[
 g_{m-1}=J\gamma,\qquad h_1=H\beta,\qquad J,H\in\{1,2\}.
\]
The four neighbours are
\[
 A=1-z,\qquad B=1/w,\qquad X=\bar A w^{-H},\qquad V=1+z^J(w-1).
                                                                    \tag{2}
\]
In particular
\[
 \alpha_2=\pi/2-\gamma/2-H\beta>0,\qquad
 \delta_{m-1}=\pi/2-\beta/2-J\gamma>0.
\]
The case \(J=H=1\) is settled by the previous note. Reversing the two lists interchanges \(J,H\) and \(\gamma,\beta\).

## 2. Local restrictions

Write \(Y=L_{m-2},\ Z=L_2\), allowing \(Y=Z\). Then
\[
 0<g_2\le\gamma,\qquad 0<h_{m-2}\le\beta .                        \tag{3}
\]
Indeed \(AZ\le Ap=a_2\) by the first slot on the \(A\) list. Comparing at \(r\) gives \(\epsilon_2-\gamma\le\delta_2\). Reverse this to obtain the other inequality. Thus
\[
 Z=1+(\bar X-1)e^{ig_2},\qquad Y=\bar V e^{-ih_{m-2}} .
\]
At \(X\), \(XY>XV\) because \(pY=pV\) and the rays to \(X,Y\) at \(p\) make a strictly larger angle than those to \(X,V\). The next slot after \(XV\) is \(Xr\), giving \(XY\ge Xr\). The largest value for \(XY\) under (3) is at \(h_{m-2}=\beta\), by strict angular order at \(p\) and \(\alpha_2+\alpha_{m-1}+\beta\le2\alpha_2+\beta<\pi\).

If \(J=H=2\), expansion using (2) gives
\[
 |X-\bar V/w|^2-(Xr)^2
 =32\sin((\gamma-\beta)/2)\sin^2(\beta/2)\sin(\gamma/2)
                    \cos(\gamma+\beta/2).
\]
For example the left side as a Laurent polynomial factors as
\((z-w)(w-1)^2(z-1)(wz^2+1)/(w^2z^2)\).
The last cosine is positive. By the preceding comparison \(\gamma\ge\beta\), and by reversal equality follows.

## 3. Excluding \(H=2,\ \gamma\le\beta\)

This section treats both \(J=2\) with \(\gamma=\beta\) and \(J=1\) with \(\gamma\le\beta\). Put \(G_2(u)=w^{-2}\bar u\), reflection through the line \(pB\). A useful identity is
\[
 G_2(F(V))=F(V).                                                  \tag{4}
\]
For \(J=1\) this is because \(F(V)=B\). For \(J=2,\gamma=\beta\), we have \(F(V)=1-w^{-1}+w^{-2}=(2\cos\beta-1)B\).

We prove successively that \(g_k=\gamma,\ h_k=2\beta\) starting with \(k=1\), and obtain a contradiction by \(k=m-1\). Assume all previous matches for some \(2\le k\le m-1\).

As before, \(AU_{k-1}=a_k,\ AL_{k-1}=a_{k-1}\), using \(AL_1=0\). This forces \(AL_k\le a_k\) and \(g_k\le\gamma\) by comparing at \(r\). If \(g_k<\gamma\), then
\[
 VU_k<VL_k<|V-F(U_k)|=VU_{k-1}.
\]
The first comparison uses the same lengths at \(r\) on opposite sides of \(rp\). The second uses \(\delta_{m-1}+\delta_k+\gamma<\pi\). For the equality, \(G_2(U_k)=L_{k-1}=F(U_{k-1})\), so use (4). The two bounding distances are adjacent on the \(V\) list, with the lower one interpreted as 0 if \(k=m-1\). This is impossible, proving \(g_k=\gamma\).

Put \(t=\gamma/2+\beta\) and \(c=\sin(\gamma/2)/\sin t\). The rotation \(G_2 F\) is
\[
 u\longmapsto e^{-2it}u+cB(1-e^{-2it}).
\]
Consequently \(U_k=cB(1-e^{-2i(k-1)t})\). Even without determining \(h_k\), we know \(a_{k+1}=pL_k=|G_2 F(U_k)|\). Therefore \(a_j^2=4c^2\sin^2((j-1)t)\) for \(1\le j\le k+1\). In particular
\[
 a_{k+1}^2+a_{k-1}^2=(4\cos^2 t-2)a_k^2+2a_2^2.
\]
Since \(a_k\ge a_2>0\) and \(0<t<\pi/2\),
\[
 a_{k+1}\le 2\cos t\,a_k<2\cos\beta\,a_k\le (1/c-1)a_k.          \tag{5}
\]
The last inequality is \(\cot(\gamma/2)\sin\beta+\cos\beta-1\ge 2\cos\beta\), valid for \(\gamma\le\beta\).

The circle equation \(|U_k-cB|=c\) gives \(2\cos(\alpha_k+\beta)=a_k/c\). Since \(\alpha_{k+1}<\alpha_k\), comparing at \(p\) and using (5) yields
\[
 (BU_{k+1})^2-(BU_k)^2
 <(a_{k+1}-a_k)\bigl(a_{k+1}+a_k-a_k/c\bigr)<0 .
\]
But \(BU_k=BL_{k-1}\) by the preceding \(G_2\) match. For \(k=m-1\) this is already the smallest positive slot at \(B\), impossible. Otherwise \(BU_{k+1}\le BL_k\). Comparing the two angles at \(p\) gives \(\alpha_{k+1}+\beta\le\eta_k-\beta\), hence \(h_k\ge2\beta\).

Finally \(h_k\) cannot exceed \(2\beta\). Indeed \(XU_k=AL_{k-1}=a_{k-1}\) and \(XL_{k-2}=AU_{k-1}=a_k\), using \(XU_2=0,\ Xp=a_2\) at \(k=2\). The \(X\) list forces \(XU_{k+1}\le a_k=AL_k\). At \(p\) this says \(\alpha_2-\alpha_{k+1}\le\eta_1-\eta_k\), as required. This completes the induction and exclusion.

## 4. Last mixed case

After reversal if necessary, the only cases left have
\[
 J=2,\quad H=1,\quad 0<\gamma<\beta.
\]
Put \(S=AB\). We have \(S=AV=Xr\), since \(J=2\) gives \(AV=AB\) and \(G(X)=A,\ G(r)=B\). We also have \(Vp<S\) and \(b<S\), the latter by \(b_2>b_{m-1}\). For use below the following identities follow by expanding (2).
\[
\begin{aligned}
 |X-\bar V/w|^2&=(Xr)^2,\\
 |V-\bar X|^2-(Vp)^2&=
 32\sin((\beta-\gamma)/2)\sin^2(\gamma/2)\sin(\beta/2)\cos(\gamma/2)>0,\\
 |V-F(X)|^2-S^2&=a^2 b^2>0 .
\end{aligned}                                                       \tag{6}
\]
By §2 the first identity forces \(h_{m-2}=\beta\) and \(XY=S\). By angular order at \(r\), \(VZ>|V-\bar X|>Vp\), so \(VZ=VA=S\) by the last slot at \(V\). The third identity forces \(g_2<\gamma\). In particular \(AZ<Ap=a\). The \(A\) list then requires
\[
 AL_3\le a.                                                        \tag{7}
\]

We also have \(h_2\ge\beta\). Indeed \(Yp=Vp<S=YX\), and \(Y\) sees strictly increasing distances along \(L_{m-3},\ldots,L_1,p\). These \(m-2\) targets followed by \(X\) exhaust all slots at \(Y\). If \(h_2<\beta\), then \(BU_3>rL_2=S=BA\) by comparing angles at \(p\). Thus \(BU_3=Bp=BX=1\). In the quadrilateral \(X,U_3,B,Y\) the resulting diagonal inequality gives \(YU_3>YX\), impossible.

We next verify
\[
 \epsilon_2+\delta_2>2\gamma .                                    \tag{8}
\]
First \(\gamma+3\beta<\pi\). This follows from \(\gamma<\beta\) if \(\beta\le\pi/4\). Otherwise suppose \(\gamma\ge\pi-3\beta\) with \(\pi/4<\beta<\pi/3\). The function
\[
 S^2=1-8\sin(\gamma/2)\sin(\beta/2)\cos((\gamma+\beta)/2)
\]
is strictly decreasing in \(\gamma\) on the relevant interval because \(\cos(\gamma+\beta/2)>0\). At \(\gamma=\pi-3\beta\) we have
\(S^2-b^2=(1-b^2)(1-4\sin^2\beta)<0\), contrary to \(S>b\).

Now \(VZ=rZ=S\). The cosine rule at \(r\) gives
\[
 \sin(2\gamma+\beta/2-\epsilon_2)= b/(2S).
\]
The angle on the left belongs to \((0,\pi/2)\) since \(\delta_{m-1}+\epsilon_2\in(0,\pi)\) has positive cosine. On the other hand
\[
 S\sin(\delta_2+\beta/2)-\sin(\beta/2)
     =a\cos(\gamma/2+3\beta/2)>0
\]
by \(X=(1-e^{-i\gamma})e^{-i\beta}\). Thus \(\delta_2+\beta/2>2\gamma+\beta/2-\epsilon_2\), proving (8).

Since \(\epsilon_3>\epsilon_2,\ \delta_3>\delta_2,\ \epsilon_3>\delta_3\), (8) yields \(\epsilon_3-\gamma>|\delta_3-\gamma|\). Comparing at \(r\) and then at \(p\) gives
\[
 AL_3>|A-\bar U_3|=|A-Z e^{ih_2}|\ \ge\ |A-Zw|.
\]
For the second comparison the angle \(\eta_1-\eta_2+h_2\) is less than \(\pi\) since it equals \(\eta_1-\alpha_3\). We used \(h_2\ge\beta\). The algebraic lemma below shows \(|A-Zw|>a\), contradicting (7).

## 5. An algebraic sign lemma

Assume \(0<\gamma<\beta<\pi/3\), \(A=1-z,\ B=1/w,\ V=1+z^2(w-1),\ S=AB\) as in §4. If a point \(Z\) satisfies \(|Z-1|=|Z-V|=S\), then
\[
 |A-Zw|>|A| .
\]
This works for either circle intersection. Put \(W=A/w,\ q=V-1,\ b=|q|\) and \(\xi=Z-1\). The distance equations imply \(\xi=q(1/2+i u)\) with \(u\) real and \(4u^2=4S^2/b^2-1\). Thus
\[
\begin{aligned}
 |A-Zw|^2-|A|^2&=D_0+2uD_1,\\
 D_0&=1+S^2-2\operatorname{Re}W+\operatorname{Re}(q(1-\bar W)),\\
 D_1&=-\operatorname{Im}(q(1-\bar W)).
\end{aligned}
\]
It suffices to show \(D_0>0\) and \(b^2D_0^2-(4S^2-b^2)D_1^2>0\).

For a reproducible finite polynomial certificate see check_doubled_angles.py. Write \(x=\tan(\gamma/2), y=\tan(\beta/2)\), so \(0<x<y<3/5\), and \(d_x=1+x^2,d_y=1+y^2\). Use \(z=(1-x^2+2ix)/d_x,\ w=(1-y^2+2iy)/d_y\). Clear the two expressions by \(d_x^3d_y^2\) and \(d_x^8d_y^6\) respectively. For each resulting polynomial \(P(x,y)\) of total degree \(n\) and degree \(m\) in \(x\), put
\[
 y=\frac{3s}{5(1+s)},\qquad x=\frac{yt}{1+t},\qquad s,t>0.
\]
Form \((5(1+s))^n(1+t)^m P(x,y)\). The script verifies that every coefficient is nonnegative and some is positive. The precise results \((n,m,\#\text{positive coefficients})\) are \((10,6,77)\) and \((28,16,345)\). For independent reproduction the contribution from the monomial \(c x^i y^j\) to the cleared polynomial is
\[
 c\,3^{i+j}5^{n-i-j}s^{i+j}t^i(1+s)^{n-i-j}(1+t)^{m-i}.
\]
Only integer additions and multiplications are needed. This proves the sign lemma and finishes §4.

## 6. Scope

The hypotheses do not follow here from convexity. For example a polygon may have many reversals in each long distance list. The result does give the ordinary floor bound when one may delete one arbitrary vertex from an even polygon to reach the stated odd-order configuration. For an odd polygon of size at least nine one may instead delete two arbitrary vertices to reach it. In the regular-subset case any extra vertex different from the centre sees at least half the odd subset size rounded upward by circle intersection, and the centre cannot be a vertex. This argument involves no assumption that distances persist under perturbation.
