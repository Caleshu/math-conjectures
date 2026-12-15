# Two holes and five points at order 1057

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

A proper coloring factoring through a quotient of order 1057
would give a 211-element set A of projected labels and a
five-element color class U with unique representations in A+U,
as in Period.md. We rule this out. Here H is cyclic, of order
1057=7·151. The differences of U generate it, since otherwise
every coset of the generated subgroup would need a hole, as its
size is prime to five. There are only two holes h,k.

## Symmetry

Let ζ have order 1057 and evaluate by the character x↦ζ^x.
Then A(ζ)U(ζ)=−ζ^h−ζ^k is a cyclotomic unit. Indeed ζ^(k−h)
has odd order greater than one, and 1+ζ^(k−h) is a unit by
dividing 1−ζ^(2(k−h)) by 1−ζ^(k−h), two conjugates. Thus
U(ζ) is also a unit. Its ratio to its conjugate is a root of
unity by Kronecker's theorem, since it has absolute value one at
every conjugate. It is ±ζ^j, the roots in this cyclotomic field.

The difference of 1_U and ±1_(j−U) therefore vanishes on every
primitive character by Galois conjugacy. In C7 × C151 this means
the array is a sum of a row-only function and a column-only one.
Its support has at most ten entries, so some column of length
seven is entirely zero. Every column is consequently constant.
The negative sign is impossible since the sum would be ten, not
divisible by seven. With the positive sign the sum is zero and
the array has at most one nonzero column, so it vanishes.

Translate to write U={0,±a,±b}. The progression case b=±2a or
a=±2b is excluded by Period.md, as the step generates H.

## A small boundary

Use the two orientations for good centers of Period1056.md.
At most four centers are bad, at most two per hole. Thus one
orientation occurs at a set X of at least 104 good centers.
After possibly negating b, put

    u=2a+b,    v=a−2b,    B={0,±u,±v}.

Then u,v are nonzero, generate H, and |X+B|≤|X|+4. If u=±v
then up to a change of generator U={0,±1,±3}, handled below.
Suppose |B|=5. We claim B is a progression.

Choose Y of size at least two and at most |X|, of minimum size
with |Y+B|≤|Y|+4. For any nonempty Z of size at most 422,
Kneser's theorem gives |Z+B|≥|Z|+4. Indeed if the stabilizer
is trivial this is immediate. A proper nontrivial stabilizer
has size at least seven and B meets at least two of its cosets.
The case Z+B=H also satisfies the bound.

Any two distinct translates of Y thus meet in at most one point.
Otherwise their intersection and union have total growth at most
eight on addition of B by submodularity, forcing growth four
on each and contradicting minimality. Also Y cannot have a
nontrivial period since then the growth four would be divisible
by at least seven. In particular |Y+B|≥5|Y|−10 by the pairwise
intersection bound among its five translates. Hence |Y|≤3.

If |Y|=2 the two translates of B have intersection four, so B
is one run of five terms at the step given by their displacement.
No complete orbit fits since nonzero steps have order at least
seven. Symmetry and odd order then give u=±2v or v=±2u.

If |Y|=3, the fifteen representations on seven points require
at least nine equal-sum pairs, by balancing their multiplicities.
Each pair of distinct elements of B contributes at most one,
since any nonzero ordered difference of Y occurs at most once.
Thus at least nine of the ten pairs of B would have differences
belonging to the three directions of Y, here meaning values
identified up to sign. The six differences

    u, v, 2u, 2v, u+v, u−v

have respective multiplicities 2,2,1,1,2,2 before coincidences.
Unless u=±2v or v=±2u, the only possible coincidences require
u=±3v or v=±3u. In that case the shorthand B={0,±1,±3} in
a generating coordinate gives multiplicities 2,3,2,2,1 for
1,2,3,4,6. No three directions cover nine pairs. This proves
the claim.

## Exceptional shapes

When u=±2v or v=±2u, solving the two displayed equations for
u and v either makes a or b zero or gives, up to signs and
generator, U={0,±3,±4}. In the latter case differences forbid
cyclic gaps 1,3,4,6,7,8 between centers. Thus gaps are 2,5
or at least 9, with neighbors of a gap 2 necessarily at least
9 since sums 4 and 7 are forbidden. The excess of the gap sum
over 5·211 is only two. Without gaps 2 this is impossible. If
there are l gaps 2, the gaps next to them occupy at least l+1
positions, since the circle has odd size and they are isolated.
For example there are l distinct immediate successors and any
run of at least two other gaps adds another position. The excess
is then at least 4(l+1)−3l>2, impossible.

Finally when U={0,±1,±3}, differences forbid gaps 1 through 4
and 6. Thus the gaps are all five except for a single seven.
It follows that A is a progression of 211 terms at the generating
step five. In those coordinates take the integer interval of
211 consecutive representatives containing zero, the label of
1. Every product identity with product at most 211 must hold in
the integers since the discrepancy is of magnitude at most 420,
less than 1057. Reduction modulo 211 gives a forbidden length-211
logarithm. This finishes the proof.
