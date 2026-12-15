# Three occupied residues on one layer

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This note and the Triangle notes are a single proof. Their main
application is in Layer636.md. They use the packing exclusions at
orders 633 through 636 in Period.md, including its finite checks.
Where the proof in Period.md invokes SixAxes.md for a period on
the first six axes one can use OneSix.md, which applies to a
single independent set of density at least 1/212. In fact a packing
of 211 labels by three translates here gives such a periodic set
by taking the preimage of the three points. At order 633 one has
a tiling, already impossible by the known lower bound 212.
The direct exclusions of additive injections in groups of orders
211 and 212 are also used.

Let G be an abelian group of order m from 633 to 636. Let A be an
injective additive image in G of the exponent labels of 1,...,210.
In particular one can freely assign the weight of 211. Suppose
B is a three-set in G and A+B has unique representations. Use
V=G∖(A+B), so |V|=b0=m−630. Suppose c is nonnegative, supported
in V and satisfies

    Σ_(x in A+t) c(x) ≤ 1       for all t in G.                  (1)

**Theorem.** Its total mass M is at most 14/5.

We will assume M>14/5. The proof uses only M>2 except in the last
case of TriangleOther.md. The triple B may be translated freely
by translating V and c as well. Write B={0,a,b} and

    u=2a−b,   v=2b−a,   w=a+b.

The holes V cannot contain a translate of B, since that would add
one position to A giving the forbidden three-point packing on all
211 inputs. Thus A is maximal for this packing. Also A cannot
project injectively to a group of order 211 or 212, since the
projection could be extended to the prime 211 at an unused value.

## Contacts of uncovered positions

For any d in (B−B)∖{0}, at least one of the three translates
A+t+d with t in B is a translate in A+B. It has zero mass. Thus

    Σ_(x in V∩(V+d)) c(x) ≥ M−2 > 0.                            (2)

In particular all those differences are present in V. The same
differences are present in V'=G∖(A−B). Indeed A−B is also a packing.
The autocorrelations of V,V' coincide, since those of A+B and A−B
are both the convolution of the autocorrelations of A and B.

We claim that for d=u,v,w,

    |A∖(A+d)| ≤ b0−2.                                         (3)

For w, with f the indicator of A,

    f(x)−f(x−w)=1_(V')(x−w)−1_V(x).

It therefore suffices to show at least two x with x in V and
x−w in V'. If x,x−a belong to V then x−w belongs to V', by using
the three vacant positions x−w,x−a,x−b. The same holds with b
instead of a. Also the reverse implications starting from pairs
in V' hold with the signs reversed. If the required intersection
has just one x, (2) and the autocorrelation equality thus imply

    x,x−a,x−b in V,       x−w,x−a,x−b in V'.

Then x,x+a−b,x+b−a are outside A. Since at most one of x+a,x+b
can be in A, at least one of x+a,x+b belongs to V. Its shift by
−w is in V', giving a second intersection. This proves (3) at w.
For the other directions choose another point of B as origin.
A translation of B has no effect on the losses of A.

If B is an arithmetic progression {0,a,2a}, the holes on each
cycle of a occur in runs of at most two, by maximality. Thus V
is contained in (A+3a)∪(A+4a), contradicting M>2 by (1). This
also covers any cycle filled exactly. If any difference of B
has order three then A projects injectively onto the quotient by
that subgroup, of order 211 or 212. We henceforth exclude both
possibilities.

## Reduction to short relations

Write T=⟨a,b⟩ and T0=⟨u,v⟩. In the quotient T/T0 one has b=2a
and 3a=0, so the quotient is trivial or of order three. In the
latter case there is a phase homomorphism to C3 taking distinct
values on B. Conversely such a homomorphism on T gives this case.
When 3 divides m it divides m exactly once, so the homomorphism
extends to G if it exists.

First take the case T=T0. No coset of T can have zero holes. If
one did, A−B would fill the same coset by counting. The shared-side
identity used for (3), inside that coset and in each orientation,
would force A invariant there under u,v,w. This is inconsistent
with occupying a third of the coset. It follows that [G:T]≤b0≤6,
and in particular |T|≥106. Use TriangleBoundary.md on any T-coset,
with l=b0−2≤4. Both the size of the part of A and its complement
exceed 16 there, since the size of that part is at least
(|T|−6)/3 and at most |T|/3. Consequently a short relation from
the table in TriangleBoundary.md holds. The order-two case for u
is treated in TriangleTwo.md. The other relations not already
excluded above are treated in TriangleOther.md.

It remains that T/T0 has order three. Write G=H × C3 with
|H|=211 or 212, and choose phases and order so B has entries

    (0,0),     (a_H,1),      (b_H,2).

Let K=⟨a_H,b_H⟩ in H with k=|K|, so T=K × C3 and T0=K × {0}.
In particular u,v have phase zero and generate K. Work on each
coset of T. If there are k−j elements of A there then there are
j holes of each phase in each of V,V'. Indeed each element of A
contributes once to each phase in either packing. The nonnegative
j sum to |H|−210, at most two. For any of the three phase slices D
of A in this coset, viewed in K, we have

    |D∖(D+d)|≤j       for d=u,v,w.

This is the shared-side identity again, now at a fixed phase, as
the shifts in that identity have phase zero for any choice of
origin in B.

If k≥53, use TriangleBoundary.md with l=j on each slice. A short
relation with l≤2 is excluded by the arithmetic progression case,
the order-three difference case, or TriangleTwo.md. Otherwise
j=0 forces a single full phase, and j=1 forces all k−1 labels
into one phase since each slice has size at most one or at least
k−1. For j=2 each slice has size at most three or at least k−3.
Hence all but at most one of the k−2 labels are in a common phase.
This cannot occur at order 633, where j≤1 and projection to H
would be injective. At order 636 the phase is a function of the
H-coordinate modulo K with at most one exception in the whole
set. This is excluded by TriangleSingle.md.

Finally if k≤4 the three H coordinates of B must be distinct, or
a difference has order three. Thus k=4. Their three successive
differences in phase order have sum zero, are nonzero and are
distinct, since equality would give an arithmetic progression
in B. They must be all nonzero elements of K. Their sum shows
that K is the Klein group. Within a T-coset, points of A in
different phases must therefore have the same H coordinate by
packing. A mixed coset consists of at most three such points,
all with the same H coordinate. If it contained only two, the
third could be added, contrary to maximality. Any coset with
unfilled places and one phase could also be enlarged. The only
possible deficient cosets are therefore two mixed ones of size
three each. In each, A is a translate of the whole C3 factor,
and V is another translate of that factor since B has three
distinct H coordinates. These two parts of V are each a translate
of a subset of A. This contradicts M>2 by (1) and finishes the
reduction.
