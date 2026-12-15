# Excluding all phase profiles of first sum zero

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use FiveCounts.md and FiveOther.md. Suppose U is not a graph
and its phases sum to zero in F5. Relabel phases so the index
i of I_i or II_i is one. The hole set V then has the same
type at index two. Write W=bar(V'), which has that type as
well with the same phase counts. With bar for negation we have

    V*bar(U) = U*bar(W),       V*bar(V)=W*bar(W).               (1)

We show both cases impossible. Single letters for points
in the computations below refer to H entries of the graphs
or of the indicated phase slices. For lists L,R the notation
L−R inside a multiset equality includes all differences.

## A triple and two singles

Write the U entries as a triple B in phase zero, a in phase
one, c in phase minus one. Write V as a triple D in phase
zero, and s,t in phases two and minus two. For W use D',s',t'.
By the second identity of (1), s−t=s'−t' since this difference
has its own phase. Hence s'=s+h, t'=t+h for some h in H.

Put b,d,d' for the sums of the triples B,D,D' respectively.
The first identity of (1) at phase zero gives D−B=B−D',
so d+d'=2b as three is a unit. At phases one and two we get

    (D−c) ∪ {s−a} = (a−D') ∪ {c−t−h},
    (s−B) ∪ {t−a} = (B−t−h) ∪ {c−s−h}.

Put L=a+c and M=s+t+h. Summation gives 2b+M=4L and
4M−2b=L, hence L=M since five is a unit. The last singletons
in the second equality now cancel, giving B=L−B. Thus U is
centrally symmetric, impossible by FiveOther.md.

## Two pairs and a single

Here V and W must agree up to translation or reflection.
Indeed translate their singleton entries at phase zero to
zero. For V let the two pairs in phases 2,−2 be R,−S.
The difference multiset at phase two determines the four
entries R ∪ S. At phase four it determines the four sums R+S.
Subtract these from all six sums of distinct pairs of indices
of the four-list to get the two internal pair sums. This
determines the partition into R and S up to exchange of
equal entries and of the two pairs. In fact for two different
matchings ab,cd and ac,bd, equality of their sum multisets
requires b=c or a=d. Exchanging R and S reflects the graph.
This proves the claim.

If W were a translate of bar(V), then V' would be a translate
of V, which makes U symmetric by FiveOther.md. Thus W is a
translate of V. Translate U and V together so U has zero
entry at phase zero. In (1) this changes W by the same shift.
The first identity at phase zero compares just the singleton
of V to the negative of that of W. Therefore the translation
from V to W is a double. By translating A in H, so that V,W
shift by opposite amounts, arrange W=V with singleton zero.

Write U in phases 1,−1 as pairs B,−C and V in phases 2,−2
as pairs D,−E. The first identity of (1) in the group ring
of H becomes at phases one and two

    C+D bar(B)=B+E bar(C),
    D+bar(E) bar(B)=E+bar(C) bar(D).

Let b,c,d,e be the sums within each pair in the same order.
Taking the sum of entries gives 2(d−e)=3(b−c) and
3(d−e)=2(b−c). Hence b=c and d=e. Write [b],[d] for
the corresponding group-ring monomials. In particular
bar(B)=[−b]B and the analogous identities hold for the
other pairs. Rearrange the displayed equations to

    (C−B)([b]−E)     = −B(D−E),
    (D−E)([b+d]−C)   =  E(C−B).                               (2)

If a character distinguishes B from C, or D from E,
evaluation on that character therefore gives

    ([b]−E)([b+d]−C)+BE=0.                                    (3)

Such a character cannot have order a power of two or 53.
Reduction modulo a prime above that prime sends each root
to one, and the left side then becomes five. Consequently
B and C have equal projections on the two factors F53 and
the order-four group separately by Fourier inversion.

In fact B=C. Otherwise their projections each have two
different entries, with C obtained by exchanging the two
order-four coordinates. To see the obstruction, evaluate
the first equality before rearrangement, namely

    C([b]−E)=B([b]−D),

at any character χ distinguishing B from C. Each of χ(B)
and χ(C) lies on the same real line obtained by rotating R
by a square root of χ(b), since each is a sum of a pair
of phases of product χ(b). The corresponding line for χ(D)
and χ(E) uses χ(d). It follows that χ(2b−d)=1: the nonzero
difference χ(C−B) times χ(b) lies on the product line
of the two pairs. The second equation in (2) similarly
gives χ(b+2d)=1, provided χ(D−E) is nonzero. It is indeed
nonzero by the first equation of (2), since χ(E) cannot
equal χ(b). Two roots of order dividing 212 cannot sum to
another such root, as that would require sixth roots.

It follows χ(b)=χ(d)=1 as five is a unit on H. The same
reasoning applies starting from any character distinguishing
D,E, using the second equation of (2). Thus b,d are periods
of the signed pair difference C−B by Fourier inversion.
Since the two entries of B have distinct F53 coordinates,
B cannot be preserved by any nonzero shift. In fact a
two-point set with a nonzero period is a pair at distance
an involution. Hence b=d=0.

Now B,C are opposite pairs with distinct coordinates on
each factor, and the order-four coordinates must be a
nontrivial opposite pair r,−r. For any character distinguishing
B and C, its value at r has order four, so χ(C)=−χ(B).
Likewise D,E must be different by (2) and have equal
projections separately by (3), so χ(E)=−χ(D).
Substitution in C(1−E)=B(1−D) would give 2χ(B)=0, which
is impossible since χ(B)≠χ(C). This proves B=C, making U
centrally symmetric and giving the desired contradiction.
