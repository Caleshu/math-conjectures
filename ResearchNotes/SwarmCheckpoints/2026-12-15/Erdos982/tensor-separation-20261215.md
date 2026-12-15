# Separating an infinitesimally moving distance identity by field operations

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working note, 15 December 2026. This supplies a second proof of the key assertion in free_targets.md, §5. It replaces the use of transversality on finite covers and divisors on compactifications by two formal derivatives and a linear-algebraic unit argument. The result here applies directly to the reconstruction used in effective-20261215.md.

## 1. Statement

Use an algebraically closed field \(k\) of characteristic zero and two finitely generated extension fields \(F,K\). Put \(R=F\otimes_k K\). Elements of \(R\) are finite sums of separated products, and \(R\) is a domain. Let \(a,b\in F\) and \(u,v\in K\) be algebraically independent in their respective pairs. Suppose \(A,B\in R\) satisfy
\[
 A B=(u-a)(v-b).                                                   \tag{1}
\]
Suppose that for some \(\alpha,\beta\in F^\times\),
\[
 \alpha B+\beta A\in(u-a,v-b)R.                                   \tag{2}
\]
Then, allowing interchange of the two factors on the right of (1), there are \(s\in F^\times,\ t\in K^\times\) with
\[
 A=st(u-a),\qquad B=(st)^{-1}(v-b).                               \tag{3}
\]

In the application \(k=\mathbb C\), \(F,K\) are the function fields of the two irreducible tuple varieties. The point \(w\) recovered by subtracting three squared-distance equations belongs to \(R\), since its only denominator involves the pin tuple and so belongs entirely to \(F\). With \(A=w-a,\ B=w^*-b\) the identity (1) is the distance condition. Differentiating it under a first-order deformation keeping \(w\) fixed gives (2) with \(\alpha=\dot a,\beta=\dot b\). These are nonzero by the infinitesimal reconstruction in audit-20261215.md. The four-coordinate reconstruction there has denominators from individual fields or constant parameters, so the differentiation is valid in \(R\).

## 2. Elementary field facts

Over an algebraically closed field \(k\), the tensor product of any two extension fields is a domain. Indeed, for hypothetical nonzero factors with product zero, take a finite collection of coefficients from the first field expressing them in a \(k\)-basis of the second. Specialise the finitely generated \(k\)-algebra of coefficients to \(k\) keeping a specified nonzero coefficient for each factor nonzero. Such a specialisation exists by the Nullstellensatz after inverting their product. The product would still vanish in the second field. This is impossible.

For \(M/L\) a finitely generated extension in characteristic zero, let \(L'\) be the relative algebraic closure of \(L\) inside \(M\). It is finite over \(L\). Indeed every finite subextension has degree bounded by the degree of \(M\) over a pure transcendental subextension with a fixed transcendence basis. The tensor \(M\otimes_{L'} W\) is a domain for **every** extension field \(W/L'\). To prove this embed \(W\) and an algebraic closure of \(L'\) in a common algebraically closed field. For any irreducible monic polynomial over \(L'\), a monic factor over \(M\) has coefficients algebraic over \(L'\), hence in \(L'\), so the polynomial stays irreducible. By the primitive element theorem and directed union \(M\otimes_{L'}\overline{L'}\) is a field. Base-changing further to the common algebraically closed field gives a domain by the preceding paragraph. Tensoring by a vector space preserves injections, so this suffices for \(W\) too.

In particular for two finitely generated extensions \(M,N\) of a common field \(L\) the tensor \(M\otimes_L N\) is a finite product of domains. Indeed let \(L_M,L_N\) be their relative algebraic closures of \(L\). Then
\[
 M\otimes_L N
 = M\otimes_{L_M}(L_M\otimes_L L_N)\otimes_{L_N} N .
\]
The middle tensor is a finite product of fields by separability. Each factor stays a domain after tensoring first with \(M\) and then with \(N\), embedding into the corresponding tensor with a fraction field where needed. We call the resulting domain factors the branches over \(L\). Their only labels are the field factors of the indicated middle tensor.

## 3. Compatibility of the two sets of branches

The quotient \(R/(u-a)\) identifies with \(F\otimes_{k(a)}K\), using \(a=u\) to identify the two copies of the rational function field. Equality for the generator forces equality for all rational functions of it because nonzero elements of each field are already units. Similarly \(R/(v-b)\) uses \(k(b)\), and \(R/(u-a,v-b)\) uses \(k(a,b)\), with the identifications \(a=u,b=v\). All three quotients are reduced by §2. By (1) and (2) both \(A,B\) vanish in the last quotient, since each of their squares is zero there and the two scalars are units.

We need the following precise compatibility. For **any** one branch of the first quotient and **any** one branch of the second there is an evaluation \(E:R\to\Omega\) to a field factoring through both branches. It need not be injective on either branch.

Let \(F_a,F_b\) denote the relative algebraic closures in \(F\) of the indicated one-variable fields, and \(K_u,K_v\) the corresponding closures in \(K\). The selected first branch specifies compatible embeddings of \(F_a,K_u\) into an algebraic closure of \(k(a)\), by embedding the finite field factor labelling that branch. The selected second branch gives compatible embeddings of \(F_b,K_v\) into an algebraic closure of \(k(b)\). Place both algebraic closures in one sufficiently large algebraically closed field \(\Omega\) with \(a,b\) independent.

These prescriptions on \(F_a,F_b\) extend simultaneously to an embedding of \(F\) into \(\Omega\). Indeed \(F_a\otimes_k F_b\) is a domain by §2. Localising at the nonzero polynomials in \(a,b\) gives a finite-dimensional domain over \(k(a,b)\), hence a field. Its natural maps to \(F\) and to \(\Omega\) both exist by the algebraic independence and are injective. One extends from this common field to \(F\) by a transcendence basis and algebraic closure. The same argument applies to \(K_u,K_v\) and \(K\). The two resulting field maps induce the required evaluation \(E\). They choose exactly the prescribed factors of each middle tensor, which proves the compatibility.

## 4. Two mixed derivatives

On each branch over \(a=u\), at least one of \(A,B\) vanishes identically, and likewise on each branch over \(b=v\), by (1) and the domain property. We show that **the same factor cannot vanish on one branch from each family**.

Choose commuting \(k\)-derivations \(D_u,D_v\) of \(K\) with the indicated action on \(u,v\). Use a transcendence basis containing \(u,v\), differentiating the corresponding rational function field and extending uniquely by separability. Their commutator is zero by uniqueness. Extend both to \(R\) fixing \(F\).

Suppose for instance that \(A\) vanishes on one branch of each quotient. The derivative \(D_v\) preserves \((u-a)\), so it descends to that quotient and preserves each branch kernel. Indeed a derivation of a product of rings kills every idempotent \(e\) by differentiating \(e^2=e\), since \(2e-1\) is a unit. Thus \(D_v A\) vanishes on the chosen first branch. Similarly \(D_u A\) vanishes on the chosen second branch. Choose a common evaluation \(E\) from §3. We have
\[
 E(A)=E(B)=E(D_u A)=E(D_v A)=0 .
\]
Now apply \(D_uD_v\) to (1) **before evaluating**. Every term on the left vanishes under \(E\), whereas the right side becomes 1. This contradiction excludes the common choice of \(A\), and the same proof excludes \(B\).

Since both families are nonempty and any two opposite branches can be combined, all first branches choose the same factor, and all second branches the other. After the possible interchange, in \(R\) this gives \(A=(u-a)C,\ B=(v-b)D\). Equation (1) and the domain property yield \(CD=1\).

## 5. Units of a field tensor product

Here is a short proof that \(C\) is a separated product. Choose finite-dimensional \(k\)-spaces \(U,V\subseteq K\) containing the \(K\)-coefficients of \(C,D\) respectively. Write \(W\subseteq K\) for the span of all \(uv\) with \(u\in U,v\in V\), together with 1. In \(\mathbb P(U)\times\mathbb P(V)\) consider the closed set defined by \(uv\in k\cdot 1\), i.e. the vanishing of all components other than the scalar component in a fixed basis of \(W\). Under the Segre embedding the equations are linear. This projective closed set avoids the hyperplane where the scalar component also vanishes, since the product of two nonzero elements of \(K\) is nonzero. Hence it is finite by the projective dimension theorem, and all its geometric points are \(k\)-rational.

The pair \(([C],[D])\) defines an \(F\)-point of the same closed set by \(CD=1\) in \(F\otimes_k K\). Any field-valued point of this finite scheme is a \(k\)-point because \(k\) is algebraically closed. Thus \(C=st\) for \(s\in F^\times,t\in K^\times\), as required.

Finally in the real application \(B=A^*\), \(b=a^*,v=u^*\), so \(ss^*tt^*=1\). The factors \(ss^*,tt^*\) are reciprocal constants because they belong to the two separate fields in a tensor over \(k\). They are positive by evaluation on generic real smooth points, which exist by the selection of the varieties. Rescale \(s,t\) by reciprocal positive constants to make both unit on their real loci wherever defined. This is exactly the separation used in free_targets.md, §7.

This argument supplies the indicated step only. It does not address a possible exceptional order in the original conjecture.
