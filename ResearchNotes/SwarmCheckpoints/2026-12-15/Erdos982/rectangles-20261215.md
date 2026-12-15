# Exact rigidity from a finite rectangle of distance matches

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. This is a finite structural lemma for [Erdős 982](https://www.erdosproblems.com/982). Its hypotheses are stronger than the conjecture's hypothetical failure. All lists below are ordered for the equations and need not respect the polygon's cyclic order.

Let \(P_0,\ldots,P_{64}\), \(X_0,\ldots,X_{N-1}\), \(Y_0,\ldots,Y_{N+63}\) be three lists of vertices of a strictly convex polygon, each list internally without repetition. Assume \(N\ge132\), and for every \(0\le i\le64,\ 0\le j<N\) assume
\[
  X_j\ne Y_{j+i},\qquad |P_i-X_j|=|P_i-Y_{j+i}|. \tag{1}
\]
The lists may overlap if these conditions hold.

**Proposition.** In complex coordinates, after a similarity, the following alternatives exhaust the possibilities on the full \(X\) list and on \(2\le u\le N+61\) of the \(Y\) list.

* There are unit complex numbers \(a,b,\lambda\) with \(X_j=a\lambda^j,\ Y_u=b\lambda^{-u}\). Each pin lies on the line through zero of angle \(\arg(ab\lambda^{-i})/2\) modulo \(\pi\).
* There are unit complex numbers \(a,\lambda\) and \(b\ne0\) with
\[
 X_j=a\lambda^{2j}+b\lambda^j,\qquad
 Y_u=\bar a\lambda^{-2u}-\bar a b\lambda^{-u},\qquad
 P_i=\lambda^{-i}. \tag{2}
\]
At most one pin in (2) may instead be anywhere on the line \(\mathbb R\lambda^{-i}\), only when \(\lambda^{-i}=-\bar a b/\bar b\).

In particular a set with fewer than 64 cocircular vertices cannot contain these matches. Reversing or decimating target lists converts affine shifts \(h_0+d i\) with integral \(d\ne0\) to (1) on each sufficiently long progression of step \(d\). This proposition alone gives no guarantee of finding the required rectangle in a counterexample.

## 1. Recurrence and continuation

Write \(L(Z)=(|Z|^2,\operatorname{Re}Z,\operatorname{Im}Z)^T\) and \(U_i=(1,-2\operatorname{Re}P_i,-2\operatorname{Im}P_i)\). Let \(S\) shift the target index by one. The first six rows of (1) form a square system in \(L(X_j),L(Y_j)\) whose rows are
\[
  [U_i,\ -S^i U_i],\qquad 0\le i<6 .
\]
Its determinant is \(S^3 D(S)\). In the expansion by triples of rows the smallest and largest exponents are \(0+1+2=3\) and \(3+4+5=12\), each unique and with nonzero coefficient since any three pins are noncollinear. Thus \(D\) has degree nine and nonzero constant term. It is divisible by \((S-1)^3\), by adding corresponding columns.

Every cofactor has degree at most 12. Applying the adjugate at indices 0 to \(N-13\) gives the order-nine recurrence \(D(S)\) for both lifts at starts 3 through \(N-10\). On the entire interval \([3,N-1]\) both agree with unique real doubly infinite extensions obeying this recurrence. For every one of the 65 pins the expanded linear equation in the lifts holds on at least nine consecutive common indices and hence for all integer \(j\) of the extensions. Each extended lift still obeys its squared norm identity. Indeed a product of two scalar solutions satisfies a common recurrence of order at most 81, by tensoring the invertible order-nine companion matrix with itself and applying Cayley–Hamilton. The residual satisfies a recurrence of order at most 90 with nonzero constant term and vanishes on the known interval.

These extensions agree with the original \(X_j\) even for \(j=0,1,2\), by the three noncollinear pins \(i=3,4,5\) and the already known \(Y_{j+i}\). Each original \(Y_u\) with \(2\le u\le N+61\) has at least three witnesses among the now known \(X_j\), giving the same assertion. From here on the two letters denote the extensions.

The scalar sequences are sums of \(j^d\mu^j\) over nonzero characteristic roots. All roots used by either spatial coordinate have modulus one. Otherwise take the largest modulus \(\rho>1\) and largest polynomial degree \(d\) there. At base \(\rho^2\) and power \(j^{2d}\) the squared norm has a positive coefficient on at least one side, a sum of squares of moduli of leading coefficients in the two real coordinates, paired with their conjugates. No projection term contributes there. Comparisons for \(i=0,1\) give \(c_X=\rho^{2i}c_Y\), impossible. Reverse \(j\) to exclude moduli less than one. The same modulus conclusion holds for the lifts because they are actual squared norms and coordinates.

The largest spatial polynomial degree \(d\) is at most one. For \(d\ge2\), at base 1 the norm's leading \(j^{2d}\) coefficients must agree and be positive. The \(j^{2d-1}\) comparison now varies with \(i\) by translation, while no projection term can affect it. Thus all lifted degrees are at most two.

## 2. Reflection shifts

Call a shift \(i\) deficient if the real linear span of \(L(X_j)-L(Y_{j+i})\) over all integer \(j\) has dimension less than two. Its dimension is at most two by (1). A deficient shift gives a reflection \(F_i\) through a line containing \(P_i\) carrying every \(X_j\) to \(Y_{j+i}\). In fact all the differences of spatial points are parallel and the actual noncoincident pairs on the long common interval have the same perpendicular bisector through the pin. The reflection identity continues by the order-nine recurrence, since the constant sequence is also a solution.

Suppose \(i<k\) are deficient and put \(h=k-i\). The composition \(F_iF_k\) carries \(X_j\) to \(X_{j+h}\). It is a rotation of angle different from 0 and \(\pi\), since a translation, identity or half-turn is impossible on three consecutive step-\(h\) samples in our interval. The \(Y\) list has the inverse rotation step about the reflected centre. Write the two centres as \(C,E\). For each residue \(r\bmod h\) the two lists have respective radii \(R_r,T_r\). In (1), now for any shift \(l\), average over \(j=r+hm\) as \(m=1,\ldots,M\) and let \(M\to\infty\). The rotating vectors have zero mean. Consequently
\[
 |C-P_l|^2+R_r^2=|E-P_l|^2+T_{r+l}^2 .
\]
Averaging in \(r\) proves \(C=E\) by noncollinearity of the pins. Taking \(l=0,1\) next shows all radii are the same. At every pin different from this common centre, distinct matched points on the common circle must be related by reflection in the line from the centre through the pin. Each such reflection continues by recurrence. There are two consecutive such pins, giving a single rotation step on \(X\) and the inverse step on \(Y\). This proves the first alternative, including the line condition directly from the products \(X_jY_{j+i}\).

Assume henceforth that at most one shift is deficient.

## 3. Passing to analytic parameters without an unproved nonaliasing assumption

Let \(a_{\mu,k},b_{\mu,k}\) be the complex three-vector coefficients of the lifts at \(j^k\mu^j\), for \(0\le k\le2\). Comparing coefficients in the extended (1) gives rows
\[
  a_{\mu,k}-\mu^i\sum_{l\ge k}{l\choose k}i^{l-k}b_{\mu,l} \tag{3}
\]
annihilated by \(U_i\). The rank of these rows equals the complex rank of the vectors of lifted differences by independence of exponential polynomials on the integers. Every three-row determinant vanishes at the 65 consecutive integers \(i=0,\ldots,64\). It is a sum over at most eight exponential bases with polynomial degree at most six. Thus it obeys an invertible recurrence of order at most 56 and vanishes at every integer \(i\).

There are at most three nontrivial conjugate pairs of bases, counting the real base \(-1\) as one pair, because of the triple root at 1 in the degree-nine recurrence. Choose one argument \(\theta_\nu\) in turns for each such pair, using \(1/2\) for \(-1\), and let their number be \(r\le3\). Use negative arguments for the conjugates, and zero for 1. Consider the integer vectors
\[
  w\in\mathbb Z^r,\quad \|w\|_1\le4,\quad w\cdot\theta\in\mathbb Z.
\]
Choose a maximal linearly independent sublist of size \(k\) and \(k\) columns giving a nonzero minor with absolute determinant \(g\). If the list is empty take \(g=1\). Hadamard's bound gives \(g\le4^k\). By the adjugate formula there is an integer vector \(m\), supported on those columns, with \(w\cdot m=g\,w\cdot\theta\) for the selected rows and hence for every listed relation. Set \(v=g\theta-m\). Then \(w\cdot v=0\) for all short relations. If \(k=r\), all bases have order dividing \(g\le64\). The step-\(g\) spatial lists would be affine in the integer parameter, contradicting three distinct noncollinear points among the 129 or more known consecutive samples. Therefore \(k\le2\), \(g\le16\).

For every integer \(r_0\), interpolate the lifts at \(j=r_0+gs\) by replacing each factor \(\mu^j\) by
\[
  \mu^{r_0}\exp(2\pi\mathrm i\, v_\mu s)
\]
and using the actual polynomial in \(r_0+gs\). Here \(v_\mu\) uses the chosen or negated component of \(v\), zero for 1 and also zero for \(-1\) by its short relation. This interpolation is real on the real axis and agrees at every integer \(s\). It preserves the norm identities for every real \(s\). Indeed in the original integer identities the polynomial coefficients cancel at each common base by independence. Two products of at most two bases each, when equal, have equal interpolating frequencies by the length-four condition. Write the resulting plane curves as \(X_{r_0}(s),Y_{r_0}(s)\), with the subscript here indicating a progression origin.

Interpolate (3) in the same way at \(i=i_0+gt\). Its three-row determinants still vanish identically. In the expansion from any fixed three rows, equal products of subsets of their three bases differ by a relation of length at most three. This is why interpolation is valid even at torsion frequencies.

For each pin residue pick one nondeficient actual shift. At it, two rows of (3) have an invertible minor in the spatial columns since they both annihilate \((1,-2P_i)\) in real vector notation. Solving those rows gives a meromorphic pin parametrisation \(P_{i_0}(t)\), satisfying all rows wherever that minor is nonzero. It is real for real \(t\) there by conjugation symmetry and uniqueness. At any other nondeficient actual shift the same ratios extend with the correct values by using a locally nonvanishing alternate minor and uniqueness on the overlap. Every residue contains at least four actual shifts, hence at least three nondeficient ones. The pin curve therefore lies on no line on any real open subinterval, by the identity theorem applied after clearing denominators. The two target curves in each residue likewise contain three known noncollinear samples.

In particular, for arbitrary integer origins \(r_0,i_0\) we have the analytic identity
\[
 |X_{r_0}(s)-P_{i_0}(t)|^2
   =|Y_{r_0+i_0}(s+t)-P_{i_0}(t)|^2. \tag{4}
\]
This follows term by term from (3), since the interpolation factors for the translated base multiply and the powers translate by the ordinary binomial formula. Replacing an origin by itself plus \(g\) translates the parameter by one, including for the pin by uniqueness.

## 4. Exact analytic alternatives

Work on a small open rectangle on which all three curves are regular. If the pin arc is noncircular, the local lemma in algebraic_arcs.md, §1, gives both target arcs on the same circle. The argument in incidences-20261215.md, §3, also gives this whenever one target is circular, for any nonlinear pin. These statements are local and their circle equations extend along the parametrisations. If any one target progression is circular, taking arbitrary pin origins in (4) connects it to every opposite progression and then back to all of its own list, giving one common circle. As in §2 this would give more than one deficient shift. We may assume therefore that every pin progression is circular and neither target progression is circular.

We give the remaining analytic argument explicitly. Translate one pin circle to zero and write its pin as \(Rz(t)\), \(R>0\), \(|z(t)|=1\), in complex coordinates. Suppress progression subscripts. Both targets are exponential polynomials in \(s\) with purely imaginary exponents and polynomial coefficients of degree at most one. There is a positive frequency in the squared distance as a function of \(s\) (using the convention \(e^{\mathrm i Hs}\)), since otherwise independence of \(1,z,1/z\) would make the targets affine in \(s\). At the highest power of \(s\) at any such frequency \(H\), (4) gives
\[
 e^{\mathrm i Ht}=f_H(z(t)),
\]
where \(f_H\) is a nonconstant quotient of polynomials of degree at most two. Indeed the coefficients before translation are linear combinations of \(1,z,1/z\) on both sides.

No spatial coefficient can depend on \(s\) polynomially. If some does, the zero-frequency terms of order two in the norms have the same positive coefficient \(c\), given by the sum of squared moduli of the spatial linear coefficients. At order one in \(s\) comparison gives \(2ct\) as a rational function of \(z(t)\). This is impossible. Differentiating \(f_H(z(t))=e^{\mathrm i Ht}\) on a regular interval would make \(f_H'/f_H\) the derivative of a rational function times \(\mathrm iH\). A logarithmic derivative of a nonconstant rational function has a finite pole of nonzero residue, and a rational derivative has none.

For any two positive frequencies the logarithmic derivatives of their rational functions are proportional in the ratio of the frequencies. At a finite zero or pole, the nonzero multiplicities are at most two. Thus the only possible unequal positive frequencies are in ratio two, and there are at most two. If only one occurs, each target's complex coordinate can have only that frequency, its negative and zero, by independence of \(1,z,1/z\). Both signs at once would give a doubled frequency in the norm. Hence both targets would be circles.

Write the two frequencies as \(\omega,2\omega\), with \(\omega>0\). Then \(f_{2\omega}=f_\omega^2\), so \(f_\omega\) is Möbius and the top numerator and denominator after multiplication by \(z\) are relatively prime squares of linear or constant polynomials. For each target the two coordinate signs at \(2\omega\) cannot coexist because their norm would have frequency \(4\omega\). Each corresponding polynomial of degree at most two thus misses either the constant or quadratic term. Being a square it is a nonzero constant or a multiple of \(z^2\). One must be of each type. Consequently the targets have opposite extreme signs, the constant terms in their complex coordinates vanish (the top norm coefficient vanishes), and each lower nonzero frequency has the same sign as its own extreme (opposite signs would produce \(3\omega\)). Neither lower coefficient can vanish, by noncircularity. Allowing a signed \(\omega\) to put the first target in the positive convention, we have
\[
 X(s)=A e^{2\mathrm i\omega s}+B e^{\mathrm i\omega s},\quad
 Y(s)=D e^{-2\mathrm i\omega s}+E e^{-\mathrm i\omega s},\quad
 P(t)=R q e^{-\mathrm i\omega t},\qquad |q|=1.
\]
The pin formula follows from the top comparison. Comparing both positive coefficients gives
\[
 A\bar q=\bar D q,\qquad A\bar B=-R q\bar E,\qquad -R\bar q B=\bar D E .
\]
In particular \(|A|=|D|=R\) and, putting \(a=A/R\), we get \(D/R=q^2/a,\ E=-qB/a\). The constant terms in the original distance identity agree automatically.

## 5. Joining all progressions

Return to arbitrary origins \(r,i\) in (4). For a fixed first target progression its constant term, extreme amplitude and signed frequency determine the pin circle centre, radius and signed frequency, independently of the pin origin. A fixed pin in turn determines those data for every target progression. Hence after one similarity all centres are zero, all extreme and pin amplitudes have modulus one, and all signed frequencies \(\omega\) agree. Let \(a_r,b_r\) denote the extreme and lower coefficients of the first target, \(d_u,e_u\) those of the second target and \(q_i\) the pin coefficient. The last comparison in §4 yields
\[
 d_{r+i}=q_i^2/a_r,\qquad e_{r+i}=-q_i b_r/a_r
\]
for all integer origins. Rotate so \(q_0=1\). Taking \(i=0,1\) and writing \(\lambda=1/q_1\) gives \(a_{r+1}=\lambda^2a_r,\ b_{r+1}=\lambda b_r\). Substituting back gives \(q_i=\lambda^{-i}\) for the analytic predictions. At parameter zero these are exactly (2).

At a deficient shift the actual pin lies on a reflection line carrying the first progression to its matched second progression. The finite sequence of distinct \(X_j\)'s forces \(\lambda\) to have order at least \(N\) or infinite order. Comparing the constant and two nonconstant coefficients of the reflection \(Y_{j+i}=c\bar X_j+e\) gives \(e=0,\ c=\lambda^{-2i}\), and \(-\bar a b\lambda^{-i}=\lambda^{-2i}\bar b\), as claimed. This completes the proof.

A direct check on (2) is useful. Put \(\zeta=\lambda^j,\ \eta=-\bar a\lambda^{-j-i}\). Then
\[
 X_j=a\zeta^2+b\zeta,\quad Y_{j+i}=a\eta^2+b\eta,\quad
 P_i=-a\zeta\eta,
\]
and the two displacements factor as \(\zeta[a(\zeta+\eta)+b]\) and \(\eta[a(\zeta+\eta)+b]\). Their norms agree since both parameters are unit. This identity also explains why excluding just regular circular target samples would not classify such rectangles.

## Limits

The argument uses exact matches, integer shifts and sufficiently many consecutive samples in both directions. A positive density of isolated repeated distances is insufficient without an additional structural step. In particular the constants 65 and 132 are sufficient for the proof, with no optimality assertion.
