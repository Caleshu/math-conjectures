# Repeated distances at vertices away from low-degree curves

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft, 13 December 2026. This is a proposed inverse estimate for [Erdős problem 982](https://www.erdosproblems.com/982). It is asymptotic. In particular it supplies no finite cutoff for the conjecture. No assertion of priority or independent review is intended.

## 1. The estimate

Let \(P\) be the \(n\) vertices of a strictly convex polygon and \(A\subset P\). Work along a sequence with \(n\to\infty\) and assume
\[
 \max_{\deg F\le d,\ F\ne0}|\{p\in A:F(p)=0\}|=o(n)
 \quad\hbox{for every fixed }d, \tag{1}
\]
where \(F\) ranges over real plane polynomials. Coefficients may change with \(n\).

Choose a supporting unit tangent \(\tau_x\) in the counterclockwise sense at each vertex, with outward normal \(\nu_x\). Fix \(\epsilon>0\). Then the number of ordered pairs \(p,x\in A,\ p\ne x\) satisfying both
\[
 |(x-p)\cdot\tau_x|\ge\epsilon |x-p|,
 \qquad
 |p-x|=|p-y|\text{ for some }y\in P\setminus\{p,x\}
 \tag{2}
\]
is \(o(n^2)\). The other target \(y\) is unrestricted. A useful feature is that the conclusion concerns the incidence of a target in a repeated class, irrespective of the size of that class.

We first give a geometric and a rank-counting reduction. Then we prove the required algebraic assertion concerning reconstruction from many pins.

## 2. Rich rigid motions

Under (1), for any fixed \(c>0\) there are \(o(n)\) distinct Euclidean isometries \(g\) such that \(|g(A)\cap P|\ge cn\).

First, for all \(P\) there are \(O_c(n)\) isometries taking at least \(cn\) points of \(P\) into \(P\). They preserve or reverse the cyclic order of the matched subsets by convexity. Of consecutive matches in cyclic order at least \(cn/2\) have both index gaps at most \(4/c\), since on each side the gaps sum to \(n\). There are \(O_c(n^2)\) choices for a short ordered pair on each side combined. Two distinct points and their images specify at most two isometries, proving the estimate.

Also, for any fixed orthogonal linear part, just \(O_c(1)\) of these rich isometries are possible. Two images of \(P\) by such different maps share at most two points. Indeed any prescribed nonzero vector occurs at most twice as a directed difference of vertices. In coordinates with this vector horizontal, only the two endpoints of a horizontal slice can realise the difference. The slice width is concave in the height. Three occurrences at a common width force equality in the concavity inequality for the middle occurrence, making the three left endpoints collinear. This proves the claim. Cauchy–Schwarz, applied to incidences in \(P\) with the images of size at least \(cn\), now gives the bound on multiplicity of the linear part.

Suppose there are \(\gg n\) such maps with sources in \(A\). Keep one orientation, composing on the left by a fixed reflection if necessary, with target polygon \(P'\) equal to \(P\) or its reflection. Denote the resulting set of direct isometries by \(G\), so \(|G|\asymp n\). Counting pairs with a common image point in \(P'\) shows that \(\gg n^2\) ordered pairs \(g,h\in G\) have \(|g(A)\cap h(A)\cap P'|\gg n\). Their products \(g^{-1}h\) take \(\gg n\) points of \(P\) to \(P\), so there are only \(O(n)\) such products.

Apply the noncommutative Balog–Szemerédi–Gowers theorem in the form of [Tao, *Product set estimates for non-commutative groups*, Theorem 5.4(ii) to (iv)](https://arxiv.org/pdf/math/0601431), to \(G^{-1},G\) in the discrete group of direct plane isometries. There is a symmetric approximate group \(H\), with \(|H^j|=O_j(n)\) for each fixed \(j\), and a translate of \(H\) containing \(\gg n\) elements of \(G\). We may take a left translate, inverting the first conclusion or conjugating \(H\) if needed.

There are \(\gg n\) different linear parts in \(H\). Each \(H^j\) contains just \(O_j(1)\) translations, since multiplying these by one representative in \(H\) of each linear part gives distinct elements of \(H^{j+1}\). The commutator of any two elements of \(H\) is a translation in \(H^4\). A nonzero one, conjugated by the elements of \(H\), would give \(\gg n\) distinct translations in \(H^6\). Thus all elements of \(H\) commute. As \(H\) contains a nontrivial rotation they fix its centre \(O\).

The \(\gg n\) retained maps in the translate therefore all send \(O\) to one common point \(O'\). Each image point other than \(O'\) has possible sources on a single circle about \(O\), numbering \(o(n)\) uniformly by (1). Each such source and image determine a unique direct isometry carrying \(O\) to \(O'\). The matches at \(O\) contribute only \(O(n)\) more. The total number of matches is \(o(n^2)\), a contradiction.

## 3. From many repeated distances to one shared target in short blocks

Suppose (2) holds for at least \(c n^2\) ordered pairs. Use the cyclic order on \(A\) for pins and first targets. At each pin \(p\) sort all \(n\) points of \(P\) by distance, including \(p\), breaking ties by a fixed ordering of \(P\). Write \(r_p(x)\) for the resulting rank.

Within each tied class of size at least two choose disjoint adjacent pairs in this sorted list, orienting them as \((x,y)\) so the first target satisfies (2) and omitting pairs where neither target qualifies. We can retain at least one quarter of the original incidence count. The two possible parities of adjacent matching cover every member at least once between them, and orienting a pair loses at most a factor of two. In particular any retained target appears at most once at a given pin and \(|r_p(x)-r_p(y)|=1\).

Fix a large constant integer \(L\), to be chosen last. Partition the cyclic list of \(A\) into disjoint blocks of \(L\) vertices, ignoring a final incomplete block at a cost \(O(Ln)\) in the retained triples. Write \(p_0\) for the first pin of the block of \(p\).

* Over consecutive pins in \(A\) around the boundary, the sum of the changes in rank \(\sum_z |r_p(z)-r_{p'}(z)|\) is \(O(n^2)\) in total. For each pair of targets their comparison changes at most a constant number of times, by intersection with their perpendicular bisector and fixed tie breaking. The sum of absolute rank changes between two permutations is at most twice their inversion count, by adjacent interchanges. Thus
\[
 \sum_p\sum_{z\in P}|r_p(z)-r_{p_0}(z)|=O(Ln^2).
\]
Using disjointness of the retained pairs, we may discard \(O(n^2/K)\) triples and assume that each of \(x,y\) changes rank by at most \(KL\) in moving from \(p\) to \(p_0\), with \(K\) a large constant.

* For a fixed first target \(x\), the directions of \(p-x\) are monotone through an angle less than \(\pi\) along the boundary cut at \(x\). Discard the block containing \(x\) and those blocks with directional variation at least \(\epsilon/2\) in radians. This costs \(O_\epsilon(Ln)\) triples over all \(x\). The retained \(x\) satisfies \(|(x-p_0)\cdot\tau_x|\ge(\epsilon/2)|x-p_0|\).

* For a fixed \(p_0\), targets satisfying the last condition split in boundary order into \(O_\epsilon(1)\) lists of strictly monotone distance from \(p_0\). To see this, cut at \(p_0\). Both the supporting tangent direction and the direction of \(x-p_0\) admit monotone lifts on this open boundary chain, with total changes at most \(2\pi,\pi\) respectively. Subdivide each angular range into bins of width at most \(\epsilon/10\). Along the chain the two bin indices change only \(O_\epsilon(1)\) times. Between two eligible targets in one bin pair, all intervening edge tangents and radial directions stay between the endpoint values. Thus the derivative of distance along every intervening edge has a fixed nonzero sign, using the Lipschitz bound for cosine. This proves the claim. It follows that, summed over the disjoint first-target blocks, the rank spans at \(p_0\) of eligible targets in those blocks total \(O_\epsilon(n)\). Blocks crossing a list boundary contribute at most \(n\) each, and all other spans telescope within each list.

Discard each pair of blocks for which this rank span exceeds \(KL\). There are \(O_\epsilon(n^2/(KL^2))\) such pairs of blocks, each contributing at most \(L^2\) retained triples. Choose \(K\) large enough depending on \(c,\epsilon\). For all sufficiently large \(n\) at least \(c' n^2\) triples remain, for a constant \(c'>0\) independent of \(L\). In a pair of blocks the ranks at \(p_0\) of all second targets \(y\) then belong to one interval of length at most \(5KL+2\), by the two rank comparisons and adjacency at \(p\).

There are \(\gg_{c,\epsilon} n^2/L^2\) pairs of blocks with \(\gg_{c,\epsilon} L^2\) triples. In each, some one second target \(y\) occurs at \(\gg_{c,\epsilon} L\) distinct pins. Fix any desired constant \(m\). For large enough fixed \(L\) and then large \(n\), by selecting \(m\) of these pins and passing to a common pattern, we obtain \(\gg_{c,\epsilon,L}n^2\) pairs of blocks with
\[
 |p_i-x_{j_i}|^2=|p_i-y|^2,\qquad i=1,\ldots,m. \tag{3}
\]
Here the \(p_i\) are distinct specified positions of the pin block, the \(x_{j_i}\) are specified positions of the target block, and \(y\) depends on the pair of blocks. Each \(y\) is distinct from every \(x_{j_i}\). All the tuples are drawn from disjoint blocks within each list. No restriction on the number of different second targets across different pairs of blocks has been imposed.

## 4. Algebraic independence of the two blocks

Use \(s,t\) for the entire tuples of pin and target coordinates. Put \(p_i=p_i(s)\) and \(q_i=q_i(t)=x_{j_i}\). Any first three pins uniquely determine \(y=w(s,t)\) from (3) by subtracting the first equation from the next two, yielding two independent linear equations in the coordinates of \(y\). This is a rational formula whose denominator depends only on \(s\), nonzero on all actual pin blocks by strict convexity. Substitution into the \(m\) equations and clearing denominators gives polynomial equations on pairs \((s,t)\). Their degrees are bounded.

We can pass to irreducible complex algebraic varieties \(S,T\) of bounded degree (bounds may depend on \(L\)) carrying \(\gg n^2\) of the original pairs, such that all these equations hold identically on \(S\times T\). The varieties can be taken defined over the reals with Zariski dense real points. Here and below this selection is made separately for each \(n\), with uniform complexity bounds.

Here is the selection argument. Start with the ambient spaces. If an equation fails identically on their current product, consider fibres in \(T\) above each \(s\). The sum over actual \(s\) of the edge counts from all pin blocks into the set of neighbours of \(s\) is the sum of squared target-block degrees, which is \(\gg n^3\) by Cauchy–Schwarz. If the \(s\) at which the equation is nonidentical on \(T\) supply at least half this sum, some such fibre cuts out a proper subvariety of \(T\) carrying \(\gg n^2\) edges from all pins. Otherwise the \(s\) at which the equation holds identically on \(T\) carry \(\gg n^2\) edges themselves, since the displayed sum over these \(s\) is at most \(n\) times their total degree. They lie in a proper subvariety of \(S\) given by evaluating at some fixed point of \(T\). In each case choose one irreducible component retaining a positive fraction by Bézout. The sum of the dimensions decreases. A component not invariant under conjugation can be intersected with its conjugate without losing real points. If it has no smooth real point, pass to its smaller singular locus, which has bounded complexity in these fixed dimensions and degrees. A smooth real point on a real irreducible variety yields a Zariski dense real analytic patch. Repeating the reductions gives the assertion.

Every \(p_i:S\to\mathbb C^2\) and \(q_i:T\to\mathbb C^2\) is dominant. Otherwise the closure of the projection is a proper plane set of bounded degree containing \(\gg n\) distinct points of \(A\), contrary to (1). The degree bound for linear projections follows by slicing with generic linear spaces. A complex polynomial on a plane can be replaced by the product with its conjugate if needed.

We have thus obtained rational identities on an independent product
\[
 |w(s,t)-p_i(s)|^2=|q_i(t)-p_i(s)|^2. \tag{4}
\]
Squared norms here are the algebraic extensions of the real squared norm. We will work with complex coordinates \(x+iy,x-iy\). For a rational function \(f\) defined using these coordinates, \(f^*\) denotes conjugation of its coefficients in the underlying real model. On real points \(f^*=\bar f\). The two complex coordinates of any of the dominant maps are algebraically independent over \(\mathbb C\). We also write \(w\) for the first complex coordinate of the reconstructed point. Its two coordinates are regular on a product of dense open subsets by the formula above.

## 5. Separating the factors of a moving decomposition

The following assertion is used on the product \(S\times T\). All functions on the individual factors are rational. Suppose there is a differentiable one-parameter variation, keeping \(w\) fixed, of an identity
\[
 (w-a)(w^*-b)=(u-a)(v-b),\qquad
 a=a(s),\ b=a^*(s),\ u=u(t),\ v=u^*(t). \tag{5}
\]
At the parameter value of interest assume the pairs \(a,b\) and \(u,v\) are each algebraically independent, and \(\dot a,\dot b\ne0\) as rational functions. The variation and its derivative may be given by rational formulas with differentiably varying coefficients, on suitable dense opens. Then
\[
 w=a+A(s)B(t)(r(t)-c(s)),\qquad (r,c)=(u,a)\text{ or }(v,b),\qquad
 AA^*=BB^*=1. \tag{6}
\]

### 5.1 How the divisors meet

We record a fact about the two equations \(u=a,\ v=b\). On products of suitably small Zariski open sets in the two factors, every component of the first divisor meets every component of the second over a generic pair of common values \((a,b)=(u,v)\). Both divisors are reduced and transverse at such points.

For detail, for each of \(a,b,u,v\) take the normal curve with function field the relative algebraic closure of the one-variable function field it generates in its ambient function field. These are finite extensions, since the ambient fields are finitely generated. Each map to the corresponding curve has geometrically integral generic fibre, by the regular-extension criterion in characteristic zero. Equivalently, in each case we first separate the finite cover of the value line and then take the geometrically integral fibres. This is the function-field form of [Stein factorisation](https://stacks.math.columbia.edu/tag/03GX).

Write \(C_a,C_b,C_u,C_v\) for these curves. Over generic \(a=u\) the components are indexed by those of \(C_a\times_{\mathbb A^1}C_u\), since after fixing the points on these two curves the remaining fibres have geometrically integral product. All components under consideration dominate the value line. One can remove the finite exceptional values of each of the individual maps, and on smooth opens the locus \(a=u\) has codimension one, whereas fixing both to a particular value has codimension two. The same applies to \(b=v\). For independent generic values of \(a,b\), select any prescribed component in each of the two curve fibre products. The chosen pair of points on \(C_a,C_b\) lifts simultaneously to \(S\), since \(S\to C_a\times C_b\) is dominant by independence of \(a,b\). The same holds on \(T\). The lifts can be chosen in any prescribed nonempty open of each individual variety. Generic smoothness and the independence of the two functions give transverse local equations. This establishes the fact, including when the fibres of the original one-variable maps are reducible.

### 5.2 Factor choice

Use opens where all functions and the variations' derivatives in (5) are regular, and \(\dot a,\dot b\ne0\). At any of the generic intersection points just described, (5) and its derivative give
\[
 (w-a)(w^*-b)=0,\qquad
 \dot a(w^*-b)+\dot b(w-a)=0.
\]
Thus both factors vanish there. Since the product is the product of two transverse local parameters, neither factor can vanish along both component divisors at this point. Consequently all components of \(u=a\) are assigned to just one of \(w-a,w^*-b\), and all components of \(v=b\) to the other. Indeed any component of the first family meets any component of the second.

If \(u=a\) is assigned to \(w-a\), the quotient \((w-a)/(u-a)\) has no mixed zeros or poles. If \(v=b\) is assigned to \(w-a\), the corresponding quotient is \((w-a)/(v-b)\). In each case it is a product of a rational function of \(s\) and one of \(t\). To see this, remove the boundary divisors on individual factors and compactify the second factor normally. For generic \(s\) the divisor of the quotient as a function of \(t\) is supported on a fixed finite set of boundary divisors. Its orders there are constant for generic \(s\), as is seen by taking the leading terms at their generic points. The ratio to a fixed generic specialisation then has trivial divisor on the normal projective variety, so is constant. This gives separation. The quotient times its conjugate is 1 by (5), so its two factors can be rescaled by a positive constant to give individual unit modulus on real points.

The precise two alternatives of (6), allowing for the reflected coordinate, are therefore
\[
 w=a+A(s) B(t)(u-a)
 \quad\hbox{or}\quad
 w=a+A(s) B(t)(v-b). \tag{7}
\]
In subsequent arguments we use (7), with each orientation treated separately.

## 6. Obtaining the variation uniformly

We explain why an absolute choice of \(m\) in (3) guarantees at least five moving decompositions of (4), or already contradicts Section 2. Crucially, the bound on the number of exceptions below does not depend on the degrees or dimensions of \(S,T\).

First, if for some index \(i\) the vectors \(w(s,t)-q_i(t)\) and \(w(s,t')-q_i(t')\) are identically parallel as \(s,t,t'\) vary, fix an actual pin block \(s\). Over all actual neighbours \(t\) in the selected pairs these differences are nonzero and parallel, and their perpendicular bisectors pass through \(p_i(s)\). Hence a single reflection maps the first targets \(q_i(t)\) to the corresponding second targets. For \(\gg n\) pin blocks there are \(\gg n\) different first targets, belonging to \(A\). Each reflection can be used by at most two of these pin blocks because its axis contains the distinct pins, contradicting Section 2. So we exclude this case.

Choose two generic real samples \(t_1,t_2\) of \(T\) and three generic real samples \(s_1,s_2,s_3\) of \(S\), simultaneously for the finitely many indices. The vectors \(w(s_\ell,t_j)-q_i(t_j)\) for \(j=1,2\) are independent for each \(i,\ell\), and the three \(p_i(s_\ell)\) are noncollinear for each \(i\), by dominance. Real samples exist by Zariski density. These auxiliary samples need not be actual blocks.

For a possible decomposition (4), the five plane points
\[
 c_j=q(t_j)\ (j=1,2),\qquad d_\ell=p(s_\ell)\ (\ell=1,2,3)
\]
give ten real parameters. They reconstruct \(p(s)\) as the intersection of the perpendicular bisectors of \(c_j,w(s,t_j)\) for \(j=1,2\). They reconstruct \(q(t)\) by subtracting pairs of the three squared-distance equations to \(d_\ell\) with corresponding known distances \(|w(s_\ell,t)-d_\ell|\). Both procedures use just two-by-two linear systems. Impose nonzero determinants at the indicated samples, consistency with the five samples, and the rational identity (4) for the reconstructed functions. All original \(m\) choices meet these conditions.

This is a semialgebraic set of absolutely bounded complexity in the ten parameters. Indeed each reconstruction and substitution has absolutely bounded degree in the parameters, treating the sampled functions and \(w\) as coefficients. For the rational identity, clear the denominators. A polynomial in the ten parameters of bounded degree with coefficients in the real function field of \(S\times T\) vanishes identically precisely when the scalar coefficients after expansion in a basis of their real span vanish. The number of scalar equations is at most the number of parameter monomials. In particular large degrees in \(s,t\) do not affect this complexity bound.

By smooth semialgebraic cell decomposition with bounds for fixed dimension and degree, there is an absolute \(C\) such that all but at most \(C\) points of this parameter set admit a differentiable arc through the point with nonzero tangent. For example, take a uniform \(C^1\) cell decomposition in the parameters, allowing the coefficients of the boundedly many equations to vary in a fixed-dimensional space. Only the zero-dimensional cells need be excepted. One can also stratify by taking smooth loci of complex irreducible components and passing to their smaller singular loci and conjugate intersections. The nonzero determinants are open conditions.

The nonzero tangent must move at least one of the \(d_\ell\), since all the \(c_j\) are differentiable functions of the \(d_\ell\) by the second reconstruction. Thus it gives \(\dot a,\dot b\ne0\) as rational functions. The original \(m\) parameter choices are distinct since the reconstructed pins at different positions of a block are distinct. For \(m\ge C+5\) at least five of them therefore satisfy (7).

## 7. Finishing the product argument

If in (7) any of these choices has constant \(B\), absorb it in \(A\). For fixed \(s\) the map \(q_i(t)\mapsto w(s,t)\) is an isometry fixing \(p_i(s)\), either a rotation or reflection. This remains true at actual sample blocks. Indeed the unit multiplier can be expressed as the ratio of differences of the outputs and of the inputs (conjugated when necessary) at two fixed generic \(t\)-samples with distinct inputs. This expression is regular wherever the original reconstruction of \(w\) is regular in \(s\), and the identities extend there by clearing denominators. For \(\gg n\) actual pin blocks this produces \(\gg n\) matches with first targets in \(A\). The isometry is not the identity since matched targets are distinct. A nonidentity isometry with a fixed point fixes at most two vertices, so Section 2 again rules this out.

Suppose then that each of the five choices has nonconstant \(B\). Let \(E\) be the complex linear span in the function field of \(T\) of 1 and the functions \(w(s,\cdot)\) for generic \(s\). For each choice write \(r=u,c=a\) or \(r=v,c=b\) as in (6). From (7),
\[
 E=\operatorname{span}_{\mathbb C}\{1,B,Br\}.
\]
Indeed \(A\) and \(Ac\) are linearly independent functions of \(s\), and \(Br\) cannot be a linear combination of 1 and \(B\), since then \(r,r^*\) would lie in the one-variable field generated by \(B\) with \(B^*=1/B\). The pair \(r,r^*\) is algebraically independent. Thus \(\dim E=3\).

There are at most two nonproportional nonconstant unit functions \(B\) occurring here. If \(B,B'\) are two such functions, \(1,B,B'\) are independent. A nonconstant affine function of \(B\) of unit modulus would have to be proportional to \(B\), by expanding its product with its conjugate. Now \(B,B'\) must be algebraically independent, since otherwise \(r,r^*\) would be in the field of transcendence degree one generated by them, using \(Br\in E\) and their reciprocal conjugates. A linear combination of \(1,B,B'\) of unit modulus can then have only one nonzero term, again by expansion of its product with its conjugate. This gives the asserted bound.

Among five choices two consequently have the same orientation and proportional \(B\)'s. Rescale so \(B\) is the same. Denote the two decompositions by unprimed and primed letters. Write \(Br'=\lambda Br+\mu B+\nu\) with constant complex coefficients, \(\lambda\ne0\). Comparing in the basis of \(E\) gives
\[
 A=\lambda A',\qquad c'=\lambda c+\mu,\qquad a=a'+\nu A'.
\]
If \(c=a,c'=a'\) then \(a'=\lambda a+\mu\), and if \(c=b,c'=b'\) then \(a'=\bar\lambda a+\bar\mu\). In either case \(a-a'\) has constant modulus since \(|A'|=1\). Dominance of \(a\) forces \(\lambda=1\), since otherwise the pin would lie on a circle or at a point. Thus \(a'-a\) is a fixed translation vector. This identity extends to the actual tuples and the vector is nonzero because the two positions in a block differ. It occurs \(\gg n\) times, impossible by the directed-difference bound in Section 2.

This contradiction proves (2) under (1).

## 8. A consequence for counting directions

For two distinct vertices of \(A\) set \(W(p,x)=1-\nu_p\cdot\nu_x\). If the first inequality of (2) fails then the unit vector \(u=(x-p)/|x-p|\) has \(u\cdot\nu_x>0\) and \(|u-\nu_x|\le2\epsilon\) for \(0<\epsilon<1/2\). Strict positivity follows from support and the failed inequality, which precludes a tangential chord. At \(p\), \(u\cdot\nu_p\le0\). Thus \(W(p,x)\ge1-2\epsilon\) for one such direction, and \(W(p,x)\ge2-4\epsilon\) when both directions fail. Summing gives an upper bound for the number \(J\) of ordered pairs failing the first inequality,
\[
 (1-2\epsilon)J\le\sum_{\{p,x\}\subset A} W(p,x)
 =\frac{|A|^2-|\sum_{x\in A}\nu_x|^2}{2}
 \le |A|^2/2. \tag{8}
\]
By (2) all but \(o(n^2)\) of the remaining ordered pairs give singleton distances, even in the full set \(P\). Taking \(\epsilon\) arbitrarily small gives at least \(|A|^2/2-o(n^2)\) singleton incidences from \(A\) to \(A\). For a counterexample this is a severe restriction, but one must also account for all vertices outside \(A\).
