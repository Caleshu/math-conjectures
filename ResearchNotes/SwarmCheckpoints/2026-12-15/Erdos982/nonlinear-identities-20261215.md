# Two distance identities with nonlinear images

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This extends two-identities-20261215.md to curves. The arguments below assume the shared target is dominant separately. The last sections explain how to check or obtain that property in the two sparse-target applications.

## 1. Statement and a descent observation

Use the setup of two-identities-20261215.md, §1, with (1) there for two distinct pins. Write
\[
 A_i=w-a_i,\quad A_iA_i^*=(u_i-a_i)(v_i-b_i),\quad
 b_i=a_i^*,\quad v_i=u_i^* .
\]
Instead of dominance of all four point maps, assume only that \(1,a_i,b_i\) are linearly independent over \(\mathbb C\), as are \(1,u_i,v_i\), for each \(i\). In real coordinates this says that the pins and first targets each have image in no straight line. Also suppose \(w,w^*\) are algebraically independent over \(F\) and over \(K\) separately. Equivalently the output has generic differential rank two in each variable separately. The conclusion is the same dichotomy as before. Either \(a_2-a_1\) is a nonzero constant, or a rigid motion fixing a pin takes its first target to the output, with the motion independent of \(t\).

Here and below \(k=\mathbb C\). Call a pair of coordinates curved if it is algebraically dependent over \(k\), and dominant otherwise. For a curved pin write \(E_i\) for the relative algebraic closure of \(k(a_i,b_i)\) in \(F\). It is a one-variable field invariant under \(*\). Then
\[
 A_i=f_i H_i,\qquad H_i\in E_i\otimes_k K,\qquad
 f_i\in F^\times,\quad f_i f_i^*\in E_i,\quad f_i\notin E_i.           \tag{1}
\]
The same assertion for a curved target uses \(G_i\), the relative algebraic closure of \(k(u_i,v_i)\) in \(K\), and
\[
 A_i=g_i J_i,\qquad J_i\in F\otimes_k G_i,\qquad
 g_i\in K^\times,\quad g_i g_i^*\in G_i,\quad g_i\notin G_i.           \tag{2}
\]

To prove (1) take finite-dimensional \(k\)-spaces \(L,M\subset K\) holding the second-side coefficients of \(A_i,A_i^*\). Over \(E_i\) the condition on a pair in \(\mathbb P(L)\times\mathbb P(M)\) that its product be proportional to the specified nonzero right side is projectively closed, using a basis of the finite span of products and of the coefficients of that right side. Over \(\overline{E_i}\) it avoids the additional hyperplane making the proportionality coefficient zero, because \(\overline{E_i}\otimes_k K\) is a domain. The projective dimension theorem in the Segre embedding makes this scheme zero-dimensional. The coordinate ratios of our \(F\)-valued point are therefore algebraic over \(E_i\), hence in \(E_i\). This proves the asserted form with a scalar \(f_i\) from \(F\). The identity implies \(f_i f_i^*\in E_i\), for example by taking any nonzero coefficient of \(H_iH_i^*\) in a \(k\)-basis on the \(K\) side. If \(f_i\) belonged to \(E_i\), both \(w,w^*\) would lie in \(E_i\otimes K\), contradicting their independence over \(K\). In particular \(f_i\) is transcendental over \(E_i\). The proof of (2) is identical after observing that \(w=a_i+A_i\) has its constant term entirely in \(F\). This argument is valid even when the two pin and target curves coincide.

## 2. A curved pin and a curved target at distinct indices

Suppose the pin at 1 and the first target at 2 are curved. Put \(E=E_1,G=G_2,f=f_1,g=g_2\). Then \(A_1-A_2=a_2-a_1\) and \(1\notin gG\). Taking a \(k\)-linear functional on \(K\) that is 1 on 1 and zero on \(gG\) gives \(a_2-a_1=f d\) with \(0\ne d\in E\). Hence \(A_2\in(fE)\otimes(gG)\), by membership in both coefficient restrictions. Thus \(A_2 A_2^*\in E\otimes G\). But
\[
 (u_2-a_2)(v_2-b_2)=
 (u_2-a_1)(v_2-b_1)+f f^* d d^*
 -f d(v_2-b_1)-f^*d^*(u_2-a_1).
\]
The last two terms cannot have sum in \(E\otimes G\), since \(1,f,f^*\) are independent over \(E\) by transcendence and \(ff^*\in E^\times\), while \(u_2-a_1,v_2-b_1\) are nonzero. This is a contradiction.

## 3. Two curved pins or two curved targets

Two curved pins cannot have the same field \(E_1=E_2\). Indeed by differentiating the two distance identities in the first variable we obtain
\[
 (D_s W)^T(W-p_i)=(D_s p_i)^T(W-q_i),
\]
where \(W,p_i,q_i\) are the real coordinate forms of \(w,a_i,u_i\). For a common field the two right sides lie on a common line of covectors, while on the left \(D_s W\) has rank two and \(W-p_1,W-p_2\) are independent by the rank in \(t\) and the distinct pins. Equivalently one can differentiate along derivations killing the common field, forcing both output coordinates to be algebraic over the compositum of that field and \(K\). For two curved first targets the argument with \(D_t\) is the same, using \((D_tW)^T(W-p_i)=(D_tq_i)^T(q_i-p_i)\).

Suppose first both pins are curved, hence \(E_1\ne E_2\). These relatively closed one-variable fields have intersection \(k\). Project \(w\) to \(F\otimes(K/k)\). Its first-side coefficient space lies in both \(f_i E_i\) by (1), so has dimension at most one, since the ratio of any two nonzero members belongs to the intersection. It is nonzero by output dominance. We obtain
\[
 w=d(s)+f(s)g(t).
\]
The pair \(g,g^*\) is algebraically independent over \(k\). At either pin, expand the norm equation. The second-side coefficients of \((u_i-a_i)(v_i-b_i)\) lie in \(\langle1,g,g^*,gg^*\rangle\). Modulo constants on that side, independence of \(1,a_i,b_i\) implies \(u_i,v_i,u_iv_i\) all lie in this span. Thus \(u_i=\lambda+\alpha g+\beta g^*+\gamma gg^*\) with constant coefficients. In \(u_i v_i\) the coefficient of \(g^2(g^*)^2\) forces \(\gamma=0\), and then the coefficient of \(g^2\) forces \(\alpha\overline\beta=0\). The target is nonconstant, so it is a fixed similarity of \(g\), possibly reflected. For fixed \(s\) the map from this target to \(w\) is a similarity preserving distance to \(a_i\) identically on the plane. Comparing the quadratic and linear terms forces a rigid motion fixing \(a_i\), as required.

Suppose instead both first targets are curved. Their fields are distinct and intersect in \(k\). Projecting \(w\) to \((F/k)\otimes K\) and using (2) gives
\[
 w=f(s)g(t)+d(t)
\]
with \(f,f^*\) independent. For each \(i\), \(A_i\) has second-side coefficient space in \(g_i G_i\), which does not contain 1. Hence \(1,f,a_i\) must be dependent, since otherwise the term \(-a_i\) would put 1 in that space. Write \(a_i=\lambda_i f+\mu_i\) with \(\lambda_i\ne0\). Comparing the coefficients of \(ff^*\) and \(f\) in the norm identity gives
\[
 (g-\lambda_i)(g^*-\overline{\lambda_i})=|\lambda_i|^2,\qquad
 (g-\lambda_i)(d^*-\overline{\mu_i})=-\lambda_i(v_i-\overline{\mu_i}).
\]
If \(g\) is constant the second equation and its conjugate make \(d,d^*\) algebraically dependent because the first target is curved. This contradicts the output rank in \(t\). Otherwise the two circles with centres \(\lambda_i\) and radii \(|\lambda_i|\) contain the nonconstant image of \(g\). They coincide, so \(\lambda_1=\lambda_2\) and the pins differ by a constant translation.

## 4. One fully dominant index

It remains to consider a dominant pin and target at 2 together with at least one curved map at 1. For index 2 use the single-product classification of two-identities-20261215.md, §3. It cannot be split. For instance if pin 1 is curved, the first-side coefficient space of \(A_2\) is contained in \(f_1 E_1+k(a_1-a_2)\), of dimension at most two over \(E_1\) after taking the \(E_1\)-span. In the split case it would have the form \(f(L\otimes M)\) from two distinct conjugate relatively closed one-variable fields. Neither of them equals \(E_1\), which is invariant under conjugation. By the product dimension argument of that note, §4 its \(E_1\)-span has dimension at least \(\dim L+\dim M-1\ge3\). If target 1 is curved use the second-side coefficient space contained in \(g_1 G_1+k\), and the identical argument over \(G_1\).

Thus \(w=a_2+f g(r-c)\), \(ff^*=gg^*=1\), with \((r,c)=(u_2,a_2)\) or \((v_2,b_2)\). If \(g\) is constant the rigid motion conclusion follows. Suppose otherwise, so \(1,g,gr\) are independent. If pin 1 is curved, projecting modulo constants on the second side puts \(f,fc\) in \(f_1 E_1\). Thus \(c\in E_1\) and \(c^*\in E_1\), impossible by dominance at 2.

If target 1 is curved, write \(G=G_1\). The second-side coefficient space of \(A_2\) contains \(g,gr\), so \(g=\alpha+g_1\ell\) with \(\alpha\in k,\ell\in G\). Since \(g\) is nonconstant, \(\ell\ne0\). Expanding \(gg^*=1\) and using the independence of \(1,g_1,g_1^*\) over \(G\) forces \(\alpha=0\). Therefore \(gr=\beta+g\rho\) with \(\beta\in k,\rho\in G\). As \(A_1\in F\otimes(gG)\) and \(1\notin gG\), comparing coefficients gives
\[
 a_1=a_2+\beta f,\qquad A_1=f g(\rho-c).
\]
The resulting identity
\[
 (\rho-c)(\rho^*-c^*)=(u_1-a_1)(v_1-b_1)
\]
implies \(a_1\) is affine in \(c,c^*\). Indeed take three generic fixed \(t\)-samples with noncollinear first targets \(u_1\) and subtract the first sampled equation from the other two. This is an invertible linear system for \(a_1,b_1\), and the right sides are affine functions of \(c,c^*\). Thus \(a_1-a_2\) is affine in the independent pair \(a_2,b_2\) and has constant norm squared \(|\beta|^2\), forcing a constant translation. This exhausts the cases.

## 5. A single identity forces full rank in the target variable if the target is dominant

We give another route to the assertion in moving-centres-20261215.md, §2, requiring only one index. Let \(1,a,b\) be independent, \(u,v\) algebraically independent and \(w,w^*\in F\otimes K\) satisfy the norm identity. Then \(w,w^*\) are algebraically independent over \(F\).

Write \(L=\overline F,\ r=(u-a)(v-b),\ A=w-a\), so \(AA^*=r\). The element \(r\) is transcendental over \(L\). Suppose the conclusion fails. Since \(r\) belongs to the field generated by the two output coordinates over \(F\), \(A\) is algebraic over \(L(r)\). We prove it lies in \(L(r)\).

Represent \(K\) as a finite separable extension of \(k(u,v,z_1,\ldots,z_m)\) with a chosen primitive element. Localise the polynomial ring at one nonzero polynomial to make the minimal polynomial monic over this localisation and to express the finitely many second-side coefficient functions of \(A\) as polynomials in the primitive element over the localisation. For two different generic scalars \(v=c_1,c_2\in k\) and generic constants for the \(z\)'s, the denominator remains nonzero as a polynomial in \(u\). In each case choose a root of the specialised monic polynomial in an algebraic closure of \(k(u)\). This gives a homomorphism on the finite algebra in use, since all relations on the primitive element there are consequences of its monic minimal polynomial by polynomial division. Its image is contained in a finite extension \(N_j/k(u)\).

After extending the first field to \(L\), the image of \(r\) is \((u-a)(c_j-b)\), a nonconstant affine function of \(u\). The extension \(L(r,A)/L(r)\) embeds in each \(L N_j\) via the corresponding affine identification of the base variable. Indeed the minimal polynomial identity for \(A\) survives after clearing denominators, and nonzero polynomials in \(r\) remain nonzero. The specialised root of this irreducible polynomial defines an embedding.

Each \(N_j/k(u)\) has possible finite branch values in a finite set of constants in \(k\). For example one may use the poles of the coefficients and zeros and poles of the discriminant of a monic primitive polynomial. The same bound on branch values holds after extension to \(L\), by the same polynomial or the étale criterion. The base extension gives a field upon passage to fractions because \(k\) is algebraically closed. In the \(r\) coordinate the possible finite branch values therefore have the form
\[
 (d-a)(c_j-b),\qquad d\in k.
\]
The two lists are disjoint. Equality between one expression for each \(j\) would give a linear relation among \(1,a,b\) whose coefficient of \(a\) is \(c_2-c_1\ne0\). Ramification indices multiply in towers, so the field \(L(r,A)\) is unramified at every finite value of \(r\).

A finite extension of the rational function field over an algebraically closed field of characteristic zero unramified away from infinity is trivial. Indeed for its smooth projective model of degree \(d\) over the line, Riemann–Hurwitz gives \(2g-2\le-2d+(d-1)=-d-1\), forcing \(d=1\). This proves \(A\in L(r)\). Conjugation on \(F\) extends to \(L\), and together with conjugation on \(K\) it fixes \(r\). Thus \(A^*\) has the same order as \(A\) at \(r=0\), contradicting \(AA^*=r\). This proves the assertion.

## 6. Use for the two estimates

In either application three noncollinear pins suffice to recover \(w\) by subtracting squared-distance equations, with denominator only in the pin variables. Use three pin-target positions in the selection. The two-index result of §§1–4 applies to any two of them once separate dominance of \(W\) has been checked.

* If the repeated target itself is sparse, both generic ranks follow as in ten-centres-20261215.md, §3. It is enough to use the bounds there with the original large constants. The argument using ten curved targets is no longer needed.
* If all first targets are sparse, their projections are dominant. The rank in \(t\) follows by §5 above or moving-centres-20261215.md, §§1–2. If the rank in \(s\) is at most one, use the last four paragraphs of moving-centres-20261215.md, §4, from the specialisation to actual target tuples through the new \(T'\). This produces an identity satisfying the same hypotheses with a fixed plane equation on \(W\), contradicting the rank in \(t\) on that new product. Otherwise both ranks hold already.

The motion or translation contradictions still require the quantitative richness hypotheses on actual matched tuples, as before. A rigid motion multiplier initially defined on a dense open extends to actual pin tuples by subtracting the identities at two generic first targets and dividing by the nonzero difference of the inputs or their conjugates. This covers every actual tuple where the original recovery formula is regular. None of these arguments takes a finite list of isolated distance equalities to be a product identity without the separate extraction step.
