# Arbitrary coloring on all but one of 210 phases

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Suppose h from the exponent lattice L to H=C210 places the 211
labels at every phase once with a single duplication. Let M=ker h,
n=210, and take any 209 phases. The induced subgraph uses at least
210 colors by one clique. This note gives conditions for equality,
with no assumption of a group action on colors. Equality is necessary
in any 212-coloring reserving a disjoint palette for the other phase,
since that phase contains an edge.

Translate the domain to make the omitted phase zero. Translate the
label set by subtracting one of its duplicated labels. Call the new
set A, with labels 0,b in phase zero and a_i in each phase i≠0.
Write r=a_105. Then 2r and b are in M.

Here are two necessary conditions for a 210-coloring of this subgraph.

* There are characters χ of M of nontrivial p-power order for each
  p dividing 210, satisfying the reflection and determinant conditions
  below. A character satisfying those conditions and of order 2 or 4
  must distinguish the duplicates, i.e. χ(b)≠1. A character of order
  3 must also distinguish them. For exact order 3^k with k≥2, χ(b)
  has order at most 3^(k−1).
* If a_i+a_(−i)=0 for some i≠0 then 2b and 2r are periods of every
  exceptional missing-color indicator. In this case there must be
  a character of order at least nine of 3-power order satisfying
  the conditions, and it is trivial on b and 2r. In particular on
  no finite quotient of M of 3-exponent at most three can the
  exceptional missing-color assignment be periodic. A sufficient
  condition for the hypothesis here is that the subtracted label t
  satisfies t²=u v with u,v labels outside the duplicated phase.

## The equations

Take a single color indicator f, zero off the induced subgraph.
Set Bf(x)=Σ_(a∈A) f(x+a), and use B* for the reflected shifts.
When h(x)≠0 the two cliques contain exactly 210 members of the
subgraph, hence all colors. At phase zero they contain 209. Thus

    Bf=1−m,   B*f=1−m',

with m,m' binary supported on phase zero. Over large boxes in M
each color has limiting relative frequency 1/n in each occupied
phase, and so does m on phase zero. Indeed, in a subsequential limit
the first equation on each nonzero row i gives the sum of the phase
frequencies plus the ith frequency equal to one. This determines
the frequencies and then the equation at zero determines the mean
of m. Boundary errors vanish for the finitely many shifts involved.

Commuting B and B* gives B*m=B m'. At a nonzero phase i this reads
m(x−a_i)=m'(x+a_(−i)). Using i=105 first gives m'(y)=m(y−2r).
Thus every

    a_i+a_(−i)−2r,    i≠0,

is a period of m. At phase zero the relation becomes

    (1+T^(−b))(1−T^(b−2r)) m=0,

where T denotes translation. If some a_i+a_(−i)=0, then 2r is a
period and this relation makes 2b a period too.

Choose representatives s_i of the phases, s_0=0, and write P(T)
for the n by n matrix for B, with entries

    P_ij=Σ_(a∈A, h(a)=j−i) T^(s_i+a−s_j).

Let D(T) be its minor deleting row and column zero. The centered
functions F_i=n f(·+s_i)−[i≠0] and w=n m−1 on M satisfy

    P F=−e_0 w,       F_0=0.

The adjugate gives D(T)w=0. At augmentation D(1)=n since the full
matrix is I+J for the all-ones matrix J. The other equations on m
above also annihilate w. PrimeFrequency.md now gives, for every p
dividing n, a nontrivial p-power character χ on M with

    D(χ)=0,
    χ(a_i+a_(−i)−2r)=1   for every i≠0,
    (1+χ(b))(1−χ(b−2r))=0.                                 (1)

One may include any other known periods of m among these requirements.
Changing representatives conjugates P(χ) by a diagonal matrix and
does not affect the minor. P(χ) itself is invertible, as reduction
modulo a prime over p sends it to I+J of determinant n+1. Thus the
00 entry of its inverse has to vanish.

## Order 3 and higher 3-powers

Suppose χ has exact order 3^k and write χ(v)=ζ^g(v), with ζ a
primitive root of that order. By (1) we have χ(b)=χ(2r). Choose
c in M with 2g(c)=g(b). Subtract c from all labels, which only
multiplies P(χ) by a scalar, and choose s_i=a_i−c for i≠0. We have
g(s_i+s_(−i))=0. The new matrix has entries ζ^(κ_ij) off the
diagonal and ζ^μ+ζ^(−μ) on the diagonal, where

    κ_ij=g(s_i+s_(j−i)−s_j),     μ=g(c).

Choose integral representatives making κ skew-symmetric with zero
diagonal and zero row and column at phase zero.

Replace ζ by z and let U(z) be the 00 entry of the inverse matrix.
Its power series near 1 has coefficients integral at 3, as n+1 is
a unit there. It has constant term n/(n+1), zero linear term by
skew-symmetry, and quadratic coefficient, modulo 3,

    U_2 = μ² − (1/2) Σ_(i,j) κ_ij² − Σ_i t_i²,
    t_i=Σ_j κ_ij.                                           (2)

Indeed with C=(I+J)^(−1)≡I−J and matrix expansion P_0+κ(z−1)
+V(z−1)²+..., the quadratic inverse term is CκCκC−CVC. Its first
summand at 00 is minus the sum of squared row sums since κ has zero
first row and column and total zero. The off-diagonal quadratic
terms are κ_ij(κ_ij−1)/2, and the diagonal terms are μ² with
n−1 of these affecting the 00 entry. This gives (2).

To evaluate the two sums also in the nonsplit case, choose an integer τ
representing g(n s_1) modulo 3. For 0≤i<n choose 3-integral rational
numbers k_i reducing to g(s_i−i s_1) modulo 3, with k_0=0, and put

    v_i=k_i+i τ/n.

Choose the lifts to have v_(−i)=−v_i, using k_105=−τ/2 and
k_(n−i)=−k_i−τ at nonzero paired positions. The required residues
agree by g(s_i+s_(−i))=0. Each

    v_i+v_(j−i)−v_j

is 3-integral and reduces to κ_ij by the carry in the phase sum.
Its row sum is n v_i and the sum of its squares over all i,j is
3n Σ_i v_i² by expansion, since Σ_i v_i=0. Hence

    Σ_i t_i² ≡ τ² Σ_i i² ≡ −τ²,
    Σ_(i,j) κ_ij² ≡ (3/n) τ² Σ_i i² ≡ −τ²   modulo 3.

Here n/3=70≡1, and 3n k_i² and 6iτ k_i vanish modulo 3. Thus
U_2≡μ² modulo 3.

For k=1, (ζ−1)²=−3ζ. Dividing the identity U(ζ)=0 by 3 and
reducing modulo ζ−1 gives μ²=1, since n/(3(n+1))≡1. In particular
χ(b)≠1. For k≥2, 3 is divisible by (ζ−1)^6, so dividing instead
by (ζ−1)² gives μ=0 modulo 3. This proves the claimed restrictions.
The power series argument only requires the expansion through degree
two with remainder divisible by (ζ−1)³, since the determinant at ζ
is a unit at ζ−1.

## Orders two and four

Suppose χ(b)=1. By (1), χ(2r)=1 and χ(a_i+a_(−i))=1. Use the
same matrix with c=0, μ=0 and skew lifts κ. We may again expand
the inverse entry at 1, now with 2-integral coefficients. Its
constant term n/(n+1) is divisible by two but not by four, and
the linear term vanishes. This suffices to rule out ζ=−1.

For ζ of order four it suffices to prove U_2 even, since (ζ−1)²
is twice a unit. The same calculation before (2), grouping the two
opposite off-diagonal entries before reduction, gives

    U_2 ≡ Σ_(i<j) κ_ij² + Σ_i t_i²    modulo 2.

The second sum vanishes since Σ_i t_i=0. Write χ(v)=ζ^g(v).
We have g(n s_1)=0 modulo 2, since n s_1=2(105s_1−r)+2r.
Thus w_i=g(s_i−i s_1) modulo 2 obeys w_0=0, w_(−i)=w_i, and

    κ_ij ≡ w_i+w_(j−i)+w_j.

In the sum over i<j the first and last terms use each position
n−1 times, and each nonzero difference d occurs n−d times. The
result is the sum of w_i over even i, zero by pairing with −i
since 105 is odd. This rules out order four as well.

The argument is conditional on reserving a separate palette for
one phase. It gives no obstruction to fully mixed palettes. Even
with that reservation, higher-order characters have not been
excluded.
