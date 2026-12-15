# Missing colors and an exact tiling in one extra coordinate

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let L be the exponent lattice, T its 211 labels and define
Bf(x)=Σ_(a∈T) f(x+a), B*f(x)=Σ_(a∈T) f(x−a).
For a proper 212-coloring C, write H(x) for the missing color on x+T.
This note gives an equivalence. It does not assume H is proper
merely because C is proper.

For every x the 211 colors H(x−t), t∈T, all differ from C(x). Hence
H is proper exactly when no other color occurs in every one of the
211 cliques x−t+T at any x. Indeed the latter condition forces the
211 entries to be all the other colors, which tests H on all reflected
cliques, equivalent to properness since T−T is symmetric.

**The following conditions are equivalent.**

1. There is a proper 212-coloring for which H is proper.
2. Some binary function f on L satisfies B*B f = 210+f everywhere.
3. The 212-point set T'=(T × {0}) ∪ {(0,1)} tiles L × Z by translations
   with unique representations.

For 1 implying 2 take the indicator f of one color. Its indicator in H
is h=1−Bf and B*h=1−f by the observation above. This gives 2.

For 2 implying 3 pass to a translation-invariant probability measure
on the orbit closure of f. This can be obtained by averaging translates
over boxes and taking a weak limit. The displayed equation is closed
and holds at every translate almost surely. Its mean gives E f=1/212.
Define integer-valued functions on this probability space, initially
u_0=f at the origin, and use translations on the space in the definitions
of B and B*. Define recursively

    u_(k+1)=1−B u_k   forward,       u_(k−1)=1−B* u_k   backward.

Because B and B* commute, B*B u_k=210+u_k persists in both directions.
For example B*B(1−Bu_k)=211²−211·210−Bu_k=210+(1−Bu_k).
The two recursions are therefore inverses, so both hold at every
integer k. All means are 1/212. Whenever u_k is binary, invariance
and adjointness give

    E[(B u_k)²] = E[u_k(210+u_k)] = 211/212.

The same holds for B* in place of B. Both integer-valued variables
have the same mean as their second moment. They are binary since
j(j−1)≥0 on the integers with equality only at 0 and 1. Thus both
neighbors u_(k±1) are binary as well. Induct and choose one sample
where all these conclusions hold at every translate and every k.
Then u(x,k)=u_k at that translate satisfies

    Σ_(a∈T) u(x+a,k) + u(x,k+1) = 1,

which gives the tiling after reflection of its support.

For 3 implying 1, let u be such a binary function on L × Z. The
212 translates of its support by negatives of elements of T' partition
the lattice, and each is independent for the nonzero differences of T'.
Color by these translates. At every point all labels of T' have
different colors. Restrict to layer zero. The missing color on each
x+T is exactly the color at (x,1), hence is proper.

The passage through an invariant probability measure in 2 may change
the particular function f. For a periodic f one can take a finite
uniform orbit instead. Then every u_k is binary on that same quotient,
and the recursions are permutations on a finite collection of possible
layers. In particular the tiling is periodic, and if the original
period quotient was G, the new one is G × C_m for some finite m.

## The local obstruction to simply asserting 1

At one point x there is no contradiction merely from a second color
being present in all the cliques x−t+T. Represent differences by
positive rational numbers. For 1≤i≤210 take the permutation
π(i)=211−i. Replace π(1)=210 by π(1)=211 and append π(211)=210.
The ratios i/π(i) meet every row and column of the 211 by 211 matrix
of ratios once, and form an independent set. For the unchanged entries
their residue modulo 211 is −1, so a quotient of two different ones
cannot reduce to numerator and denominator at most 211. The new entry
1/211 cannot be adjacent to one of the unchanged ones i/(211−i)
since reduction of 211i/(211−i) leaves numerator 211i for i≥2.
For the other new entry 211/210, adjacency would require 211−i to
divide 210 and i·210/(211−i) ≤ 211. Since any proper divisor of 210
is at most 105, this is impossible for i≥2. The two new entries have
quotient 211²/210. None of these points equals the center 1.
This example is only a local matching for one color. It is not an
extension to a full coloring.

## Scope

The ordinary coloring question does not posit a proper missing color.
Even for the tiling in 3, the results Sylow.md and PlaneComplete.md
only cover certain finite abelian quotients. The equivalence holds on
the full lattice with no period assumption.
