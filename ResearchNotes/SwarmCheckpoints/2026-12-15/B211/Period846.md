# Excluding period 846 by two-hole symmetry

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

There is no proper 212-coloring through an abelian quotient of order
846. More precisely, if A is the injective image of the 211 labels
under a homomorphism of the exponent lattice, no four-element set
U in this group has unique sums A+U. Such a set would be required
since 3·212<846. The proof uses only the 211-logarithm obstruction
and the two-point and progression arguments of Period.md.

Use additive notation for sets and convolution for their indicators.
Translating A or U does not affect unique sums. Write G=C2 × H,
where H is abelian of odd order 423. The projection to H is denoted
by a subscript H, retaining multiplicities when appropriate.
Let τ be the nonzero element of the C2 factor.

## Projection of the four points

If two points of U differ by τ, then A projects injectively to H.
The two translates of A at those points fill both copies of every
point of a translate of A_H. The third point of U therefore gives
a shift disjoint from A_H. This is the impossible two-point packing
at 423 in Period.md. So the four projected points are distinct.

The sets A+U and A−U both have unique sums. Denote their respective
two holes by V and V'. Writing bar for reflection, we have

    V * bar(V) = V' * bar(V'),       V * bar(U) = V' * U.

These follow on substituting V=1−A*U and V'=1−A*bar(U), with 1
the constant function on G. Two-point sets with the same difference
multiset are translates, so V'=V+g. Convolution by V_H is invertible
over Q, since the sum of two roots of odd order cannot vanish.
Thus U_H is centrally symmetric by the second identity.

In fact U has two points in each parity. Evaluate A*U=1−V at the
nontrivial character on C2. The character sum of A is odd. If the
holes have different parity then the character sum of U is zero,
as desired. Otherwise the two holes have difference of odd order,
so convolution by V is invertible already on G, making U itself
centrally symmetric. Its character sum must be ±2, giving a 3+1
split. Such a symmetry would preserve parity, and each odd part
would contain a fixed point. The two fixed points necessarily
differ by τ, already excluded.

A centrally symmetric four-set in odd H has no fixed point under
its symmetry and is a parallelogram. In its lift the parity total
is even, so the equality between the two diagonal sums still holds.
After translation write

    U={0,a,b,a+b}.

At least one of a,b has odd parity.

## One even step

Let a have even parity, b odd. Put W=A∪(A+b), disjoint. W and W+a
are disjoint and leave only two holes. Each a-cycle has odd length,
requiring at least one hole, so a has order 423. Thus H is cyclic.
In each parity W occupies 211 points, alternating around the cycle
except for a single extra gap. In coordinates on H with 2a_H=1,
these are intervals of 211 consecutive points.

Translate to make the first interval I=[0,210] and the other d+I.
The partition of W into pairs {x,x+b} for x in A gives a bijective
matching between the intervals. From a point i in the first to a
point j in the second, indexed by I, the difference j−i is either
b_H−d or −b_H−d modulo 423. Each has at most one possible lift to
[−210,210]. If only one shift occurs it must be zero by summing the
differences over the matching. Since b_H≠0, all starting points of
the pairs then lie in one parity. Projecting A and A+a gives disjoint
translates at 423, again impossible.

If both shifts occur they must be positive u and negative −v.
Reducing modulo u+v, the multiset of residues of I is invariant
under translation by u. A proper nonempty consecutive segment in a
cycle has no nonzero period, as seen by its unique initial boundary.
Hence the residue counts must be uniform and u+v divides 211.
Thus u+v=211, and ±2b_H=211 modulo 423. Since 2a_H=1 and
211=−1/2 modulo 423, we have a=±2b in G. This makes U an arithmetic
progression of length four with generating step, impossible by the
rank argument in Period.md since 846/4<212.

## Both steps odd

Write a=(1,A0), b=(1,B0), and translate A to make the two holes
(0,0),(1,d). Write F(x)=1_A(0,x)+1_A(1,x) on H and
M(x)=1_A(0,x)−1_A(1,x). With T_c denoting convolution by δ_c,
the two components of the packing identity are

    (1+T_A0)(1+T_B0)F=2−δ_0−δ_d,
    (1−T_A0)(1−T_B0)M=−δ_0+δ_d.

The first moment of the second equation, summing x times its
integer coefficient in the group H, gives d=0. Indeed the first
difference of any zero-mass function has zero such moment.

The steps A0,B0 generate H. On any other coset of their span the
first equation would force F to be identically 1/2 by invertibility
of the two odd-cycle operators. Write H_a,H_b for the two cyclic
subgroups. The second equation makes M invariant under H_a∩H_b.
For w in the intersection, (1−T_w)M is invariant under H_a by
telescoping over B0. Hence it is invariant under w, so is zero
by summing around w-cycles. The two cyclic subgroups cannot both
equal H, since M would be constant with odd total of absolute
value at most 211, impossible on 423 points.

Define alt_a(i A0)=(−1)^i for 0≤i<|H_a| and zero off H_a, and
similarly for b. Inverting one step in the first equation gives

    (1+T_B0)F=1−alt_a,        (1+T_A0)F=1−alt_b.

If F(x)=2, the first equation forces x,x+B0 in H_a, and the second
forces x,x+A0 in H_b. Both steps would generate H, impossible.
Thus F is binary and equal to |M|. Invariance forces |H_a∩H_b| to
divide both 211 and 423, hence to be one.

Now H=H_a × H_b with odd factor orders m,n both greater than one.
In coordinates (i,j) along the two steps, 0≤i<m and 0≤j<n,
the first equation has the unique solution

    F(i,j)=(1−(−1)^(i+j))/2.

This follows by applying the two operators and using their
invertibility. The second equation means M(i,j) is a function
of i plus a function of j. Since M vanishes at every pair of the
same parity, each summand is constant on each parity class, and
the signs at the two other types of pairs are opposite. Thus
the C2 coordinate of A at an occupied point is i modulo two,
possibly with a fixed flip, and also j modulo two with the opposite
fixed flip.

## Flattening the checkerboard

Projection onto the C2 coordinate and i, combined by the Chinese
remainder theorem, is a homomorphism G→C_(2m). Up to translating
the image, its values on A are precisely the ordinary representatives
i in [0,m−1]. Use the analogous coordinate for j modulo 2n.
Subtract the two representatives of the label 1, to account also
for any previous translation of A. For labels k,l,kl≤211 the
relation for each coordinate now holds as ordinary integer addition.
Indeed the discrepancy i_k+i_l−i_(kl)−i_1 has absolute value at most
2(m−1), less than 2m, and the same holds for j.

The flattened integers i+mj on the checkerboard are exactly the
odd integers 1,3,...,421 since m n=423 and m is odd. Subtract the
value at label 1 and divide by two. This gives additive integer
values on the arithmetic labels taking 211 consecutive values.
Reducing modulo 211 produces the forbidden logarithm. This completes
the proof in the final case.
