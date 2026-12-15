# Two dominant distance identities

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This strengthens six-exceptions-20261215.md. It gives a different proof requiring only two dominant identities for a common recovered target. No continuous variation, critical-point bound, Bézout count on the space of identities or rank-six argument is required. It is a result about identities on a product, with hypotheses much stronger than the existence of two isolated equalities in one polygon.

## 1. Statement

Work over \(k=\mathbb C\) with function fields \(F,K\) of irreducible complex varieties defined over the reals with dense real smooth points. Use \(*\) for conjugation in these real models, and put \(R=F\otimes_k K\). Write \(a_i,b_i=a_i^*\in F\), \(u_i,v_i=u_i^*\in K\), \(i=1,2\), and \(w,w^*\in R\). Suppose
\[
 (w-a_i)(w^*-b_i)=(u_i-a_i)(v_i-b_i),\qquad i=1,2.                  \tag{1}
\]
Each pair \(a_i,b_i\) is algebraically independent over \(k\), and likewise each pair \(u_i,v_i\). Suppose \(a_1\ne a_2\).

**Claim.** Either \(a_2-a_1\) is a nonzero constant, or at some index
\[
 w=a_i+f_i(s)(u_i-a_i) \quad\text{or}\quad
 w=a_i+f_i(s)(v_i-b_i),\qquad f_i f_i^*=1,\quad f_i\in F.           \tag{2}
\]
In fact the second alternative gives the same type of rigid motion for the other index as well, allowing a change of orientation or multiplier.

The complex coordinates of a point are \(x+iy,x-iy\). Thus (2) represents a rotation or reflection fixing the corresponding pin, with the motion independent of \(t\). This has the rich-motion consequence of free_targets.md, §7 when the hypotheses are realised by many polygon tuples.

In the proof, the coefficient space of an element of \(F\otimes K\) on the \(K\) side is the least \(k\)-space \(V\subseteq K\) for which the element belongs to \(F\otimes V\). Equivalently, expand it using independent first factors and take the span of its second factors. Both coefficient spaces have the same dimension, the matrix rank of the tensor. We use the same definition for any two vector spaces over \(k\). An element of rank one will be called a pure tensor.

## 2. Splitting a single product in four one-variable fields

Suppress the index. Set \(P=u-a,\ Q=v-b\), and for now write
\[
 A B=P Q,\qquad A,B\in F\otimes K.
\]
Use \(F_a,F_b,K_u,K_v\) for the relative algebraic closures of \(k(a),k(b),k(u),k(v)\) inside the indicated fields. Each is a finite extension of its one-variable field. The natural maps \(F_a\otimes F_b\to F\) and \(K_u\otimes K_v\to K\) are injective by independence. For example the first tensor is a domain, and localising at the nonzero polynomials in \(a,b\) produces a finite-dimensional domain over \(k(a,b)\), hence a field, which maps to \(F\).

We claim that
\[
 A=f g C D,\qquad f\in F^\times,\quad g\in K^\times,\quad
 C\in F_a\otimes K_u,\quad D\in F_b\otimes K_v,                      \tag{3}
\]
where \(C,D\) divide \(P,Q\) in their respective two-field tensors.

### 2.1 Assignment to branches

Use the elementary field facts of tensor-separation-20261215.md, §2, including the following two. Over an algebraically closed field a tensor product of extension fields is a domain. For a finitely generated field extension \(M/L\) in characteristic zero, with \(L\) relatively algebraically closed in \(M\), the tensor \(M\otimes_L W\) is a domain for every field extension \(W/L\). The latter follows by first tensoring with an algebraic closure of \(L\), using separability and the fact that a monic factor over \(M\) of a monic polynomial over \(L\) has algebraic coefficients over \(L\), and then extending the algebraically closed base.

The quotient \(R/(P)=F\otimes_{k(a)}K\) identifies \(a=u\). It is a finite product of domains indexed by the field factors of
\[
 F_a\otimes_{k(a)}K_u.
\]
Indeed this middle tensor is a finite separable algebra, and tensoring each factor on the two sides first with one ambient field and then the other gives a domain, using the preceding facts and embedding into a fraction field if needed. Call its domain factors branches. The analogous statement holds for \(Q\).

The element \(Q\) is nonzero on every branch of \(P\). For example the derivation of \(K\) differentiating \(v\) while fixing \(u\) exists by extending a transcendence basis. Extend it to \(R\) fixing \(F\). It descends modulo \(P\) and preserves every factor, since a derivation kills all idempotents. It takes \(Q\) to 1. Similarly \(P\) is nonzero on every branch of \(Q\). In particular
\[
 (P)\cap(Q)=(P Q)
\]
by reducing a multiple of \(Q\) modulo \(P\).

At any branch of \(P\), exactly one of \(A,B\) vanishes. Their product vanishes, and if both vanished, differentiating \(AB=PQ\) in \(u\) before reducing to that branch would give \(0=Q\). The same applies at \(Q\). Thus \(A\) and \(B\) partition each family of branches. Two factorizations with the same assignments differ by a unit of \(R\). Indeed if \(A'B'=PQ\) has the same assignments then \(AB',A'B\) both belong to \((P)\cap(Q)\). Hence \(A/A'\) and its inverse both belong to \(R\).

Every unit of a tensor of two fields over \(k\) is a pure tensor. A proof from tensor-separation-20261215.md, §5 is as follows. For a unit and its inverse take finite-dimensional coefficient spaces \(U,V\) on the second side. In \(\mathbb P(U)\times\mathbb P(V)\) the condition that the product of representatives be scalar defines a closed set. In the Segre embedding it misses the hyperplane where that scalar coefficient too vanishes, by the field property. Thus this set is finite by the projective dimension theorem. Its points over the first field come from \(k\), proving the assertion. This works also when the first field is an arbitrarily large algebraically closed extension of \(F\).

### 2.2 Descent

Let \(F_0=F_aF_b,\ K_0=K_uK_v\) be the composita. Embed \(F\) into a sufficiently large algebraically closed \(\Omega\) by two embeddings agreeing on \(F_0\). The two images of \(A\) in \(\Omega\otimes_k K\) have identical branch assignments. Indeed modulo \(P\) the new branches are indexed by the field factors of \(\Omega\otimes_{k(a)}K_u\), as before using regularity of \(K/K_u\). Each such factor picks the same primitive idempotent of \(F_a\otimes_{k(a)}K_u\) for the two embeddings, since they agree on \(F_a\). Thus the assigned factor vanishes there in both images. The assignment is still exclusive by the derivative argument, and the same reasoning modulo \(Q\) uses agreement on \(F_b\).

Consequently the two images differ by \(h(\Omega)\ell(t)\), with \(h\in\Omega^\times,\ \ell\in K^\times\). Their coefficient spaces on the \(K\) side agree, since both embeddings preserve \(k\)-linear independence. Thus multiplication by \(\ell\) preserves a fixed finite-dimensional nonzero \(k\)-space. This forces \(\ell\in k\), for instance by taking the powers of \(\ell\) applied to a nonzero member. It follows that in an expansion of \(A\) in a fixed basis of its \(K\)-coefficient space, the ratios of all nonzero coefficients in \(F\) lie in \(F_0\). Indeed any element outside \(F_0\) can be separated by two such embeddings, by a transcendence basis extension or by separability.

Interchanging the roles of \(F,K\) gives the same conclusion on the other side. Dividing by a nonzero first coefficient and a nonzero second coefficient we have \(A=f g A_0\), \(A_0\in F_0\otimes K_0\). Also \(B_0=f g B\in F_0\otimes K_0\). To see this expand \(R\) as a free module over \(F_0\otimes K_0\) using vector space bases of \(F/F_0,K/K_0\) containing 1. All off-scalar coefficients of \(B_0\) vanish since \(A_0 B_0=P Q\) belongs to the scalar summand and multiplication by \(A_0\) is injective.

### 2.3 Specialisation

View \(F_0\) as the fraction field of \(F_a\otimes F_b\) and \(K_0\) similarly. In the finite expressions for \(A_0,B_0\), generically specialise the \(F_b,K_v\) variables at \(k\)-points to retain \(F_a,K_u\), keeping \(Q\) a nonzero constant. This gives \(C,C'\in F_a\otimes K_u\) with \(CC'=P\) after absorbing that constant into \(C'\). The assignments at every branch of \(P\) are those of \(A_0,B_0\).

Here are details justifying the last assertion. Clear the finitely many denominators of those expressions by elements of \(F_a\otimes F_b\) and \(K_u\otimes K_v\) separately. Modulo each field factor of \(F_a\otimes_{k(a)}K_u\) the cleared vanishing identity for the assigned side already holds in the tensor of that field factor with \(F_b,K_v\) over \(k\). This tensor injects into the corresponding domain branch of \(R/(P)\) by the two independence maps and by flatness of vector spaces over \(F_a\) and \(K_u\). Equivalently, tensor the injections \(F_b\otimes_k F_a\hookrightarrow F\) and \(K_u\otimes_k K_v\hookrightarrow K\) on either side of that field factor. Specialisation preserves the cleared vanishing. The denominators specialise to nonzero elements of \(F_a,K_u\) for generic choices, hence are units on all branches. These simultaneous specialisations exist by taking the finitely many occurring coefficient functions on nonempty opens of the two curves over the algebraically closed field. Both sides cannot vanish on a branch because \(CC'=P\) and one may differentiate in \(u\).

The same procedure with the other two variables gives \(D,D'\in F_b\otimes K_v\), \(DD'=Q\), with the assignments at \(Q\) of \(A_0,B_0\). At \(P\), neither \(D\) nor \(D'\) vanishes on any branch since \(Q\) does not. Likewise \(C,C'\) are nonzero on the branches of \(Q\). Now \(CD,C'D'\) have the same assignments as \(A_0,B_0\). Their unit discrepancy separates by §2.1, proving (3).

## 3. Consequences for one real distance identity

Return to \(A=w-a,\ B=A^*,\ b=a^*,\ v=u^*\). If all branches of \(P\) are assigned to \(A\) then all branches of \(Q\) are assigned to \(B\) by conjugation, and conversely with \(A,B\) exchanged. In either case the unit argument gives
\[
 w=a+f(s)g(t)(r-c),\qquad
 (r,c)=(u,a)\ \text{or}\ (v,b),\qquad ff^*=gg^*=1.                \tag{4}
\]
Indeed the product of the two unit norms is 1, so both norms are reciprocal constants, positive by the real smooth loci. Rescale the factors. Call this case simple. The coefficient rank of \(A\) is two.

Otherwise \(P\) and \(Q\) each have branches of both types. Call this the split case. In (3), both \(C\) and \(D\) then have ranks \(p,q\ge2\), since neither is a unit, and a pure nonzero tensor of fields is a unit. Their coefficient spaces lie in the respective one-variable fields. By the independence injections in §2 their product has rank \(p q\). In more detail, write bases of the coefficient spaces of \(C\) on the two sides as \(\{x_\alpha\},\{X_\alpha\}\) so \(C=\sum x_\alpha X_\alpha\), and similarly \(D=\sum y_\beta Y_\beta\). Both lists of products \(\{x_\alpha y_\beta\}\), \(\{X_\alpha Y_\beta\}\) are independent. Thus the two coefficient spaces of \(A\) are
\[
 U=f(L\otimes M)\subset F,\qquad V=g(H\otimes J)\subset K,        \tag{5}
\]
where \(L\subset F_a,\ M\subset F_b,\ H\subset K_u,\ J\subset K_v\), with dimensions \(p,q,p,q\) respectively. We identify each tensor with its image under multiplication in the indicated field. Viewed over \(K\) in the two factors of \(U\) after removing \(f\), the element \(A\) is a pure tensor, since it is \(g CD\). The same is true over \(F\) in the two factors of \(V\) after removing \(g\). This refers to the two internal factors of the indicated coefficient space, not to the rank of \(A\) in \(F\otimes K\).

We need one more property of \(V\). The element \(gg^*\) is a nonzero separated product of an element of \(K_u\) and an element of \(K_v\). In fact in \(AB=PQ\), specialise \(s\) generically. The factors \(C,D^*\) are now nonzero elements of \(K_u\), the factors \(D,C^*\) of \(K_v\), and \(P,Q\) are in the two respective fields. The factors \(f,f^*\) specialise to nonzero scalars. The claim follows by division. Consequently if \(1\in V\), then \(1/g\in H\otimes J\) is a pure tensor. Indeed \(1/g^*\in K_u\otimes K_v\) also, and their product is a unit in that tensor of fields. Hence \(1/g\) is a unit and separates by §2.1. Its factors must lie in \(H,J\) up to scalar by the definition of the coefficient spaces.

## 4. A lemma comparing two products of function spaces

Let \(M_0\) be a finitely generated field over \(k\) with the real involution as before. For \(i=1,2\) let \(E_i,E_i^*\) be distinct conjugate one-variable subfields relatively algebraically closed in \(M_0\). For nonzero \(g_i\in M_0\) consider spaces
\[
 V_i=g_i(H_i\otimes J_i),\qquad H_i\subset E_i,\quad J_i\subset E_i^*,
 \qquad \dim H_i=p_i\ge2,\quad \dim J_i=q_i\ge2.
\]
If \(V_1\subseteq V_2\) with codimension at most one, then \(V_1=V_2\). Moreover the two internal tensor structures agree up to swapping factors and rescaling them by one-variable functions. In particular they have the same pure tensors after any field extension of \(k\).

**Proof.** Any two different relatively closed one-variable fields here are algebraically independent, in the sense that the multiplication map on their tensor over \(k\) is injective. Indeed dependence would make each element of either algebraic over the other field, forcing equality by relative closure. The injection in the independent case follows by localisation as in §2.

Choose \(E=E_2\) or \(E_2^*\) so that the \(E\)-span of \(V_2\) has dimension \(\min(p_2,q_2)\), by absorbing the larger factor into \(E\). If neither \(E_1\) nor \(E_1^*\) equals \(E\), the \(E\)-spans of \(H_1,J_1\) have dimensions \(p_1,q_1\) by the preceding independence. Their products span at least \(p_1+q_1-1\) dimensions over \(E\). To prove this extend scalars from \(E\) to its algebraic closure. The extended ambient algebra is a domain by relative closure and the field fact of §2.1. The kernel of the product map on the tensor of the two extended spaces therefore misses the projective Segre variety of dimension \(p_1+q_1-2\). The projective dimension theorem gives the stated lower bound. But
\[
 \min(p_2,q_2)\le\sqrt{p_1 q_1+1}<p_1+q_1-1
\]
since \(p_1,q_1\ge2\). This contradicts the inclusion.

The two unordered field pairs therefore agree by conjugation. Interchange factors if necessary. For nonzero \(x\in H_1,y\in J_1\), the element \((g_1/g_2)xy\) lies in \(H_2\otimes J_2\). Dividing by the pure tensor \(xy\) shows \(g_1/g_2\) lies in \(E_1\otimes E_1^*\). Write it as \(\sum_{\ell=1}^r a_\ell b_\ell\) with independent lists in the two fields. For every such \(x,y\) the lists \(a_\ell x,b_\ell y\) remain independent on each side. Therefore \(a_\ell H_1\subseteq H_2,\ b_\ell J_1\subseteq J_2\). So \(p_1\le p_2,\ q_1\le q_2\), and the codimension condition forces both equalities since all dimensions are at least two. Now \(a_\ell/a_1\) preserves the nonzero finite-dimensional space \(H_1\), so is scalar and \(r=1\). This proves the lemma.

## 5. Two split identities are impossible

Write \(A_i=w-a_i\) with coefficient spaces \(U_i,V_i\) as in (5). Their difference is a nonzero member of \(F\otimes k\). In particular \(V_1+k=V_2+k\). A simple index and a split index cannot coexist, because their ranks would be two and at least four, whereas adding a pure tensor changes rank by at most one.

Suppose both indices are split. First suppose \(1\in V_1\), after possibly relabelling. Then \(V_2\subseteq V_1\) with codimension at most one. By §4 the spaces and their internal tensor structures agree. In this common product space over \(F\), both \(A_i\) are pure by §3. Their difference \((a_2-a_1)\cdot1\) is pure by the final assertion of §3. If two rank-one matrices have a nonzero rank-one difference, they share a row factor or a column factor with that difference, as follows at once by restricting to the spans of the two factors on each side. Here the corresponding line for 1 is defined over \(k\). Thus \(A_1\) lies over \(F\) in a proper \(k\)-subspace of \(V_1\) given by fixing one factor line. This contradicts the definition of its coefficient space.

It remains to consider \(1\notin V_1,V_2\). Projecting \(K\) to \(K/k\) is injective on each \(V_i\), so projecting the two \(A_i\)'s preserves their entire \(F\)-side coefficient spaces. The projected tensors coincide. Hence \(U_1=U_2=U\), and by §4 the internal tensor structures on \(U\) agree. Over \(K\) the two \(A_i\)'s are pure tensors in that structure. Their difference \(D_0=a_2-a_1\) is a nonzero member of \(U\) over \(k\), of matrix rank at most two. Rank one again fixes a factor line for \(A_1\) and contradicts its coefficient space. In rank two, the row and column spaces of the difference are exactly the spans of the two corresponding factors of \(A_1,A_2\) over \(K\). These spans are defined over \(k\) by \(D_0\). Thus full coefficient space forces both factor dimensions to be two. In common \(k\)-bases, \(D_0\) is then an invertible two-by-two matrix and \(A_2=A_1-D_0\). Expanding \(\det(A_1-D_0)=\det A_1=0\) gives
\[
 \operatorname{tr}(\operatorname{adj}(D_0)A_1)=\det D_0\ne0.
\]
The entries of \(A_1\) in these bases belong to \(V_1\), so \(1\in V_1\), a contradiction. This exhausts the split case.

## 6. Two simple identities

Both have (4). If either \(g_i\) is constant then (2) follows upon absorbing it in \(f_i\). Moreover \(V_i+k\) has dimension two in this case, which forces the other one also to be constant by the dimension calculation below.

Suppose both \(g_i\) are nonconstant. For each \(i\) the common space \(V_i+k\) is spanned by \(1,g_i,g_i r_i\) and has dimension three. Indeed \(f_i,f_i c_i\) are independent, and a dependence among the three displayed generators would make \(r_i,r_i^*\) both rational in \(g_i\), since \(g_i^*=1/g_i\). This is impossible. If \(g_1,g_2\) are nonproportional then \(1,g_1,g_2\) are independent. In fact a nonconstant affine function of \(g_1\) with norm one must be proportional to \(g_1\), by expanding the norm. Writing \(g_1 r_1=\lambda+\mu g_1+\nu g_2\) and the analogous formula with indices reversed, the coefficients \(\nu,\nu'\) are nonzero. The coefficient of \(g_1\) in \(w\) gives \(f_1(\mu-c_1)=f_2\nu'\). The right side has constant norm squared while the left does not, by independence of \(c_1,c_1^*\).

Thus by rescaling we can take \(g_1=g_2=g\). Write \(g r_2=\lambda g r_1+\mu g+\nu\) with \(\lambda\ne0\). Comparing coefficients in (4) gives
\[
 f_1=\lambda f_2,\qquad c_2=\lambda c_1+\mu,\qquad a_1=a_2+\nu f_2 .
\]
In particular \((a_1-a_2)(b_1-b_2)=|\nu|^2\). If the orientations in (4) differ, then \(a_2=\lambda' b_1+\mu'\) with \(\lambda'\ne0\), impossible by the coefficient of \(a_1^2\) in that product and independence of \(a_1,b_1\). If the orientations agree then \(a_2=\lambda' a_1+\mu'\), forcing \(\lambda'=1\) by the coefficient of \(a_1b_1\). Thus \(a_2-a_1\) is a nonzero constant, as claimed.

## 7. Scope and checks

For an independent verification of the less sharp seven-index conclusion, use six-exceptions-20261215.md with tensor-separation-20261215.md, which bypass §§2–5 above. The example
\[
 a=x^2,\ b=y^2,\ u=z^2,\ v=t^2,\quad
 w=x^2+(z-x)(t+y),\quad w^*=y^2+(t-y)(z+x)
\]
with \(x^*=y,z^*=t\) has one genuinely split identity. Thus it is the comparison, not a claim of automatic separation of a lone product, that is needed.

For the sparse-target application in moving-centres-20261215.md, a product with six nonlinear pin maps, six dominant first-target maps, and the same generic noncollinearity assumptions suffices. The initial three pins recover \(w\) in \(R\). Either there are two dominant pins and the present result applies, or there are five pins with image in curves and the cited rank and specialisation argument applies. Use the original motion and translation contradictions, extending the multiplier in (2) to actual tuples by subtraction at two fixed generic target samples as in free_targets.md, §7. None of this forces an independent product from an arbitrary small polygon. The previous large-order cutoff can be left unchanged.
