# Central double at period 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue Period848Projection.md in G=D × P with |D|=16 and
P=F53. Suppose the four points U packing against the label set A
have one central double and two singleton P projections. Then U
is a parallelogram.

Translate and scale P so the fibers of U are a singleton b at
−1, a pair {0,d} at 0 and a singleton a at 1, with D coordinates
as shown. Here d has order at least four by the involution
exclusion. Put g=a+b, c=d−g. Suppose c≠0.

Write V,V' for the holes of A+U,A−U. Their projected multisets W
agree since the projected mask of U is symmetric and invertible
by the prime cyclotomic polynomial. Put S=V'+g, with g in the D
coordinate. In the relation V*bar(U)=V'*U translate both sides
by g. Now bar(U)+g equals U except that the central fiber is
translated by −c. Thus

    U*(V−S) = (1−T_(−c))(1+T_d) V,                        (1)

where T denotes translation of a multiset in D.

Use any character η of D with η(c)≠1 and w=η(d)≠−1. Such
characters exist. If c is in ⟨d⟩ take η primitive on d. Otherwise
one may choose either η(d)=1 or a primitive value and extend to
detect c, by twisting with characters of D/⟨d⟩.

The pure η sum of A is an odd sum of dyadic roots of unity. It
is one modulo the ideal obtained by reducing all dyadic roots to
one and integers modulo two. This reduction exists by the
cyclotomic polynomial of 2-power order. The pure η sum of U is
nonzero. A sum of four dyadic roots can vanish only by antipodal
pairing. Since w≠−1, pairing 1,w with η(a),η(b) would force
η(g)=w, contrary to η(c)≠1. Thus the pure η sum of V is nonzero
as well, by the packing identity.

Use Z for the P coordinate and multiply by Z to clear the negative
exponent in U. Write

    Q=η(b)+(1+w)Z+η(a)Z²,     λ=(1−η(−c))(1+w).

The coefficient lists V_η,S_η are the η sums on the P fibers.
Equation (1) becomes

    Q (V_η−S_η)=λ Z V_η.                                     (2)

Translate W so it begins at 0 after a gap of at least three empty
positions. Such a gap exists since W has only four entries. Then
(2) is an ordinary polynomial equality without any wraparound.
Write k for the final occupied position. In particular V_η≠0.
The coefficient at zero and the top coefficient at k+2 give

    V_η=Q R,      R=(V_η−S_η)/(λ Z),     deg R≤k−2.

If W has at most two occupied positions, (2) and the nonzero
difference V_η−S_η are impossible because the two endpoint
coefficients of that difference vanish. If it has three positions,
the difference is supported at the middle one, and R is a monomial.
Thus all three consecutive coefficients of Q occur, giving W at
0,1,2. At least one endpoint is a singleton. Normalize R by that
endpoint. Its magnitude is one, so a singleton in the middle would
have magnitude |1+w|=1, impossible for a dyadic root w. The
multiplicities are therefore 1,2,1.

If W has four positions, all are singletons. The endpoint
coefficients of V_η force R to have nonzero terms at 0 and k−2.
Hence the positions of W include 0,1,k−1,k. For k≥4 the coefficient
at 1 in Q R is (1+w)R_0, since position 2 of W is absent. Again
this cannot have magnitude one. For k=3, R has two coefficients,
both dyadic roots of unity as read off at the endpoints. Evaluation
at Z=1 and cancellation of Q(1) gives

    R(1)=−Σ_(x in A) η(x_D).

The left side reduces to zero in characteristic two while the right
side reduces to one. This excludes four distinct positions.

It remains to identify V when W has multiplicities 1,2,1 at 0,1,2.
Translate the projected U to these positions. Normalize the first
singleton of V by a D translation to agree with that of U. The
identity V_η=Q now holds for every character used above, since R
is constant and the first coefficient forces R=1.

If c lies outside ⟨d⟩, take η trivial on d and detecting c.
These characters generate the dual of D/⟨d⟩, since a character
trivial on c in that dual is a quotient of two detecting c. At
the middle pair equality gives sum two, so both entries lie in
⟨d⟩. The last singleton also differs from the proposed one by an
element of ⟨d⟩. A character primitive on d detecting c now gives
the desired equality of both fibers. Indeed a nonzero sum of two
unit complex numbers determines their unordered pair.

If c lies in ⟨d⟩, fix a primitive value of η(d) and use all
extensions with that value. The last singleton is determined as
before by taking quotients and using primitivity. For either
middle point x, the values of η(x) as the extension varies form
a coset of a subgroup of the circle. They lie in {1,w}. Since
w has order at least four, this forces one value, so x lies in
⟨d⟩. Primitivity again determines both points.

Therefore V is a translate of U. This is impossible by Matrix.md.
It follows that c=0, which proves the parallelogram claim.

Combining Period848Subgroup.md, Period848Distinct.md, this result,
Period848Rotation.md and Period848Cyclic.md now excludes every U
whose projection has a singleton. Indeed both steps of the resulting
parallelogram have nonzero P projection. If G/2G has rank two,
the generating steps are independent modulo two. If it has rank
one, G is cyclic. Larger rank would preclude generation.
