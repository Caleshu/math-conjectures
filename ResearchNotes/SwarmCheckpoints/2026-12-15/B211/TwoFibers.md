# Bipartite unions of two fibers of an additive map

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Write L,T,t_i as in BinaryShift.md. Let h:L→G be onto with G abelian
of order 212, d≠0, and consider the subgraph induced by

    h⁻¹({0,d}).

This subgraph is never bipartite. No periodicity or regularity of
the hypothetical two colors is assumed. All finite exclusions quoted
here are in the same directory. Suppose otherwise.

## A character test

Put h_i=h(t_i), K=⟨d⟩, m=|K|. A duplicate is a pair of distinct
labels with h_i=h_j. A directed contact has h_i−h_j=d. Then there
is a character λ of L taking values in roots of unity of two-power
order and a common such root ρ satisfying

    λ(t_i−t_j) = −1 on duplicates,   ρ on directed contacts.

Indeed on ker h the bit flips at every duplicate difference, and is
invariant at the difference of any two contact differences by walking
from the first fiber into the second and back. These prescriptions
therefore define a sign homomorphism of the subgroup they generate.
Extend it to L using divisibility of the group of dyadic roots of
unity and a Smith basis. If there are no contacts put ρ=1.

Conversely the two semicircles of λ on the first fiber and of −λ/ρ
on the second give two colors, with each semicircle half-open. This
gives an exact test for bipartiteness. For even m one can partition
G into translates of {0,d}, using a different two-color palette on
each. This gives a coloring of L with period subgroup ker(h,λ).
In particular an image of order at most 424 is impossible by Period.md.
For m=2 or 4 the palette splits over G/K with index 106 or 53, already
impossible by Pairs.md or SpectralComplete.md.

If ρ^m=1 twist λ by a character of G taking d to ρ⁻¹ (extend the
character from K). Now λ is one on all contact differences. Its
semicircle bit f is opposite on duplicates and identical on contacts
at every translate. Thus h+d f would color L properly, contrary to
BinaryShift.md. Hence ρ^m≠1.

Let n_z count labels with h_i=z. Translating T shows n_z+n_{z+d}≤2
at each z. The elementary cycle count in BinaryShift.md applies.
All d-cycles but one are full. The deficient one has m−1 labels.
A full cycle of singles would give ρ^m=1 by traversing it. Thus all
full cycles alternate doubles and empty places. This excludes m=53.
The only m left are 106 and 212.

## Exclusion of m=106

Use A=h mod K and B=h mod 2K as in the last part of BinaryShift.md,
and Y:G→F53 with Y(d)=1. In every case of the alternating full cycle
there except the last one (full class A=1, least marked prime 17),
the construction there gives an additive Z:L→(1/2)Z, constant on
each B-class of labels, with difference ±1 between the two B-classes
inside any A-class in which both occur. Use the same assignments
0,1,1/2 as written there, interpreted as rationals before reduction
modulo 53. Then

    (A, Y∘h−Z mod 53)

is an additive pair index. Indeed two labels with this index equal
have either identical B and h, or h-difference ±d with the sign of
the Z-difference. The character λ·(−ρ⁻¹)^Z, choosing one square root
for exponent 1/2, takes value −1 on every such nonzero difference
between labels. Its semicircle bit completes the coloring, impossible
by Pairs.md.

In the exception, all primes through 11 have B=0. If B(13)=0 use
the same capacity-two check of smallcaps.py. Otherwise the 84 labels
smooth through 11 belong to the majority B-class in A=0. The minority
has size r≤20, since among the 100 labels smooth through 13 only
the 15 labels 13n with 1≤n≤16, n≠13 have nonzero B, and at most
five further labels have A=0. Thus the single string has length
2r+1≤41. It contains all labels 13n for n≤16 smooth through 7.
Write l_n for the signed distance along that string from 13 to 13n.
All l_n lie in an interval of width 40 containing zero and are even.
Also h_n=l_n d and λ(t_n)=ρ^{l_n}. For a product ab≤16 of these
cofactors, l_a+l_b−l_{ab} is divisible by 106 and has absolute value
at most 80, hence vanishes. Extend the prime values additively on
the first four axes.

Each 7-smooth label through 211 is a product of at most three such
cofactors. In a minimal decomposition any two factors have product
over 16, so four would have product over 256. The extended l values
thus lie in an interval of width at most 120. Two of these 68 labels
must have the same h since |2K|=53. Their l values differ by ±106
since they must have opposite λ. Hence ρ^106=−1 and ρ has order 4.
On the first four axes λ is now a sign and h takes values in 2K.
The period quotient of the constructed coloring on those axes has
order dividing 106, contrary to counting or smooth106 in period.py.
This finishes m=106.

## The cyclic generator case

Take m=212 and d=1. Let A=h mod 2, with primes of A-value one
called marked. If A has an additive integer lift W taking only values
0 and 1 on T, use the additive pair index (h−W)/2 mod 106 and the
semicircle bit of λ·(−ρ⁻¹)^W as above. This excludes the case of no
marked prime or least marked prime q>14 by counting marked factors.
Thus q≤13. The order of ρ is at least 8 since ρ^212≠1.

There is a string S of 2r+1 consecutive singles, 0≤r≤105. The
complement alternates empty places and k=105−r doubles, beginning
and ending empty. The minority parity has exactly r labels, all on
the string. For a signed integer interval [a,b] representing S write
f_i for the position of a single, g_i in [b+1,a+211] for a doubled
label, so h_i is its position modulo 212. On S we have λ(t_i)=Cρ^{f_i}
for one common C by the contacts.

## Transport between majority labels

Put δ=ρ^212. A permitted link between two majority labels i,j
has t_i−t_j=t_v−t_w for two minority labels v,w. In particular

    h_i−h_j=ℓ mod 212,    λ(t_i−t_j)=ρ^ℓ,    ℓ=f_v−f_w,    |ℓ|≤2r.

We will use specified links only. On a doubled label put

    R_i=λ(t_i)ρ^{−g_i}.

Linked doubled labels have R_i=R_j since g_i−g_j−ℓ is a multiple
of 212 of absolute value at most (210−2r)+2r=210. Therefore on
a connected set of doubled labels h is injective, since a duplicate
would require opposite λ-values. If a doubled label i is linked
to a single j then

    R_i=Cρ^{f_j+ℓ−g_i} ∈ {C,Cδ⁻¹}.

Indeed the exponent lies between −211−2r and 2r−1, so its only
possible multiples of 212 are −212 and 0. Consequently on every
connected set with a single, all doubled labels have R_i in
{C,Cδ⁻¹}. This follows by following a path to the first single.

Write c=floor(211/q). A prime p>c occurs in just one block p n
with n<q. In particular n is unmarked in the sense of having no
marked prime factors, and p occurs only to the first power.

### If the minority has A=0

Here f_1 can be chosen zero, so C=1. We have q≤7, since otherwise
all 68 labels smooth through 7 would inject into the even subgroup
C106, excluded by smooth106 in period.py.

The A-one labels having a marked factor p≤c are connected by links.
Indeed p n links to p via n and 1, and p links to q via qp and q².
This set contains at least 139−r labels since c≥30 and 139 labels
are smooth through 29 (100+12+11+9+7). Thus it contains a single,
since a connected doubled set has size at most k=105−r.
The other A-one labels are blocks p n for marked p>c, each connected
by links to p via n and 1. They are treated below.

### If the minority has A=1

All A-zero labels consisting of unmarked primes through c are
connected to 1 by removing primes p one by one, using links via qp
and q. Call this collection U. All A-zero labels with marked factors
are connected to q². Remove unmarked primes as above (none can
exceed c), replace marked primes by q via links between marked prime
labels, and if necessary remove factors q² via q³ and q. That last
operation is needed only if q≤5, when q³ is available. In fact
for q≤5 this also connects q² to 1. Remaining A-zero labels form
the blocks p n for unmarked p>c, each connected by removing the small
factors of n.

The component of 1 contains a single. For q≤5 it contains at least
139−r labels by the smooth count above. For q=7 it contains at least
139−17−r, still exceeding k. Indeed among the 139 labels at most 17
have two prime factors at least 7 counting multiplicity. The possible
pairs start with 7 paired with 7,11,13,17,19,23,29, contributing
4+2+2+1+1+1+1, then 11 paired with 11,13,17,19 contributing four,
then 13² contributing one. For q≥11 this component contains the
7-smooth labels, so if entirely doubled they would inject into the
even subgroup, again impossible.

If 1 is single choose f_1=0, giving C=1. Otherwise initially choose
g_1=0. Then R_1=1, so C is 1 or δ by the link argument. In the latter
case translate both position intervals by 212, giving C=1 with
g_1=212. Thus we may always take C=1 and, in the doubled case,
g_1 in {0,212}.

The set connected to q² needs attention if it contains only doubled
labels. At q² we have

    R_(q²)=ρ^{2f_q−g_(q²)}.

The exponent is a multiple of 212 in [a−211,b−1]. The normalization
at 1 gives a≥−211 and b≤211, so it is 0 or −212. This suffices for
the entire connected set.

## Finishing both cases

We have chosen C=1. Except for the majority blocks p n with p>c
containing only doubled labels, every doubled label has R_i in
{1,δ⁻¹}. Call those with this prescription anchored. On each
exceptional block R_i is constant.

Make a graph with one vertex per exceptional block and a separate
vertex for each anchored doubled label. Join vertices representing
the two labels at a common position. The values R on the two ends
are opposite, so this graph is bipartite and values within a
component differ only by sign.

If ρ has order at least 16 then 1 and δ⁻¹ are not opposite. Give
this graph signs with all anchored vertices positive. Define a new
character taking value 1 on all primes except the exceptional block
primes, where it takes the given sign. Such a prime occurs only in
its block, once per label. The character flips on all duplicates
and agrees on all contacts since all contacts are between singles.
This contradicts BinaryShift.md as in the initial character argument.

If ρ has order 8, both possible anchored values are signs. Retain
them and choose signs on the exceptional blocks respecting the edges.
Adjust λ only at the exceptional primes to realize these normalized
signs, possible by the block identity. The character conditions are
preserved. For each prime p the adjusted λ(t_p) is ρ to a power
congruent to h_p modulo 4. This holds also at singles since C=1.
Thus (h,λ) has image of order at most 424, previously excluded.

This proves the statement for every G,d. It only concerns the graph
induced on two fibers of an additive map. It does not force any two
color classes of a general coloring to be such fibers.
