# Arithmetic in the 53-candidate case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue SmallFiber.md where D=d+K and |K|=53. Put J=G/K,
write δ=d mod K, and let A=J/⟨δ⟩. Let Y be the coordinate
of h in the Sylow 53-group, identified with F53. The same
letters J and A denote the corresponding projections of h.
Call primes with A=1 marked. The element δ has order two.

Each J-position containing a duplicate forces its translate by
δ to consist entirely of holes. If there are two J-positions with
duplicates, all labels are in these two positions, one of them
zero. To generate J the other must generate a cyclic group of
order four. A prime through 13 could not have this value, since
its square would then use a third position. Hence all 100 labels
smooth through 13 have J=0. This is impossible by the capacity-two
check in smallcaps.py.

Thus let u be the unique J-position with duplicates, P the labels
there and F the labels in the two J-positions of the other A-value.
Since the holes number |B|+1 and include a whole 53-group,
|B| is 52 or 53. The labels at u+δ are absent. There are either
105 or 106 labels in P and 106 or 105 in F. Indeed if |B|=52,
all holes are at u+δ, while if |B|=53, every phase in u is double.
The two J-positions for F are single in every phase except possibly
one hole between them, so contain 52 or 53 labels each.

Let q be the least marked prime and c=floor(211/q). We have
q≤17 by the 112 labels smooth through 17, so c≥12.

## P cannot be the marked row

Suppose A(P)=1. Then every marked prime has J=u. Every unmarked
prime through c has J=0 by multiplication with q. For q≥7 this
puts all 2,3,5-smooth labels in J=0 with distinct Y values,
excluded by the first check of smallcaps.py.

If q≤5, use q³ to deduce 2u=0. Now every label supported through
c has J either zero or u. For q=2,3 there are at most 36 labels
using a prime above c≥70, fewer than 52 needed for J=δ. For q=5,
the 57 labels of A-value zero counted in FiberSteps.md, all smooth
through 41, would have J=0. This is too many.

## When P is the unmarked row

We must have u=0 because of the label 1. Every unmarked prime has
J=0, wherever it lies. We have q≤13 by the same capacity-two check
as before using all 13-smooth labels if q≥17. Put v=J(q). Using q²
and products of q with all marked primes through c shows 2v=0 and
all those marked primes have J=v. Since v and δ are distinct
nonzero involutions, J is the Klein group.

The remaining J-position w=v+δ must now consist solely of blocks
p n with J(p)=w, p>c, 1≤n≤floor(211/p)<q. Each such p occurs only
in this block and only once per label there. Again the count of
36 excludes q=2,3. This leaves q in {5,7,11,13}.

In particular among all h of order 212 a two-color fiber can only
occur with G=C106 × C2 and the row structure just described.
No sufficiency is asserted. The exclusion of the cyclic case uses
no assumption of periodicity of the original coloring.
