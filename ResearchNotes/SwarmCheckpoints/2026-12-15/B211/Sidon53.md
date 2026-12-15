# A 53-point Sidon projection cannot pack all 211 labels

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let P=Fp² for p=53 and J be either abelian group of order four.
Let A be an additive image of the 211 labels T in G=P × J, injective
on T. A subset U of G of size p is a packing complement here if all
the sums A+U have unique representations. Suppose that U projects
to a Sidon p-set B in P, meaning its p(p−1) ordered nonzero
differences are all distinct.

**Theorem.** Such a packing is impossible. In particular any
212-coloring on this group quotient would have 212 classes of
size 53 and none could have a Sidon projection. This includes rules
whose class projects to a parabola, with completely arbitrary
remaining J-values. The proof does not assert that all projections
are Sidon. It uses SpectralComplete.md at the final step.

The equal sizes for a coloring follow by the packing bound, since
|G|/211=53+53/211. The argument below only needs one packing.

## Missing differences form a line

Write D for the p points of P outside the nonzero differences of B,
including zero. This set is symmetric. For z in P let m(z) be the
multiplicity with which A projects to z. For any z with m(z)>0,

    Σ_(d in D) m(z+d) ≥ p m(z)−1.                         (1)

Indeed fix a copy at z. Its translate z+B meets the translate for
every other copy at z in p points, and meets the translate for every
copy outside z+D exactly once. The projected capacity is four, so

    p(m(z)−1)+211−Σ_(d in D)m(z+d) ≤ 3p,

giving (1). On the nonempty set S where m takes its maximum this
means that for every z in S at most one d in D sends z outside S.

Write n=|S|≤211. For a nonzero d let b_d count z in S sent outside
by d. Then b_d=b_(−d). For any two nonparallel d,e,

    b_d + b_e ≥ 2√n.

In the absence of full lines, each occupied line parallel to d or e
has an outgoing step in its own direction. The two line counts
have product at least n. If one line is full, all p lines in the
other direction are occupied with at most three full, which is
more than enough for the bound.

Group D∖{0} into its 26 sign pairs. Four disjoint pairings of two
nonparallel sign pairs would give

    n ≥ Σ_(d in D) b_d ≥ 16√n,

which fails. Take a maximal such matching. The at least 20 unused
sign pairs all lie on one line L. If at least four sign pairs were
outside L, they could be matched to four of these. Therefore
a=|D∖L| is 0,2,4 or 6.

Every L-coset meeting S has at least p−a−1≥46 points in S. The set
R of these cosets has size at most four. Project the a outside
points of D to P/L. A repeated nonzero shift there would preserve
R by the one-exception condition on S, impossible as p is prime.
Thus these shifts are distinct. For every r in R at least a−1
shifts stay in R, so a≤4. If a=4 then |R|=4 and R−R has at most
five points, contradicting Cauchy–Davenport.

Suppose a=2 and take coordinates with L vertical. If n_i counts
B in column i, then Σ n_i(n_i−1)=2 since exactly two nonzero
vertical differences are represented. Thus one column is double,
one empty, and the rest single. By affine coordinates take the
empty column to be 0 and the double to be 1. The two nonvertical
missing differences have first coordinates ±1, since the number
of differences with first coordinate d≠0 is Σ_i n_i n_(i+d),
equal to p except at ±1. A shear of the second coordinate makes
these missing differences (±1,0).

Let F(i) be the field sum of the heights in column i. For every d
the sum of the heights of all differences with first coordinate d
is zero by the description just given and by symmetry at d=0.
Expanding with n_i=1+[i=1]−[i=0] gives

    0 = F(1+d)−F(d)−F(1−d)+F(−d).

Hence F(i)+F(1−i) is independent of i. Many disjoint pairs of
single columns i,1−i therefore supply the same sum of two points
of B, contradicting the Sidon condition. This proves D=L.

## All but one transverse position are full

Use coordinates with L vertical. Then

    U = {(x,f(x),c(x)) : x in Fp},

and for s≠r the difference f(x−s)−f(x−r) permutes Fp as x varies,
since every nonvertical difference occurs once. Let A_s(t) be the
subset of J at the projected position (s,t). Write q_s for the
maximum of |A_s(t)| over t. By (1),

    p q_s−1 ≤ Σ_t |A_s(t)| ≤ p q_s.

Each nonempty column thus has at least 52 points. At most four are
nonempty, and the total 211 forces Σ_s q_s=4. There is a unique
exceptional (s0,t0) where |A_s(t)|=q_s−1. All other positions
have cardinality q_s. Write I={s:q_s>0}.

At each (x,y), the projected count from A+U is consequently four
except when y=f(x−s0)+t0. There the count is three. Write γ(x)
for the unique missing J-value at that position.

## A short independence argument

Fix a character η of J. For h≠0 modulo p and ζ a primitive p-th
root define

    M_(s,h) = Σ_t Σ_(j in A_s(t)) η(j) ζ^(h t),
    v_(s,h)(x) = η(c(x−s)) ζ^(h f(x−s)).

At each x, summing the occupancy equation weighted by η and ζ^(hy)
gives the vector identity

    Σ_(s in I) M_(s,h) v_(s,h) +
        ζ^(h t0) η(γ(x)) ζ^(h f(x−s0)) = 0.                (2)

For some h≠0 the vectors v_(s,h) are independent. Moreover, if
η(γ(x)) is not proportional to η(c(x−s0)) as a function of x,
one can make them independent even after appending the last vector
of (2). To prove both assertions, use the mean-square inner product
on x. When appending a vector, subtract its orthogonal component
along v_(s0,h) and normalize, ignoring the global scalar ζ^(h t0).
Equivalently orthogonalize and normalize the two functions η(γ(x))
and η(c(x−s0)) before multiplying by their common phase.
All columns now have norm one. For two columns with different s,r
their inner product has the form

    p^(-1) Σ_x a(x) ζ^(h(f(x−s)−f(x−r))),

where Σ |a(x)|²=p. Here at most one normalized factor is not
unimodular. Summing squared absolute values over all h gives one
by the permutation property and orthogonality. The average over
h≠0 is at most 1/52. The Gram matrix minus identity therefore has
average squared Frobenius norm at most 5·4/52<1. At some h its
operator norm is less than one, proving independence.

The appended independence contradicts (2). Hence for every η the
ratio η(γ(x)−c(x−s0)) is constant. Characters separate points, so
γ(x)=c(x−s0)+j0 for a fixed j0 in J. The holes are exactly
(s0,t0,j0)+U. Adding this point to A therefore gives an exact tile.

## Reduction to an additive index of 53

One can use PlaneComplete.md now, or the following direct argument.
For the enlarged A the last term of (2) is absorbed into the first
sum. For some h≠0 the first vectors are independent, so each
M_(s,h) vanishes. The same is true for every h≠0 by Galois
conjugation fixing fourth roots of unity, since p is prime to four.
This applies for each character η. Fourier inversion in both t and
J now makes A_s(t) a fixed subset J_s of J independent of t.

Consequently the four points (s,j) with j in J_s tile Fp × J with
the complement {(x,c(x))}. Their differences can be separated by
four colors on that group, using the four translates of the complement
as color classes. Together with the additive second coordinate in P
this gives a coloring of the arithmetic exponent lattice with additive
index 53 and four residual symbols. The second coordinate is onto
since all 53 values occur on the 211 labels. This contradicts
SpectralComplete.md and proves the assertion.
