# Restrictions in every single layer of a 212-coloring

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

These inequalities apply to an arbitrary proper 212-coloring without
assuming any action on colors. A layer fixes the exponents of primes
outside a chosen subset of primes, leaving the others free on the
integer lattice. A period on one layer need not be a period on any
other layer. Period subgroups may also differ between colors.

**Consequences.**

* Every layer with the first eleven prime exponents free, through 31,
  uses at least 211 colors. The same holds for any larger initial set.
* On every layer with free primes through 67, at least 157 of the
  212 color indicators have no period subgroup of index at most 212
  on that layer.
* On every layer with free primes through 103, at least 187 of the
  color indicators have no such period subgroup there.

In particular fixing even one layer in the indicated ranges to a
coloring on a quotient of order at most 212 cannot work. The other
layers are completely unrestricted in these assertions.

## Frequencies

For the chosen set of free primes let s be the number of labels
supported there, and r=211−s. Assume s>r. Write y for the fixed
outer coordinates. Pass to limiting layer frequencies f_c(y) of
each color c, using a common subsequence of growing boxes on the
free axes. A diagonal subsequence exists by countability. Translate
a clique base point through the same boxes. Let h_c(y) be the
limiting frequency that c is missing. Thus

    s f_c + W f_c = 1−h_c,

where W is the sum of the r shifts by the nonzero outer parts of the
remaining labels, with multiplicities. The finite shifts on the free
coordinates disappear by the boundary estimate. We have nonnegative
h_c summing to one. Define d_c=1−211 f_c. Then

    d_c = (211/s) Σ_(j≥0) (−W/s)^j h_c,

where the series converges uniformly since r<s. Keeping only even
terms or only odd terms gives

    Σ_c max(d_c(y),0) ≤ s/(s−r),
    Σ_c max(−d_c(y),0) ≤ r/(s−r).                           (1)

For instance the first bound equals (211/s)/(1−r²/s²).
Each absent color costs one on the left of the first bound.
For the first eleven primes we have s=145, r=66, giving fewer
than two missing colors. This proves the first assertion.

## A period for just one color

Now take the free axes through a prime P from 67 through 103.
Outside them there are k primes in (P,105], each with the cofactor
pair 1,2, and twenty singleton primes above 105. Hence

    r=20+2k,    s=191−2k,    0≤k≤8.

Fix one layer y. Suppose a color c is present and its indicator has
a period subgroup on these free axes of index m≤212. Write H for
the quotient, h for the quotient map and B for the s labels in
this layer. Their images must be distinct by independence, so
m≥s and h(B)−h(B)=H since 2s>m. Thus the color consists of one
coset, say at z∈H, and f_c(y)=1/m.

If m≤210 the clique equation gives the following deficit on the
neighboring layers, with weights b_q=2 or 1 for their block sizes.

    Σ_(q>P) b_q max(d_c(y+e_q),0)
        ≥ −s d_c(y) ≥ s/210.                                (2)

For m=211 or 212 we instead use the size-two blocks. Write
a=h(t_2). This element has order at least 53, since its first
eight multiples are distinct and m is 211 or 212. Consider the
free points H∖h(B), at most 37 in number, joined by edges of
displacement a. They form paths or isolated points, since the
ambient cycles have length at least 53.

For each of the k pair primes q take the conditional frequency
of color c on the neighboring layer y+e_q inside each h-residue
u, refining the subsequence if necessary. Put that frequency as
weight on the pair

    {z−u, z−u+a}.

All nonzero weights lie on free edges and, summing over q, give
a fractional matching. Indeed, fixing the base residue v on layer y,
the label in B with image z−v, if present, already gives color c.
Otherwise the conditional frequencies with input residues v and
v+a at the neighbors sum to at most one, by the same clique.
These are precisely the weights incident to z−v. The total edge
weight is m Σ_(q pair) f_c(y+e_q).

A matching of size k would extend the projection h to an additive
injection of all labels into H. Use the edge starts as prime weights
and then place the twenty singleton primes at unused points.
There are at least twenty such points. This contradicts the direct
checks for orders 211 and 212 in SixAxes.md. For k=0 this already
excludes the two orders. For k>0 a fractional matching on paths
has weight at most the maximum matching size, by covering a path
with every second vertex starting at the second. Consequently

    m Σ_(q pair) f_c(y+e_q) ≤ k−1,
    Σ_(q pair) max(d_c(y+e_q),0) ≥ k−211(k−1)/m ≥ 1.

Thus (2) holds for these orders too, even with the stronger right
side 2 because the pairs have weight two.

## Counting across the colors

Let b be the number of present colors having some period of index
at most 212 on the chosen layer. Sum (2) over them and use (1)
at every neighboring layer to get

    b s/210 ≤ r s/(s−r),    hence b≤floor(210r/(s−r)).

At most one color is absent. For P=67 the bound is floor(7560/139)=54,
giving at least 212−54−1=157 colors without such a period. For P=103
it is floor(4200/171)=24, giving at least 187. The proof only uses
the finite direct additive check from SixAxes.md, in addition to
the explicit counts and clique inequalities given here.
