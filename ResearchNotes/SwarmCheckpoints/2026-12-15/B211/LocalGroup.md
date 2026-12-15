# A finite collection of local differences for a single dense class

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This strengthens OneClass.md. Let U be independent in the entire
prime exponent lattice L, with limiting density δ≥1/212 on some
sequence of boxes of growing minimum side. Fix any anchor r in T,
put S=T−r, and form

    D_r = ⟨ (U−U) ∩ (S+S−S) ⟩.

Only a finite set of potential differences is tested. It is also
enough to retain differences whose occurrence frequencies have
positive limit on the boxes, after taking a common subsequence.

**Theorem.** Either D_r=L or δ=1/212, [L:D_r] is 2 or 4, and
there is a proper coloring with this additive index and respectively
106 or 53 residual colors, in the sense of OneClass.md. This need
not be the original coloring. In particular if δ>1/212 then these
local monochromatic differences generate L, for every choice of r.

The finite restrictions used are the known impossibility of an
additive injection at order 211, the direct check for 212, and
Pairs.md and SpectralComplete.md. No other hypothesis on U, the
coloring, or any period is required.

## Projected counts

Take an invariant probability measure by translating U over the
given boxes and taking a weak limit on binary configurations.
Use a sample f from this measure, with E f(x)=δ. Independence is
preserved and a difference of zero limiting frequency never occurs
almost surely, simultaneously over the countably many translates.
We keep working on common full-measure sets of identities.

Write π:L→H=L/D_r for the projection. Assume H nontrivial. Let
m_j count s in S with π(s)=j, and B its support. Then B contains
zero and generates H. At a point x either x+S contains a unique hit
of f, in which case let y(x) be the projected label j of the hit,
or it contains none and we call x a hole. The probabilities of
these alternatives at each point are m_j δ and β=1−211δ.
In particular β≤δ.

Whenever x and x+s both have hits, for s in S, we have

    y(x+s)=y(x)−π(s).                                         (1)

Indeed the difference of the two occupied points belongs to S+S−S,
hence projects to zero by the hypothesis. For each a in B, (1)
implies

    Σ_j (m_j−m_(j−a))_+ ≤ β/δ ≤ 1,                           (2)

where the plus denotes positive part. Each unit of discrepancy in
the marginal distributions needs a hole at the opposite endpoint.
More explicitly, fix s mapping to a. The probabilities of y(x+s)=j−a
are m_(j−a)δ. At least (m_j−m_(j−a))_+ δ of the event y(x)=j
must therefore encounter a hole at x+s. Sum over j. Equality at
one on the left forces δ=β=1/212.

## Classification of the projected multiset

If all m_j≤1 then |B|=211. Write n=|B|. For every a in B,
the overlap of B and B+a is at least n−1 by (2). The sum of all
overlaps over H is n², leaving a total of at most n−1 on H outside
B. Each g in B−B has overlap at least n−2 by comparing B+a,B+b
when g=a−b. Thus B−B has at most one member outside B. It is a
subgroup because any two translations by its members move B by
at most two losses each, so their sum still gives positive overlap.
Hence H has order 211 or 212, impossible by the additive checks.

Now take a j with m_j≥2. Then j+B and j−B are contained in B
by (2), since each pointwise change in either direction is at
most one. In particular j+B=B. The periods of B form a subgroup,
and if B is not a subgroup some a in B fails to preserve B.
The set (B+a) outside B is nonempty of size at most one by (2),
and is a union of period cosets. Thus the only period is zero.
This would force every j with m_j≥2 to equal zero. But in shifting
by that a, the increase of multiplicity at a from one to m_0
and the increase outside B cost at least two in total, impossible.

Hence B is the finite group H itself, of order w. All counts
differ by at most one by (2). They cannot be constant, as w>1
would divide 211, giving a forbidden injection. Thus δ=1/212.
If k of the counts are the larger value, summing the positive
changes over all shifts gives k(w−k)≤w−1. Consequently k=1 or
k=w−1, and the counts are constant with one extra or one missing.

## One extra occurrence

Write m_j=l+[j=z], so wl=210. If w=2 this can equivalently be
written as one missing, which we treat next. Suppose w≥3.
At any hole x, and for every s in S with a=π(s)≠0, the next
point x+s must have a hit with projected label z. This follows
from equality in (2) applied to the two marginal distributions:
the entire hole probability at the first endpoint is needed to
supply the excess at z at the second endpoint.

For every such s there must therefore be a t of projected label z
with f(x+s+t)=1. Distinct s require distinct t, since x+t+S is
a clique. There are at most l+1 choices for t but at least (w−1)l
for s. This is impossible for w≥3 with wl=210. Holes do have
positive probability, so the case is excluded.

## One missing occurrence

Write m_j=l−[j=z], so wl=212. Fill the value y at every hole with
the projected label z. The filled function satisfies (1) everywhere
for each s with π(s)≠0. In fact equality in (2) leaves no simultaneous
holes. If the first endpoint is a hole the second is forced to have
value z−π(s), and if the second is a hole the first has value z+π(s).

Put Z(x)=π(x)+y(x). Then Z is invariant under the subgroup B' of L
generated by the s whose projections are nonzero. This subgroup
maps onto H. Choose a representative v(j) in B' for every j in H.
Define

    f'(x)=f(x+v(Z(x))).

Every hit of f' lies in ker π. Indeed f(u)=1 implies y(u)=0 by
the zero label and hence Z(u)=π(u). At u=x+v(Z(x)) the invariance
of Z gives π(x)=0. Moreover for every s in S we have the identity

    f'(x+s)=f(x+s+v(Z(x))).                                (3)

To check it, whenever f(u)=1 the points u−s and u both have hits
in their respective cliques, with Z(u−s)=Z(u)=π(u) directly by
the witnessing labels. Thus if either side of (3) equals one,
invariance under B' gives Z(x+s)=Z(x), proving equality. This
also handles directions s projecting to zero, where global
invariance of Z was not asserted.

By (3), f' sums to at most one on every translate x+S. It sums
to one if −π(x)≠z, since the filled y at x+v(Z(x)) is −π(x).
Within ker π this gives a simultaneous exact tiling for all full
fibers after translating them into the kernel, and the packing
condition for the short fiber. The shifts of this set by negatives
of the members of one translated full fiber partition the kernel.
Copy that partition to every coset with separate palettes, exactly
as in OneClass.md. This constructs a proper coloring with additive
index π. The cases w=212,106,53 are excluded by SixAxes.md, Pairs.md
and SpectralComplete.md respectively, leaving only 2 and 4.

The proof gives no reason why a proper D_r must exist. It cannot
be used to assume an index for all 212-colorings.
