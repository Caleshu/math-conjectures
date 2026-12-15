# The two possible phase histograms at order 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G=H × C5 with |H|=212. Suppose A is an injective image
of the arithmetic labels under a quotient to G and U a
five-element packing complement. The case with U a graph
over C5 is excluded in FiveCross.md and its dependencies.
Use the five holes V,V' of A+U and A−U respectively.
By FiveOther.md U,V,V' are not graphs and the differences
of U span G. We work only with their phase histograms.

Up to affine transformations of the phases, the histogram n
of A has one of the two forms

    (43,42,42,42,42),      (41,43,42,42,43).                  (1)

In particular this applies to a coloring through such a group,
since each class in it would have exactly five points by the
packing bound. This conclusion uses only the exclusion of
graph classes, not the full symmetry exclusion.

## Setup

For a list of points with phases i write its mask in Z[C5],
with additive phases encoded as powers z^i. Denote the masks
of U,V,V' by m,v,v' respectively, and use bar to negate phases.
We have

    v=212J−n m,      v'=212J−n bar(m),      v bar(v)=v' bar(v'),

where J=1+z+...+z⁴. In particular at a primitive fifth root z
the first two products on the right determine the holes up
to a minus sign, and v,v' have the same absolute value there.
Five-element masks that are nonconstant have nonzero value
at z by cyclotomic irreducibility.

Use first and second power sums of phases over F5. A mask
of size five has translation-invariant first sum. The first
sum of v is the negative of that of m, and that of v' equals
that of m, by the two identities with n of size 211.
The possibilities below give a more precise table than (1).

## Zero first sum

If the first sum of m vanishes then, apart from a constant
phase, m up to translation has one of the forms

    I_i = 3+z^i+z^(−i),       II_i = 1+2z^i+2z^(−i),

where i=1 or 2. Indeed with three equal phases the two other
offsets about it must be opposite. With a pair of doubles the
offsets about the singleton must similarly be opposite, and
a single double with three distinct singletons has nonzero
first sum by comparison with J. A constant phase is impossible
for U since its differences generate G.

The second sums of v,v' are both the negative of that of m,
as the cross terms with the first sum of m vanish. They are
nonzero. The four masks above have distinct second sums 2i²
and 4i² respectively. Thus the type is unchanged and the
index i is replaced by 2i up to sign. Translate the phases
of U and A independently to center m,v at zero. Then
v'=v since m=bar(m). At a primitive fifth root divide −v by
m to get n there. With P_i=z^i+z^(−i) this gives

    m=I_i    ⇒   n=42J−1+P_i,
    m=II_i   ⇒   n=42J+1.

These can be checked by multiplication using z^5=1 and
J=0 at the root. The total 211 determines the constant
multiple of J.

## Nonzero first sum

Rescale phases so m has first sum one. Translate U to make
its second sum zero, possible since changing all its phases
by a adds 2a to the second sum. Translate A so its first
sum is zero. Then v,v' also have second sums zero, with
first sums −1,1 respectively.

There are exactly five normalized possibilities for the
first sum one and second sum zero. The table gives their
values together with twice those values at a primitive root,
using r=z+z^(−1) and s=z−z^(−1).

    type       mask                      twice the value
    F          4z²+z^(−2)                −5(1+r)+3rs
    G          3z+2z^(−1)                 5r+s
    H          3+z²+z^(−1)                5+(r−1)s
    E          1+2z+2z²                   2(1+r)s
    D          J+z^(−2)−z²               −2rs

Indeed the multiplicities must be 4+1,3+2,3+1+1,2+2+1
or 2+1+1+1. Each of these is one affine orbit after excluding
zero first sum. For the two with three sites, center at the
site of different multiplicity. The two other nonzero offsets
are distinct and not opposite, hence their ratio is two or
its reciprocal. Normalization is unique and the masks in the
table satisfy both conditions.

Both m and v' are in this table and v is the reflection of
one of the entries. At z=exp(2πi/5) the five squared moduli
are distinct. For example using 0.618<r<0.619, r²=1−r,
s²=−3−r gives values in (10,11),(16,17),(6,7),(9,10),(1,2)
respectively. Thus v'=bar(v). Canceling the nonzero bar(m)
shows that n is real at z.

Consequently −v/m is real, so the two table entries for m
and bar(v) must either both be purely imaginary, or both
have nonzero real part and opposite ratios of imaginary
to real part. For F,G,H the ratios after a common scaling
are −3r², 1+r, −r², with no opposite pair. This leaves
only D,E, both purely imaginary. Taking the ratios in the
table gives

    m=bar(v) in {D,E}      ⇒ n=42J+1,
    m=D, bar(v)=E          ⇒ n=43J−2−P_1 = 42J−1+P_2,
    m=E, bar(v)=D          ⇒ n=42J−1+P_1.

In all these displays the equalities for n are integral masks,
using the specified total. This proves (1). In particular no
class at this order could have phase multiplicities 4+1 or
3+2. The asymmetric nontransversal case is not resolved by
these histograms.
