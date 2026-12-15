# Local matchings with unrestricted shifts

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private mathematical draft, 15 December 2026. This is an all-orders reduction for [Erdős 982](https://www.erdosproblems.com/982) using ordered distance lists and two elementary facts about exponential polynomials. It needs independent review. The constant is very small and no assertion is made that arbitrary convex polygons satisfy the ordering hypothesis.

## 1. Result

Let \(P=(p_i)_{i\in\mathbb Z/n}\) be a strictly convex polygon, \(D(p)\) the number of distinct positive distances at \(p\), and \(T=\sum_pD(p)\). For a vertex \(p\), cut the list of the other vertices at \(p\). Let \(d_p\) be the least number of targets one can delete so that the remaining list can be split in two, the first strictly increasing in distance from \(p\) and the second strictly decreasing. Either part may be empty, and no comparison is made across the split. The deletions and the split can depend on \(p\).

**Theorem.** If
\[
 \sum_p d_p\le 2^{-1024} n^2 ,                                    \tag{1}
\]
then \(T\ge\binom n2\). In particular every polygon failing Erdős 982 would have \(\sum_p d_p>2^{-1024} n^2\). Under (1), equality in the sum bound requires a regular polygon or a complete alternating-radius grid. In the latter, even order \(q\) case the angular slots have equal increment \(2\pi/q\), with two positive radii on opposite parities. This last statement is only a necessary condition.

**Corollary.** Every polygon having a rotational symmetry of order at least \(2^{1026}\) satisfies the floor bound. This threshold does not depend on the number of rotation orbits. For even symmetry order use the diameter argument of rotation.md, §1. For odd order \(h\) use §2 there. The open arc of width \(6\pi/h\) opposite a pin contains at most three targets per orbit. Removing them leaves two increasing lists in the two directions from the pin. Thus \(d_p\le 3n/h\) for every \(p\).

The argument for (1) differs from equal-steps-20261215.md. There is no requirement that a pair of equal distances be at equal cyclic offsets from its pin. Instead consecutive targets are locally matched in reverse order by an unknown shift depending on the pin. We extract the geometry of those shifts.

The only earlier results used in proving the theorem are the elementary finite circle and grid arguments in effective-20261215.md, §§4,7 (centre comparison only),8. The recurrence technique develops rectangles-20261215.md, but the proof of the needed local statement is given below. In particular it needs neither a long progression of consecutive shifts nor an algebraic incidence theorem.

## 2. From few deletions to blocks of exact matches

Suppose \(T\le\binom n2\). At each pin use an optimal deletion and split. Within the two retained lists, each distance occurs at most twice. The number \(s_p\) of retained targets with no partner satisfies
\[
 s_p\le 2D(p)-(n-1-d_p),\qquad \sum_p s_p\le\sum_p d_p .
\]
If \(n<2^{512}\), (1) implies \(d_p=0\) for all pins. Then all \(D(p)\ge\lceil(n-1)/2\rceil\), so equality requires odd order with every target paired. Pairing across the increasing lists equates the two adjacent sides at every pin and also the lengths of its two chords at step 2. The polygon is equilateral. The two-step lengths have period two and hence are constant by odd order. The formula \(2a\cos(\theta/2)\) for the chord over two sides of length \(a\) and exterior turn \(\theta\in(0,\pi)\) proves regularity. A triangle is included.

Now \(n\ge 2^{512}\). Put \(R=2^{276}\). At each pin the paired targets form a partial involution reversing the cyclic order, since the two increasing lists match in order. The unpaired indices, including the pin and the deletions, number \(u_p=1+d_p+s_p\). For all but at most \(2(2R+1)u_p\) choices of the central index \(x\), every vertex in the interval \(x-R,\ldots,x+R\) is paired, and their partners are consecutive in reverse order. Indeed discard centres within \(R\) steps of a missing index. Also discard those whose own partners are within \(R\) steps of a missing index. When neither happens, order reversal on the paired indices gives the claim successively in both directions.

Call \(x\) rich if the stated property holds for at least \((1-2^{-110})n\) pins. The mean fraction of failures is at most
\[
 2(2R+1)(1/n+2^{-1023})<2^{-232},
\]
so at most \(2^{-122}n\) centres are not rich. At a rich centre define \(X_j=p_{x+j}\) and \(Y_j=p_{-j}\). Each of the good pins \(P\) supplies a shift \(s\) modulo \(n\) with
\[
 |P-X_j|=|P-Y_{s+j}|,\qquad X_j\ne Y_{s+j}\qquad (|j|\le R).     \tag{2}
\]
We write \(P\) for an individual pin locally. The polygon is always the original set. Each shift has at most two pins, by the perpendicular bisector at \(j=0\) and no three collinear. Let \(S\) be the set of occupied shifts, so \(|S|>.49n\).

## 3. Recurrence from six shifts

Some cyclic interval of length 11 contains at least six occupied shifts, by averaging. Choose one pin each and index the shifts by their offsets \(0=d_1<\cdots<d_6\le10\) from the first, translating the \(Y\) indices temporarily. For \(u\in\mathbb C\) put
\[
 L(u)=(|u|^2,\Re u,\Im u)^T,\qquad U(P)=(1,-2\Re P,-2\Im P).
\]
Let \(E\) shift a sequence one step forward. The six rows
\[
 [\,U(P_i),\ -E^{d_i}U(P_i)\,]
\]
annihilate the stacked lifts of \(X,Y\) on the indicated interval. In the determinant the least and greatest exponents are \(a=d_1+d_2+d_3,\ b=d_4+d_5+d_6\). Each occurs uniquely in expansion by triples of rows and has nonzero coefficient by noncollinearity. Thus the determinant is \(E^a f(E)\), with \(f(0)\ne0\), \(\deg f=D=b-a\le24\). Adding corresponding columns shows divisibility by \((E-1)^3\).

Every cofactor has degree at most 27. Multiplication by the adjugate gives the recurrence \(f(E)\) at starts \(-R+a\) through \(R-30+a\). The lifts on \([-R+30,R-30]\) therefore agree with real doubly infinite recurrence solutions. The six shifted equations on those extensions hold identically by the recurrence and the long common interval. The squared norm identities hold as well. Products of solutions satisfy a common recurrence of order at most \(D^2\) by the tensor square of the companion matrix. Thus each norm residual satisfies an invertible recurrence of order at most \(D^2+D\) and vanishes on many more consecutive indices.

Write the extensions using terms \(j^k\mu^j\) with nonzero characteristic roots. All bases used in the spatial coordinates have modulus 1. Otherwise at the largest modulus \(\rho>1\) and largest degree \(k\) there, the coefficient at \(\rho^{2j}j^{2k}\) in the squared norm is positive on at least one side, a sum of squared absolute values. No spatial projection can contribute. The six comparisons now give \(c_X=\rho^{2d_i}c_Y\), which is impossible for two distinct shifts. Reversing the index excludes moduli less than 1. All bases in the actual lifts have modulus 1 as well. The highest spatial degree is at most 1. Otherwise, for highest degree \(k\ge2\), comparison at base 1 first gives identical positive coefficients of \(j^{2k}\) in the norms. The term of degree \(2k-1\) depends on the shift with nonzero slope on the translated side and is unchanged on the other. No spatial term can have this degree. This is impossible. In particular every actual lift has degree at most 2 at each base.

There are at most eleven nontrivial conjugate pairs of roots on the unit circle, counting \(-1\) as one pair, since 1 is a triple root and \(D\le24\). By simultaneous Dirichlet approximation there is an integer
\[
 1\le g\le4096^{11}=2^{132}
\]
such that the arguments of the \(g\)-th powers of all these roots lie within \(2\pi/4096\) of zero. For example apply pigeonholing in the unit cube to the first \(4096^{11}+1\) multiples of their arguments in turns. Use the small argument, taking zero for the decimated \(-1\). Along \(X_{gj}\) we obtain a complex spatial exponential polynomial \(X(s)\) of the real variable \(s\), substituting \(e^{i\lambda s}\) for \(\mu^{gj}\) and \(gs\) for \(gj\) in the polynomial part. The lift interpolation is real and satisfies the norm identity for all real \(s\). Indeed a sum of exponential polynomials vanishing on all integers has each coefficient zero when the frequencies are distinct modulo \(2\pi\). The frequencies and all differences here have magnitude at most \(4\pi/4096\), so no distinct frequencies can alias. Spatial degree is at most one, and all frequencies in the lifts have magnitude at most \(\sigma=2\pi/4096\).

## 4. A short dense group of shifts

Represent \(S\) in \([0,n-1]\) and split by residue modulo \(g\). In each residue break the indices into consecutive blocks of length 64 in the progression coordinate. The incomplete final blocks account for at most \(64g\) indices. Some full block has at least 30 occupied shifts by density. Write them \(s_0+gt\), with \(0\le t<64\) integral, and use one distinct pin \(P_t\) per shift.

The second target sequence \(Y_{s_0+gj}\) on the common interval is also given by a complex exponential polynomial \(Y(s)\) with lift frequencies in the same set. Indeed three distinct pins determine the three components of the lift linearly via (2), as the corresponding rows \(U(P_t)\) are independent. Thus its lift is a linear combination of translates by \(-t\) of the lift of \(X\). The norm identity and all the remaining rows hold identically:
\[
 |X(s)-P_t|^2=|Y(s+t)-P_t|^2 \qquad(s\in\mathbb R).                \tag{3}
\]
To justify this, there are at most 24 distinct lift frequencies of degree at most 2. The residual of a norm identity has at most \(24^2+24\) frequencies of degree at most 4. On consecutive integers we have far more than 3000 equations in the common interval. The invertible constant-coefficient recurrence, or confluent Vandermonde independence, makes every coefficient zero, with no aliasing by the small frequency bound. The same argument handles the remaining pin comparisons. The spatial degree of \(Y\) is at most 1, since a higher degree would give a positive coefficient of degree at least 4 at frequency zero in the squared norm. Neither spatial curve lies on a line, since each contains three distinct polygon vertices.

We use the following elementary zero test in the shift variable \(t\) on \([0,63]\). For frequencies of magnitude at most \(4\sigma\), a nonzero real trigonometric sum with at most eight complex exponential terms before taking real or imaginary parts has at most 16 distinct zeros. To see this, include conjugate frequencies. A pair \(\pm\nu\) can be removed by applying \(D^2+\nu^2\). Choose a positive cosine solution \(u\) of \(u''+\nu^2u=0\) on the interval, possible since \(63\cdot4\sigma<\pi\). The identity
\[
 (D^2+\nu^2)f=u^{-1}(u^2(f/u)')'
\]
loses at most two distinct zeros by Rolle's theorem. Remove a constant by one derivative, leaving one nonzero sine-cosine pair, which has at most one zero on this interval, or leave just a constant. This proves the test. Complex sums are treated by their real and imaginary parts. The same argument permits a linear polynomial and one sine-cosine pair by taking two derivatives first.

## 5. Classification of the sampled targets

We prove directly from (3) and the zero test that, after centring and possibly conjugating the plane, one of the following holds for some \(\omega\ne0\):
\[
 X(s)=A e^{i\omega s},\quad A\ne0,
 \qquad\text{or}\qquad
 X(s)=A e^{2i\omega s}+B e^{i\omega s},\quad AB\ne0 .              \tag{4}
\]
The frequencies in (4) are in the small interval fixed above.

### Polynomial terms

If one spatial curve has polynomial degree one, the coefficients of \(s^2\) in (3) give \(|X_1(s)|^2=|Y_1(s+t)|^2\) for the leading trigonometric parts. Using two distinct shifts makes each norm constant, since a nonzero frequency of magnitude at most \(2\sigma\) cannot have identical phases at distinct shifts in the interval. Constant norm forces a single frequency in each leading part, by comparing the difference of extreme frequencies. Their constant squared magnitudes agree, say \(c>0\).

If both leading frequencies are nonzero, the zero-frequency comparison at degree one has the term \(2ct\) on just one side and no pin contribution, impossible. If exactly one leading frequency is zero, assume it is that of \(X_1\), exchanging sides and negating shifts if needed. At the nonzero leading frequency \(\nu\) of \(Y_1\), the coefficient of degree one reads \(K=e^{i\nu t}(L-\bar P_t b)\) with \(b\ne0\). Hence \(P_t\) is an affine function of \(e^{i\nu t}\). In the zero-frequency comparison at degree one a nonconstant affine function of \(t\) would equal a real linear combination of \(1,\cos\nu t,\sin\nu t\), contradicting the zero test.

If both leading frequencies are zero, each curve is a linear drift plus a trigonometric part. The projections of the trigonometric parts onto their respective drift directions must be constant, by comparing degree one at each nonzero frequency for two shifts. A nonconstant transverse part is a real trigonometric sum along a line. In the squared norm the largest of the transverse frequencies on both sides is doubled with nonzero coefficient on at least one side, and no spatial projection contributes there. Comparing two shifts is impossible again. The remaining affine curves would lie on lines. This excludes all polynomial terms.

### Extreme frequencies

Comparison of coefficients of frequency zero shows equality of the constant terms of the two spatial curves, by noncollinearity of the pins, and equality of their total squared coefficient norms. Translate that common constant to zero. For either curve, if its spatial frequencies have both signs, the highest frequency of its squared distance is the difference of the largest and smallest spatial frequencies and has pin-independent nonzero coefficient. With one sign only the highest frequency is the largest absolute spatial frequency, with coefficient a nonzero multiple of \(P_t\) or \(\bar P_t\).

The two highest frequencies must agree, say \(H>0\), using a pin away from zero. If both sides have both signs the two highest coefficients contradict variation in \(t\). If only one side has both signs, the highest comparison gives \(P_t=q e^{\pm iHt}\) with \(q\ne0\). At any positive frequency \(\nu<H\), the coefficient functions in \(t\) on the two sides now have disjoint possible frequencies \(\{0,H,-H\}\) and \(\{\nu,\nu+H,\nu-H\}\). The zero test forces all those coefficients to vanish. This excludes a spatial frequency of absolute value between 0 and \(H\), impossible on the side having both signs.

Each side therefore has one sign only. These signs must be opposite since otherwise the highest coefficient comparison after cancellation of a nonzero pin is impossible at two distinct shifts. Conjugate so \(X\) has positive frequencies. The top equation gives \(P_t=q r_t e^{-iHt/2}\) for a fixed unit complex number \(q\) and real \(r_t\), allowing \(r_t=0\). Rotate to make \(q=1\).

### Lower frequencies

For each positive frequency \(\nu<H\) occurring in the spatial terms or either norm, (3) gives
\[
 C_\nu-E_\nu e^{i\nu t}
  = r_t\left(A_\nu e^{iHt/2}-\bar D_\nu e^{i(\nu-H/2)t}\right),     \tag{5}
\]
where the two spatial coefficients are those of \(X\) at \(\nu\) and \(Y\) at \(-\nu\). The norm coefficients are \(C_\nu,E_\nu\). Neither pair \((C_\nu,E_\nu)\), \((A_\nu,D_\nu)\) can be zero by the small phase range and the at most one zero pin.

For \(\nu\ne H/2\) all four coefficients are nonzero. Indeed the left side times the conjugate of the parenthesis is real. The zero test makes it real identically. Comparing opposite coefficients at \(H/2\) and \(H/2-\nu\) gives \(E_\nu D_\nu=\bar C_\nu A_\nu\), \(C_\nu D_\nu=\bar E_\nu A_\nu\). Together with the nonzero-pair conditions this proves the assertion.

Two distinct lower frequencies \(\nu>\kappa\) are impossible. Eliminate \(r_t\) in (5) by cross multiplication. The resulting at most eight terms vanish identically by the zero test. The highest frequency \(H/2+\nu\) and lowest \(\kappa-H/2\) give \(E_\nu A_\kappa=0,\ C_\nu\bar D_\kappa=0\). At least one of \(\nu,\kappa\) differs from \(H/2\), so these identities contradict the preceding conclusions.

If a lower spatial frequency \(\nu\) occurs, then \(H-\nu\) occurs in the corresponding norm, since there is at most one lower frequency and the extreme coefficient is nonzero. Hence \(\nu=H/2\). Equal top magnitudes and equal total energies force both curves to have the lower term in that case. This proves (4).

## 6. Transferring the conclusion to almost every pin

Keep a fixed rich \(x\) and its first sequence \(X\) in the centred coordinate system (4). Split the shifts into blocks as in §4, but now using length \(K=2^{120}\) per residue. Allow a short final block in each residue. The number of blocks is at most \(n/K+g\le 2^{-119}n\). A block with fewer than five distinct occupied shifts accounts for at most eight pins. In every other block repeat §4 with three distinct shifts. The same interpolation and (3) hold for all its pins. This needs no zero test in \(t\), just the long common target interval, since \(R/g\ge 2^{144}\).

In the one-frequency case, \(Y\) has spatial frequencies contained in \(0,\pm\omega\), by the linear determination of its lift. Comparison at frequency zero gives zero spatial mean and the same total squared coefficient norm as \(X\), by three noncollinear pins. The doubled frequency in its norm forces just one spatial sign. Thus for every pin of the block the matched target \(Y_s\) of \(X_0\) is on the same circle as \(X_0\).

For the two-frequency case, put \(v_t=e^{i\omega t}\) in the current shift coordinates. These values are distinct at different shifts, and their squares are also distinct. Indeed \(X_{gj}\) takes distinct values for consecutive integers through at least \(2K\), so \(e^{i\omega}\) cannot have order at most \(2K\). Now \(Y\) has zero constant term by the same energy comparison, and spatial modes among \(\pm\omega,\pm 2\omega\). If it has both signs they can only be \(\pm\omega\), since a larger difference would give an impossible norm frequency. Write their coefficients \(D_+,D_-\). At the top comparison
\[
 -\bar P_t A=v_t^2 D_+\bar D_- .
\]
Hence \(P_t=q v_t^{-2}\) with \(q\ne0\). The lower comparison becomes
\[
 A\bar B-\bar q B v_t^2=-\bar q D_+ v_t^3-q\bar D_- v_t^{-1}.
\]
Multiplication by \(v_t\) gives a nonzero polynomial of degree at most four vanishing at five different values, impossible.

If \(Y\) has only the positive sign, comparison at the top frequency with two nonzero pins of distinct shifts contradicts distinctness of \(v_t^2\). Thus
\[
 Y(s)=D_2 e^{-2i\omega s}+D_1 e^{-i\omega s}.
\]
The top comparison and the energies give \(|D_2|=|A|,\ |D_1|=|B|\), and \(P_t=qv_t^{-1}r_t\) with \(|q|=1,\ A\bar q=q\bar D_2,\ r_t\in\mathbb R\). The lower comparison is
\[
 A\bar B-v_t\bar D_2 D_1
   =r_t(\bar q v_t B-q\bar D_1).
\]
The quotient is the constant \(-\bar D_2D_1/(\bar q B)\) whenever defined, of magnitude \(|A|\). Thus every pin in the block except at most the two pins of one shift lies on the circle of radius \(|A|\) about the fixed centre.

In summary each rich \(x\) has one of two properties.
* There is a circle through \(x\) on which its matched target lies at all but at most \(2^{-108}n\) pins, counting also the failures of (2).
* A circle contains at least \((1-2^{-108})n\) pins.

Indeed at most \(2^{-110}n+8\cdot 2^{-119}n\) pins are lost. In the first case the circle contains at least \((1-2^{-108})n/2\) vertices, by the two-pin quota on each target pair involving \(x\).

## 7. Rounding to a regular or alternating grid

For clarity these are the details of the interface with effective-20261215.md. We produce one or two circles with sets \(C_i\) of all polygon points on them. Except possibly for their at most two common vertices these sets are disjoint. Each has at least \((1-2^{-108})n/2\) members. Their union misses at most \(2^{-108}n\) vertices.

For an individual circle, let \(m_i(p)\) count members of \(C_i\) whose reflection through the line joining the circle centre to \(p\) is not in \(C_i\). Omit a pin at the centre in all such counts. We will have
\[
 \sum_{p}m_i(p)\le 2^{-105}n^2                                    \tag{6}
\]
for each circle.

If the second alternative of §6 occurs, take that one circle, of size \(a\). At its own pins, \(2D(p)\ge a-1+m_i(p)\), because any repeated distance on the circle pairs two reflected vertices and no third. Thus \(\sum_{p\in C_i}m_i(p)\le n(n-1)-a(a-1)\) from the sum hypothesis. The remaining pins contribute at most \((n-a)a\), giving (6).

Otherwise take all circles furnished by the first alternative. There are at most two since distinct circles meet in at most two points, and three sets of the stated sizes cannot fit. All rich vertices belong to the union. Apart from at most two common points and at most \(2^{-122}n\) nonrich vertices, each member \(x\) of \(C_i\) obtained its own first alternative on this very circle. Since a matched pair of distinct points on that circle is reflected in the pin line, (6) follows by summing the failures in §6 over \(x\).

Set \(\ell=2^{-15}\). For each circle there are at least \((1-2\ell^2)n\) noncentral pins \(U_i\) with \(m_i(p)\le\ell^4|C_i|\), by (6). Apply the elementary circular-layer argument of effective-20261215.md, §4 separately to each circle. It gives a subgroup of rotations of order \(r_i\ge (1/2-\ell^2)n\), all \(U_i\) on a grid of \(2r_i\) rays, and \(\sum s(r_i-s)\le64\ell^3 r_i |C_i|\) over cosets of the subgroup with occupancies \(s\). The centres are interior to the polygon. All but \(2\ell^2 n\) points of \(C_i\) lie in the two cosets of the pin grid. Rounding those two occupancies to 0 or \(r_i\) costs at most \(128\ell^3 n\) changes in addition, since \(\min(s,r_i-s)\le2s(r_i-s)/r_i\).

Thus for one circle we have a regular model within \(3\ell^2 n+2^{-108}n\) changes. For two circles the rounded sets are single regular orbits, of orders in \([(1/2-\ell^2)n,(1/2+4\ell^2)n]\) by their sizes and the at most two common vertices. The centre comparison of effective-20261215.md, §7 applies verbatim. In particular at least \((1/2-6\ell^2)n\) points of the first orbit lie in the second pin grid. The small-range argument for the difference of the two angular coordinates forces identical centres and equal orders. The ray grids coincide since the \(U_i\) overlap. Opposite parities are required by strict convexity and distinct circles. This gives a single alternating model with the radius condition there. The triangle inequality for set differences gives at most \(7\ell^2 n\) changes in passing between the polygon and that model, even if the original circles were allowed to share points.

In both cases the size and error conditions of effective-20261215.md, §8 hold. That elementary perturbation bound gives \(T\ge\binom n2\), strictly unless the polygon is the complete model. This proves the claim under (1).

## 8. Limitation and checks

The missing step for arbitrary \(n\) is to handle lists requiring a positive proportion of deletions in total. The bound (1) by itself makes no assertion in that regime. The corollary is independent of the number of orbits, though the required symmetry order is very large. The arguments use only the order of matched vertices and exact equalities. There is no appeal to rational approximation or a finite enumeration of all orders.
