# One dense independent set on the first five axes

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let U be an independent set of upper box density at least 1/212
on the full lattice. Suppose the subgroup of its periods on
the first five axes L5 has index m≤212. Then m=211.

The remaining order is not excluded here. In particular this
is a restriction on a single dense class. For a whole coloring
with a common period, the same conclusion is necessary by taking
a densest color.

## Ratio cliques

The 108-clique in FiberLarge.md already shows m≥108, and since
2·108>212 its differences cover the whole quotient of L5 by
the period subgroup. Indeed any two translates of its image
intersect. Thus in each layer y of the outer primes above 11,
U is either absent or consists of one quotient position. Write
P(y) for its presence indicator and δ for the mean along a
sequence of growing boxes with all needed pattern means
convergent. We have δ≥m/212 by the uniform boundary estimate
in L5. Fixed translates have the same means.

Moreover the same 108-clique consisting of reduced n/d with
n in {1,...,12,14,15,16}, 1≤d≤12, can be enlarged by all
15 fractions n/13 with the same numerators. Cross products
are at most 16·13=208. Thus if y and y−e_13 are both present,
m≥123. Indeed varying the common L5 translation gives one
quotient point hitting U per label in this clique, necessarily
distinct. Two such neighboring layers do occur by δ>1/2.

Use a second clique of fractions with numerators at most 19 and
denominators at most 11, again reduced. There are 108 with
numerator smooth through 11. For the count there are 87 through
numerator 12, then 5,6,6,4 more at 14,15,16,18 respectively.
For each further numerator 13,17,19 there are 11. Cross products
are at most 19·11=209. Hence if m≤129 no present layer y can
have two present neighbors among y+e_i for i in I={13,17,19}.

## An averaging inequality

The usual translate of the 211 labels gives

    84 P(y) + Σ_j b_j P(y+j) ≤ m,

with one term for each other outer displacement j. Here b_(e_13)=15,
b_(2e_13)=1, and b_(e_p)=floor(211/p) for p≥17. The sum of the b
is 127. Write α_j for the probability both endpoints are present,
and β_j for the probability both are absent, using a translation
invariant measure from the box averages. We have α_j=2δ−1+β_j.
Multiplying the displayed inequality by P(y) and averaging gives

    (m−84)δ ≥ 127(2δ−1) + Σ_j b_j β_j.                        (1)

For 123≤m≤128, fix i in I. If y,y+e_i are both present the
two neighbors y+e_k for k in I other than i are absent. At
least one of y+e_i+e_k for those two k is absent as well,
by the second clique at y+e_i. Thus α_(e_i)≤2β_(e_i),
so β_(e_i)≥2δ−1. Inequality (1) now gives

    (m−84)δ ≥ (127+15+12+11)(2δ−1).

Substituting δ≥m/212 requires m(414−m)≤165·212, already false
at m=123 and increasing throughout this interval.

For 129≤m≤209 drop the last sum in (1). We get
m(211−m)≤127(212−m), false throughout by concavity of the
difference and checking the two endpoints. For m=210 every
present layer needs at least one absent neighbor, but there are
just 43 possible displacements, so δ≤43(1−δ), impossible.

## Order 212

Now δ=1. Take a translation limit with every layer present by
the usual zero-absence union bound on each finite box. The 212
translates of this set by representatives of the quotient partition
the lattice into independent sets. This is a proper coloring with
a common period of index 212 on L5. Its restriction of periods to
the first four axes has index dividing 212 and at least 68 by
the 7-smooth labels. Index 106 fails by smooth106 in period.py,
and 212 by FourAxes.md. This completes the stated result.

At m=211 a layer with all 43 neighbors and itself present must
exist by the union bound. This gives distinct images in C211 of
all 211 labels, but the offset of 169=13² need not be twice the
offset of 13. Thus the ordinary additive check does not by itself
settle this case.
