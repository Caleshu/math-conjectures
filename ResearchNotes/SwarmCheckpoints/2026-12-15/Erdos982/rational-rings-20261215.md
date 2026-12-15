# Two concentric circles with rational angular differences

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft, 15 December 2026. This is an all-orders restriction for [Erdős 982](https://www.erdosproblems.com/982), independent of the large-order argument. It includes a short finite computation, check_rational_rings.py, using Python integers and fractions. It does not assume a bound on the number of vertices or on the denominators of the original angles. Review of the proof and arithmetic is invited.

## 1. Result and structural constraints

**Theorem.** Suppose the vertices of a strictly convex plane polygon lie on two concentric circles. Suppose the angular differences around their common centre are rational multiples of a full turn. Then some vertex sees at least \(\lfloor n/2\rfloor\) distinct positive distances.

In fact it suffices to require the angular condition in mixed classes only. A distance class at a pin is mixed if it contains targets of both radii. In every such class require the angle around the common centre from the pin to each of its targets to be rational in turns. The two radii themselves can be arbitrary positive real numbers.

**Reduction.** If a failure has odd order, deleting a vertex retains failure at even order with the same floor threshold, and preserves the weaker angular assumption. A set on just one circle has target multiplicities at most two. We may thus assume a failure of order \(n=2m\), using two layers of radii \(1,s\), where \(0<s<1\), with respective sizes \(a,b\).

The centre \(O\) is interior. Otherwise all rays lie in a closed semicircle, and a vertex at its angular end sees different distances within each layer, by strict monotonicity of cosine on a half turn. The maximum of the two list lengths is at least \(m\). Thus all rays are distinct, and the cyclic angular order agrees with the polygon order. Two outer vertices cannot be antipodal, since in the diameter disk the distances from such an endpoint increase along both arcs up to the other endpoint. For instance the angle at an intervening vertex subtended by the endpoints is at least a right angle, and moving the second endpoint to any intervening later vertex can only enlarge that angle. This gives at least \(m\) distances at the first endpoint.

Every pin has a class with at least three targets by the assumed failure. Such a class is mixed, with at most two targets on each circle. The number of distinct distances is the sum of the two separate list counts minus the number of mixed classes.

**Some pin has at least two mixed classes.** Otherwise every pin has exactly one and both lists attain their separate minima. Indeed the sum of the two ceiling half-sizes is \(m\) since they total \(2m-1\). An even-sized list attaining this minimum consists of pairs, and an odd-sized list has just one singleton with the rest paired. Every pair within a layer is related by reflection in the pin's radial line.

If \(a,b\) are odd, each layer is invariant under the reflections in all its own vertex rays, since its own list at each member is even. Both sizes are at least three since a singleton layer has no mixed class at its sole member. The reflections exchange the two neighbours of each vertex, so the layers are regular polygons. At each outer pin at least one inner pair is reflected. Any such pair in a regular polygon forces a symmetry axis of that polygon, by the midpoint formula for their arguments. The converse holds at the inner pins. The odd orders give no antipodal repeats of these lines in either layer, and hence \(a\le b,\ b\le a\). Thus \(a=b\), and the disjoint regular layers occupy the two parities of a \(2a\)-ray regular grid.

Here strict convexity gives \(s>\cos(\pi/a)\). At an inner pin the angular steps to the inner targets are positive even multiples of \(\psi=\pi/a\), up to \(\pi-\psi\), and those to outer targets odd multiples up to \(\pi\). They are disjoint as distance values. For a collision the outer angle \(\alpha\) must be smaller than the inner angle, since increasing the target radius above the pin radius increases the distance at a fixed positive angle. But if \(r=s,\ c=\cos\psi,\ h_u(\theta)=r^2+u^2-2ru\cos\theta\), then
\[
 h_c(\alpha+\psi)-h_1(\alpha)=
 \sin\psi(2r\sin(\alpha+\psi)-\sin\psi)>0
\]
for \(\psi\le\alpha\le\pi-2\psi\), since \(r>c\ge1/2\). Increasing the target radius from \(c\) at these inner angles only increases the distance. There is no collision.

If \(a,b\) are even, each pin's opposite layer is fully paired by reflection. Write \(d_A,d_B\) for the orders of rotational symmetry about \(O\) of the two layers. Each has that many reflection axes, since it has at least one and the other reflections form its coset by the rotations. The lack of outer antipodes gives \(d_A\) odd and \(a\le d_B\), whereas \(b\le2d_A\). As \(a\) is even and a multiple of \(d_A\), we obtain \(b\le2d_A\le a\le d_B\le b\). Thus the inner layer is regular and the outer layer occupies all unused rays of its axes. These include antipodes, impossible.

The proof so far is independent of angular rationality. In particular every counterexample on two concentric circles needs a pin with at least two mixed classes.

## 2. Cyclotomic constraints on a mixed class

At a pin let \(r\) be the ratio of the other radius to the pin radius, either \(s\) or \(1/s\). Write \(x,y\in[0,1/2]\) for the unsigned angles in turns to the same-layer and other-layer targets of a mixed class. Set
\[
 \alpha=e^{2\pi i x},\quad \beta=e^{2\pi i y},\quad
 u=\alpha+\alpha^{-1}-1,\quad B=\beta+\beta^{-1}.
\]
The chord formula gives
\[
 r^2-Br+u=0,\qquad B=r+u/r.                              \tag{1}
\]
Two different mixed classes at a pin have different \(u\)'s and different \(B\)'s. Subtraction puts \(r\), hence \(s\), in a real cyclotomic field. Each of \(s,1/s\) satisfies a monic equation (1) with algebraic integer coefficients because both types of pins have mixed classes. Thus \(s\) is a totally real algebraic unit. In every embedding
\[
 1/3\le|r'|\le3                                           \tag{2}
\]
by (1) for both ratios, using \(|B'|\le2,\ |u'|\le3\).

Put \(m_0={\rm ord}(\alpha)\), abbreviated to \(m_0\) throughout to distinguish it from half the polygon order. Order one is impossible for a nonzero own-target distance. At order two \(u=-3\) and \(|r'-3/r'|\le2\) forces \(|r'|\ge1\) in every embedding. The absolute norm is 1, so \(r=1\), impossible. At order six \(u=0\) and \(r=B\). Orders three, four and five will be called small and handled in §5. We next bound the remaining possibilities.

## 3. Testing conjugates of the angles

By reality of all conjugates, the discriminant of (1) is nonnegative in every embedding. Equivalently
\[
 |\sin(2\pi y')|\le 2|\sin(\pi x')|                       \tag{3}
\]
for the conjugate angles. Work first in an embedding sending \(\alpha\) to \(e^{2\pi i/m_0}\). Put \(\eta=\beta^2\) in that embedding, of order \(l\), with argument \(j/l\) in turns, using a sign to put it in \([0,1/2]\) if needed. Signs do not affect (3). The images of \(\eta\) fixing this \(\alpha\) are its powers \(k\equiv1\bmod m_0,\ (k,l)=1\). Every prescribed power on these roots extends to the common cyclotomic field. At such an image the left side of (3) is \(|\sin(\pi jk/l)|\).

For \(m_0\ge7\) all these phase fractions avoid the open interval \((.35,.65)\) modulo one by (3). Put \(D=l/\gcd(l,m_0)\). Before imposing coprimality, the phases are a translate of \(D\) equally spaced points, enumerated by \(k=1+m_0 h\), \(h\bmod D\). For each prime dividing \(D\) but not \(m_0\) one residue of \(h\) modulo that prime is excluded. In the angular order of this grid this also excludes one residue, because the grid step in \(D\)-units is prime to \(D\). No other restriction is needed. Inclusion-exclusion within the interval therefore gives at least
\[
 .30\,\varphi(D)-2^{\omega(D)}
\]
available phases, using that a residue subsequence is itself an equally spaced grid. Here \(\omega\) counts distinct prime factors. Consequently \(3\varphi(D)\le10\cdot2^{\omega(D)}\). Since each prime power contributes \(p^{e-1}(p-1)/2\) to the ratio, with only \(2^1\) contributing less than 1, such \(D\) divides \(2^3 3^2 5\cdot7\cdot11\cdot13\). The script enumerates those possible \(D\), then \(l=Dg\) with \(g\mid m_0,\ \gcd(l,m_0)=g\).

For \(7\le m_0\le16\) the script retains a superset of the possibilities of (3). It tests the distance of each \(jk/l\) to an integer against the following upper bounds, in order, and verifies the cutoff sines.
\[
 .34,\ .29,\ .25,\ .22,\ .20,\ .18,\ .16,\ .15,\ .14,\ .13 .
\]
It then allows both square roots \(\beta\) and all common conjugates. The enumeration uses unsigned angles, so changing the sign of \(j\) introduces no new case.

For \(m_0\ge17\) the same distance bound is .12. In fact \(l\mid m_0\). To prove this, suppose a prime \(p\) has larger exponent in \(l\) than in \(m_0\). Vary \(k=1+t\,{\rm lcm}(l,m_0)/p\), \(t=0,\ldots,p-1\). The images of \(\eta\) before coprimality are \(p\) equally spaced points. All are retained if \(p^2\mid l\), and all but one otherwise. For \(p\ge3\) the retained points cannot fit in an arc of length .24, nor can both points if \(p=2,\ 4\mid l\). Thus the only exception might be \(m_0\) odd with \(l\) twice a divisor of \(m_0\). In that case \(\eta^{m_0}=-1\). Use \(k=m_0+2\), coprime to both orders. The phase of \(-\eta^2\) has distance at least .26 to an integer, contradicting \(\sin(.26\pi)>2\sin(2\pi/17)\) and (3). This proves the divisibility.

Write \(\eta=e^{\pm2\pi i j_0/m_0}\) with \(0\le j_0\le m_0/2\). Equation (3) and \(\sin(3\pi/m_0)>2\sin(\pi/m_0)\) give \(j_0=0,1,2\). In the chosen embedding, putting \(t=\pi/m_0\), (1) gives, up to an overall sign,
\[
 \begin{array}{c|c}
 j_0& r'\\ \hline
 0 & 1\pm 2\sin t\\
 1 & \cos t\pm\sqrt3\sin t=2\cos(\pi/3\mp t)\\
 2 & 2\cos(2t)-1 .
 \end{array}                                                \tag{4}
\]
The additional possible root of absolute value 1 in the last line is excluded by \(r\ne1\) and positivity in the original embedding.

## 4. Orders for the units in (4)

The relevant numbers, up to sign, are \(2\cos(2\pi k/N)-c\) with \((k,N)=1\), \(c=0,1\). They must be units satisfying (2). Necessarily \(N\le86\). For \(c=1\), choose an integer coprime to \(N\) within 2 of \(N/6\). At \(N>86\) the resulting angle as a fraction of a turn is between .14 and .19, so the absolute value is less than \(1/3\). To see existence write \(N=6q+j\). For \(j=1,5\) take the nearest integer. For \(j=2,4\) take the odd member of \(q,q+1\). For \(j=3\) take one of them not divisible by three. For \(j=0\) use \(q\pm1\) if \(q\) is even and \(q\pm2\) otherwise, choosing a sign avoiding divisibility by three. These choices are coprime by subtraction. For \(c=0\) use \(N/4\) instead, with the nearest integer at odd \(N\), the odd adjacent choice at \(N\equiv2\bmod4\), and the same \(\pm1,\pm2\) rule at \(4\mid N\). The fraction lies between .225 and .275, which again contradicts (2).

Checking (2) and the product over the units mod \(N\) in absolute value leaves the following supersets.
\[
 \begin{array}{c|l}
 0&3,5,6,7,9,10,14,18,24,60\\
 1&1,4,5,8,9,10,14,15
 \end{array}
\]
The first row includes the order-six case of §2, in which \(\beta\) gives the unit. In (4) the potential \(N\)'s are the reduced denominators of \((m_0\pm2)/(4m_0)\), \((2m_0\pm3)/(6m_0)\), and \(1/m_0\) respectively. These are at least \(m_0/2,\ 2m_0/3,\ m_0\) by subtraction. It suffices to check \(17\le m_0\le172\), leaving \(18,21,30\). For those the script allows all three choices of \(j_0\), both signs of the square root of \(\eta\), and all conjugates.

## 5. Completing the angular list

Whenever a mixed class with \(m_0\ge6\) exists, §§3–4 give a seed consisting of its two angles and a root \(r\) of (1). Write \(M\) for the least common denominator of the seed angles. The extension of \(\mathbb Q(\mu_M)\) by \(s\) has degree at most two. For each small own angle \(x\), enlarge \(M\) by taking the lcm with its denominator. In either layer \(B=r+u/r\) determines \(\beta+\beta^{-1}\). Thus adjoining \(\beta\) to \(\mathbb Q(\mu_M)\) costs degree at most four. If \(h={\rm lcm}(M,{\rm ord}\,\beta)/M\), then
\[
 \varphi(h)\le\varphi(hM)/\varphi(M)\le4 .
\]
So \(h\in\{1,2,3,4,5,6,8,10,12\}\). The three grids of orders \(8M,10M,12M\) cover all of them. Search for the possible unsigned angle \(y\) in each grid by monotonicity of cosine. This also works when the seed specifies \(s\) in \(\mathbb Q(\mu_M)\) itself.

If **all** mixed classes are small, take one from either layer using \(u,B\) for the first and \(v,C\) for the second, with \(\delta\) the root of unity giving \(C=\delta+\delta^{-1}\). We may choose them with \(uv\ne1\), since otherwise every own-angle cosine would be fixed within each layer, contradicting §1. In these orders \(u,v<0\). Direct substitution gives
\[
 (B-uC)(C-vB)=(1-uv)^2,\qquad r=(B-uC)/(1-uv).               \tag{5}
\]
The exceptional products \(uv=1\) are exactly two own angles of \(1/4\) or the pair \(1/5,2/5\), by the quadratic equation for the fifth-root traces.

The expanded first equation in (5) has at most nine monomials in \(X=\beta\delta,\ Y=\beta/\delta\), with exponent vectors in \(\{-1,0,1\}^2\), and coefficients in \(\mathbb Q(\mu_{60})\). Indeed \(BC=X+1/X+Y+1/Y\), and the two squares give constants and the corners. Split it at the solution into minimal vanishing sums. Within each such sum the ratios of the evaluated monomials have order dividing 420. To check this, divide by one monomial and let \(M_0\) be the least common multiple of 60 and the orders of the resulting monomials. For a prime with exponent in \(M_0\) larger than in 60, the coefficients lie in \(\mathbb Q(\mu_{M_0/p})\). If \(p^2\mid M_0\), the powers \(1,\zeta_{M_0},\ldots,\zeta_{M_0}^{p-1}\) are independent over that smaller field by the cyclotomic degree formula. Grouping the terms would force separate vanishing, contradicting minimality or the choice of \(M_0\). If \(p\) occurs to the first power, use powers of \(\zeta_p\) instead. Their only relation is the complete sum, up to a scalar, so all groups must be nonempty. Thus \(p\le9\) and only 7 can be newly added to 60.

The exponent differences in the minimal sums span rank two. If not, moving \(X,Y\) by powers of a parameter in a common orthogonal integer direction preserves the identity, since every minimal sum acquires just a monomial factor. Substituting the square of the parameter gives a nonconstant motion \(\beta(t)=\beta t^i,\ \delta(t)=\delta t^j\) with integral powers. By (5) the two nonzero Laurent polynomials on the left have constant product. Hence \(r(t)=c t^k\). If \(k=0\), both \(B,C\) are constant by the invertible linear equations, impossible. Otherwise \(B=r+u/r\) has product of its two coefficients equal to \(u\); \(\beta(t)+1/\beta(t)\) has product 1. This contradicts \(u<0\).

Two independent differences have determinant of absolute value \(d\) between 1 and 8. Taking powers now gives \(X^{420d}=Y^{420d}=1\), hence \(\beta^{840d}=\delta^{840d}=1\). Search the four grids with \(d=5,6,7,8\), which cover the smaller divisors too, for seeds from opposite layers with reciprocal ratios and nonexceptional product. These seeds specify \(s\) in \(\mathbb Q(\mu_{840d})\) by (5). Complete the small angles as at the start of this section.

## 6. The local geometric test

The script groups all the resulting potential mixed angle types by the radius ratio \(s\), merging types conservatively in narrow bins. Keep only groups allowing a mixed type in each layer and at least three types in total. There are 16 bins. For one bin let \(M\) now be the least common denominator of its complete angle list. If a putative pin has ray index \(j\), its mixed class of type \((x,y)\) can use only the targets in the following set of at most four slots:
\[
 \{(\text{own},j\pm Mx),\quad(\text{other},j\pm My)\}\pmod M .
\]
The coordinate system is rotated to put a chosen initial pin at index zero. Only the chosen mixed classes and their successors need be on this grid. Every new target used from a grid pin by such a class is in the same grid.

By §1 take a pin with two different mixed distances and one class of size at least three. Choose three targets of this class and one target from each layer in the other class. Start with these six vertices. For every tentative subset require distinct rays, no antipodal outer pair and positive orientation in increasing angular order for every triple. The actual test rejects only rigorously negative orientations.

At every vertex in a subset at least one mixed class must have three targets. Require that **for each such vertex there exists** a triple from one of its allowed classes whose addition keeps the checks valid. Repeat the requirement once on the enlarged subset, allowing different witnesses in different branches. Stop testing a vertex if it already has a candidate triple entirely inside the subset. These are necessary conditions by induction on the depth of the check. There is no assumption that the subset itself violates the distance conjecture.

The numbers of starts before these two rounds and surviving each round, respectively, are 568, 8 and 0. Only the bin near \(s=0.801937736\) reaches the second round. This is the desired contradiction.

## 7. Reproducing and auditing the arithmetic

Run python3 -B check_rational_rings.py. No numerical library is used. The following details give the error margins in that script.

* Put \(Q=10^{70}\). The scaled value of \(\pi\) from Machin's identity with 64 terms per arctangent is within \(2000\) of \(Q\pi\), by alternating-series error and integer division. The scaled argument after folding is within \(3000\) units. The 60-step cosine recurrence has error below 61 units at each term for the rounded argument, since after the first exact-input division the multiplier is below one. The Taylor remainder at order 120 is at most \(\pi^{122}/122!\). Including the angle error, each value of \(2Q\cos\) is within \(10^5\) integer units. The product test in §4 has real error at most \(86\cdot 4^{86}\cdot10^{-65}<0.1\) after scaling down, by telescoping.
* The integer discriminant in Q-squared units has error below \(10^6 Q\). Clipping a value within that tolerance of zero and using integer square root costs at most \(10^3\sqrt Q+1\) in Q units for a real root. Thus a root used to represent a true solution has error below \(10^{39}\) in those units, allowing generous slack. Near \(r=1\) the assertion in the script checks \(x=y\) and separation of the other root \(u\), so the root discarded there is exactly 1. Inversion of a ratio in the given range and a second inversion cost factors less than 12 each. Forming \(r+u/r\) costs at most a further factor 31 plus the cosine rounding. Therefore the search tolerance \(10\cdot10^{43}\) in Q units for that value is conservative. All exact solutions are retained. Spurious matches only enlarge the search.
* Ratios are grouped by rounding \(\min(r,1/r)\) to the nearest multiple of \(1/J,\ J=10^{18}\). The script asserts separation from bin boundaries for every seed. In a true bin each radius and sine used in the determinant calculation has error less than \(2/J\) after division by \(J\). The three-term determinant thus has error below \(100/J\). Testing only negative values beyond this tolerance leaves all true configurations.

This establishes the claimed restricted result subject to the stated check. Rational phase differences cannot be imposed by approximation because the ties can break.
