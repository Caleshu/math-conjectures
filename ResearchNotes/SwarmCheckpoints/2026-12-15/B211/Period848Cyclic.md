# Cyclic parallelograms at period 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let A be the injective additive image of the 211 labels in the
cyclic group G of order 848. No translate of a parallelogram

    U={0,a,b,a+b}

packs by A when a,b generate G and both project nontrivially
modulo 53. We give a geometric proof. Several cases also work when
only one of the projections is nonzero.

For either step, the union of A and its translate by the other
step is independent along the first step and leaves four holes
on doubling. Both steps have even order. Otherwise the 16 cycles
of order 53 each need a hole. Since the steps generate and both
have nonzero projections modulo 53, at least one generates G.
Normalize a=1. Translate A freely; after all translations it still
satisfies the arithmetic identities

    h_i+h_j=h_(ij)+h_1      for ij≤211,

where h_i is the location of label i.

## Compression when one step is 423 up to sign

In any unit coordinates in which a=±423 and b has a representative
of absolute value at most 421, it is impossible that A lies in an
interval of width at most 424. Indeed use representatives
in that interval. The identities above must hold as ordinary integer
equalities. A discrepancy of ±848 would require the two labels on
one side to be at one endpoint and both on the other side at the
other endpoint. This would force ij=1 by injectivity and then i=j=1.

Reduce the representatives modulo 423 and subtract the representative
of h_1. This gives additive prime weights. A difference of 423 was
forbidden. A difference congruent to ±b modulo 423
within the interval is also forbidden, since b and b±423 up to sign
were all forbidden, and 846−421>424. This gives
a two-point packing at order 423, impossible by Period.md.

## When no holes are cardinal neighbors

Lift to the plane with coordinate map (i,j)↦ia+jb as in Period847.md.
Use the local geometry and corner permutation proof there, which is
independent of the number of holes except for the finiteness of the
rectangles. To justify that fact here, any infinite strip of aligned
tiles in a coordinate direction would be incident to a complete
column of cells parallel to that direction. No hole can occur in
the next column. Otherwise one of the tiles claiming a diagonal of
the hole would lie in this strip and would have to be a corner tile
there by the offset table. The next column of cells is therefore
covered by tiles extending outwards from it, since the preceding
column already belongs to other tiles. This gives a new infinite
strip, and induction in both directions would exclude all holes.
Hence all rectangles are finite.

There are now four rectangles modulo periods, with positive integer
widths and heights m_h,n_h and binary orientations c_h at the four
holes h. The horizontal and vertical successors α,β generate a
transitive abelian permutation group, thus a regular group of order
four (an element fixing one point fixes them all). With δ=αβ the
formulas of Period847.md are

    αh−h = (2m_h+c_h−c_(αh))a + (1−c_h−c_(αh))b,
    βh−h = (c_h+c_(βh)−1)a + (2n_h−c_h+c_(βh))b,
    m_(βh)=m_h+c_(δh)−c_(βh),
    n_(αh)=n_h+c_(αh)−c_(δh),       Σ m_h n_h=211.

If one successor is the identity then c and one dimension are
constant by the last formulas. That dimension must be one by
primality, so the corresponding displacement gives an arithmetic
progression, excluded by Progressions.md.

Suppose α has order two. The orientations in each α-pair must
coincide. Otherwise the displacement for α² is 2(m_h+m_(αh))a,
nonzero in G since a generates and m_h+m_(αh)≤211. Now sum the
n recurrence around an α-pair to get the same orientation in the
other pair. Thus m is constant on β-cycles and n on α-cycles.
If β has order four, the total area is even. If β has order two,
the total is a product of the two width and height sums, both
greater than one. Both alternatives are impossible.

Consequently α has order four. If b is even, the bit h+c_h modulo
two is invariant under α and reversed by β by the displacements,
which is impossible. Thus b is odd. Then both successors reverse
the parity of h. Hence β=α or α⁻¹. Reflect the vertical coordinate
if needed, as justified by the seam property in Period847.md,
so β=α. In the common successor order write k=Σc_i. We have

    m_i=M+c_(i+1),     n_i=N−c_(i+1),
    211=4MN+k(N−M−1),
    (4M+k)(4N−k)=844+4k−k².

Constant c gives area divisible by four. For k=2 the left product
is 4 modulo eight, unlike 848. Exchange axes to take k=1, since
this flips c and b now also generates G. From 847=7·11² and
M≥1,N≥2, the possibilities are (M,N)=(19,3),(30,2).

Start at h_0=0 with c_0=1, a=1, and put q=4M+1. The horizontal
successor gives h_1=2M+1, h_2=q+b and 2(q+b)=0. Since the holes are
distinct, b=424−q and h_3=−2M−1. The rectangles of anchors each
begin at h_i+c_i+(1−c_i)b, with steps 2 and 2b. Multiply by the
unit 425 and add 424. This keeps odd positions fixed and moves
even ones by 424. We obtain the following representatives with
common steps 2 and −2q.

    start         width     height
      1             M         N
     −2M            M         N
     −4M−1          M         N
     −6M−2          M+1       N−1

They lie between −4M−1−2q(N−1) and 2M−1, an interval of width
6M+2q(N−1)=424. The transformed a is −423 and the transformed b
is −q. The compression above now gives the contradiction.

## Two holes consecutive along a

Write W=A∪(A+b). Enlarge W by including the first of the two
consecutive holes. The enlarged set and its unit shift leave two
holes at 0 and 2L+1 after translating, by alternation around the
cycle. Hence the enlarged set consists of the odd numbers 1 through
2L−1 and the even numbers 2L+2 through 846.

If b is odd then W had 211 members in each parity. By starting
at the appropriate hole, take L=211. Keep the odd numbers fixed
and move the even ones by 424 as before. The interval is now
[0,422]. Both steps are odd, and the transformed b cannot equal
±423, so the compression applies.

Suppose b is even, say b=2k after reflection with 1≤k<212. The
step 424 is excluded by Period848Projection.md. Both parity
parts of W are nonempty. Otherwise A lies in one parity and packs
there with {0,b}, contradicting Period.md at order 424. Each part
of W is partitioned into pairs at step b. In coordinates of step
two these are matchings of cyclic step k on two intervals of
lengths summing to 423, one with a point removed. The shorter
interval has length l≤211 and both intervals have at least two
points. There can be no wraparound in the shorter one, so k≤l−1.
Then the longer one, of length 423−l, has no wraparound either.

In the complete interval all chains modulo k have even length,
so its length is 2nk. In the other interval exactly one chain has
odd length before deleting the extra point. Thus its length is
2mk±1, since the chain lengths differ by at most one. The case
k=1 gives an arithmetic progression. Otherwise k divides 211 or
212 and k≤210, so k divides 212 and the second length is 2mk−1.
Take the hole at 0 so that the complete interval comes first,
giving L=2nk and n+m=212/k=:l' in the earlier coordinates.

The matching on each even chain starts with its first point and
uses every second point as a member of A, since the positive step
cannot wrap. In the second interval the deletion must be in the
residue chain of its k-th point, at an odd position on that chain.
The deletion is at 4nk+2k+4jk for 0≤j<m. Consequently the possible
residues x of A modulo 4k are all in [0,2k]. To see this explicitly,
the odd entries have residues 1,3,...,2k−1, the ordinary even chains
have residues 2,4,...,2k−2, and the split chain uses residue 2k
before the deletion and 0 afterward.

Use these representatives x_i for the labels. The product equations
hold as integer equalities after subtracting x_1. Indeed a discrepancy
of ±4k would force two inputs at the same endpoint opposite x_1.
The smaller of those inputs is at most 14. Multiplication by this
input takes every prime through 13 to a label, forcing the residues
of all those primes to be endpoints as well. Then the original
additive weights of the first six primes are multiples of 2k,
so their subgroup in G has order at most 848/(2k)≤212. By averaging over translates of U, some preimage in L is an
independent set of density at least 1/212 with this period bound
on the first six axes, contrary to OneSix.md.

Write each position uniquely as x_i+4k z_i with z_i modulo l'.
These z_i are now also additive after subtraction of z_1. In any
fixed z the x positions have differences of absolute value at least
two, because the step a=1 was forbidden. Use coordinates z and x/2 on circles of
circumferences l' and k. To verify unit square separation one
must also rule out separation 0 or 1 in x across the wrap. At z<n only the odd
residues occur, with span at most 2k−2. At z≥n only the even residues
occur. Of 0 and 2k at most one occurs for a given z, by the split
chain. Hence again the span is at most 2k−2. This is the impossible
rectangular packing of RectangleComplete.md.

## Two holes consecutive along b

When b also generates, exchange axes and apply the preceding case.
Otherwise b is even with g=gcd(b,848) in {2,4,8}, since it has
even order and nonzero projection modulo 53. Write r=424/g. Each
b-cycle consists of one residue class modulo g, of length 2r.
Write A_i for the part of A on this cycle, and m_i=|A_i|, with
indices modulo g. The corresponding part of W=A∪(A+1) has size

    m_i+m_(i−1)=r−q_i,

where q_i≥0 is half the number of holes in this cycle. There are
two units of q in all and the alternating sum of q is zero by this
equation. There are therefore two exceptional cycles, one of each
parity, with q_i=1.

First suppose all m_i>0. On each full cycle W alternates in step b,
hence is a single residue modulo 2g on that cycle. The same support
restriction holds on the exceptional cycle with consecutive holes,
since one can add a point to make W alternate there. Translate to
put the other exceptional cycle at zero. Then on every edge from
i−1 to i for 1≤i≤g−1 the residues of A_i and A_(i−1) modulo 2g
must differ by +1, by the common support of A_i and A_(i−1)+1
on i. After a further shift by g if necessary, A has representatives

    x_i+2g z_i,     0≤x_i≤g−1,     z_i in C_r,

where here i denotes an input label again. The product equations
for x hold over the integers because 2(g−1)<2g. Therefore x,z
both become additive on subtracting their values at label 1.

Fix z and mark the positions x in [0,g−1] occupied in that row.
Every consecutive pair in the interval has exactly one mark,
except possibly a single pair with no mark. Such a pair can only
occur at x=j−1,j where j is the other exceptional cycle, which
is odd. Indeed on every internal cycle the W positions have one
common residue modulo 2g and cover all r values of z except the
one deletion at j. Thus each row either alternates or has a single
double vacancy at an even index followed by an odd index. In the
latter case alternation outward leaves both endpoints vacant.
In either case the span is at most g−2 and consecutive marks
are forbidden. The coordinates z and x/2 on circles of lengths
r and g/2 again give the prohibited unit square packing.

Finally suppose some m_i=0. Around the cycle the recurrence

    m_(i+2)−m_i=q_(i+1)−q_(i+2)

has just one positive and one negative contribution in either
parity, possibly canceling. Hence every m in this same parity is
at most one. There are at most g/2≤4 labels in this parity. In
the original additive coordinates all 14 squares are even. A prime
p≤5 with odd image would supply at least six odd labels p n².
If the least such prime p is between 7 and 13, use p n for
1≤n<p, again at least six. Thus only primes above 13 have odd
image and on every input there is at most one such factor, of
multiplicity one. Subtract one from every odd prime weight, leaving
all original even weights fixed. This moves odd labels down by
one and leaves even labels in place. The resulting additive images
in the even subgroup pack with {0,b}, because the two contributions
are selected from the original disjoint translates by U−1. This
contradicts Period.md at order 424.

The last count used g≤8. In particular this proof does not cover
all cyclic parallelograms when b lies entirely in the factor of
order 16. Nor does it treat a pair of steps generating a proper
subgroup.
