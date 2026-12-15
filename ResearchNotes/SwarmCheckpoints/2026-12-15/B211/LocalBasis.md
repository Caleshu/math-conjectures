# Local monochromatic differences on any connected set of shifts

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This strengthens LocalGroup.md. Use the lattice L and exponent labels
T of 1,...,211. Take a finite set of nonzero shifts V in L for which
the graph on T joining labels differing by ±v, v in V, is connected.
In particular the 47 prime unit vectors suffice, since dividing out
one prime at a time connects every label to zero. Other spanning
choices are allowed.

Let U be an independent set of limiting density δ≥1/212 along boxes
of growing minimum side lengths. Define

    D(V) = ⟨ (U−U) ∩ (V+T−T) ⟩.

One may instead count only differences occurring with positive
limiting frequency after passing to a subsequence. The two definitions
each give the following assertion.

**Theorem.** Either D(V)=L or δ=1/212 and [L:D(V)] is 2 or 4.
In the latter case a proper 212-coloring with additive group index
L/D(V) exists, possibly different from an original coloring.

Thus the connected set need not contain a translate of T, and a
single dense class suffices. There is no proof that a connected V
with D(V) proper must exist. The full-lattice alternative is a
substantial remaining case.

## Projected changes

Take an invariant probability measure from the orbit closure as
in LocalGroup.md and let f be a sample indicator. It is independent
with E f(x)=δ. Work almost surely, including all translates of each
conclusion. Let π:L→H=L/D(V) and assume H is nontrivial. Write m_j
for the number of t in T projected to j. A point x is a hole when
x+T has no hit, and otherwise has value y(x)=π(t) for its unique
hit at x+t. At each point the probability of j is m_j δ and the
hole probability is β=1−211δ≤δ.

Use both signs of every v in V. At two nonholes x,x+v one has

    y(x+v)=y(x)−a,       a=π(v).                             (1)

Indeed the difference of their hits belongs to the defining set
of D(V) or its negative, with the positive-frequency convention
justified by invariance and countability. Comparing the two marginal
distributions as in LocalGroup.md gives

    Σ_j (m_j−m_(j−a))_+ ≤ β/δ ≤ 1.                           (2)

For any nonzero a from these shifts the sum cannot be zero.
Otherwise m is constant along a-cycles, so the order of a divides
211 and must be 211. The support is a single such cycle containing
zero, and it generates H. This would be an additive injection
of T at order 211, excluded by Wang–Wang Section 3.

Thus (2) is equality for every nonzero projected shift. Such a
shift exists since V generates L. Hence δ=β=1/212. On every such
step there are no consecutive holes. The value just before a hole
is the unique j with m_j−m_(j−a)=1, and just after a hole it is the
unique j with m_j−m_(j+a)=1. This follows because the entire hole
mass at the opposite end is needed to account for that discrepancy.

## The projected multiset

Call v active if a≠0, and inactive otherwise. For each nonempty
proper level E={j:m_j≥l}, the loss |E∖(E+a)| is at most one at
each active step. In fact the loss is one at each. Some generator
changes E since the shifts generate H, and if E had a nontrivial
period the one-element loss at that generator would be a union of
nontrivial period cosets. By summing the losses over levels in (2)
there is exactly one nonempty proper level. Thus m is constant plus
the indicator of a nonempty proper E.

If E is a singleton we call this one extra, and if its complement
is a singleton we call it one missing. If both descriptions apply
take one missing. Otherwise if both sizes are at least two, H is
cyclic and every active projection is a generator or its negative,
with E a single interval in these coordinates. Here are details.

* If H is infinite, a generator of infinite order from the list
  exists by finite generation. The set E is finite and consists of
  one run in one such orbit. Since m has finite support, m is the
  indicator of E. Its size 211 would already give an injection by
  reducing the interval modulo 211, since it contains zero and
  generates H. This excludes infinite H, including the singleton
  possibility by the total count.
* For finite H take any active step a. The a-cycles are full or
  empty except for exactly one partially occupied cycle with one run.
  If H/⟨a⟩ has multiple points then all cycles other than the partial
  one are of the same type. Indeed neighboring counts differ by at
  most one along any generator, and full and empty counts differ by
  at least two. The Cayley graph on the quotient stays connected
  after deleting the partial vertex. A finite connected graph has
  a vertex whose deletion keeps it connected by taking a spanning
  tree leaf, and vertex transitivity gives this at every vertex.
  Thus the partial count differs by one from full or empty, contrary
  to the size assumptions. Hence a generates H. The interval E of
  length between 2 and |H|−2 loses just one point only at steps ±a,
  as seen by counting the overlap of two cyclic intervals.

## One missing

Here m_j=l−[j=z] with l|H|=212. Fill every hole with the projected
value z. The forced transitions above now give (1) everywhere for
active v. Thus Z(x)=π(x)+y(x) is invariant under the subgroup
generated by the active shifts, which maps onto H. The recentering
argument of LocalGroup.md applies unchanged. In detail choose v(j)
in this subgroup mapping to j. Set f'(x)=f(x+v(Z(x))).
Every hit is in ker π, since f(u)=1 forces Z(u)=π(u). Also

    f'(x+t)=f(x+t+v(Z(x)))      for all t in T.

Indeed any hit at u forces Z(u−t)=Z(u)=π(u) by the actual labels
witnessing both values. If either side is one this observation and
the invariance give Z(x)=Z(x+t). This step does not require t in V.

The sum of f' on x+T is therefore at most one and is one whenever
−π(x)≠z, since the filled value at x+v(Z(x)) equals −π(x).
This gives the exact tilings by the full fibers and the packing
for the short fiber on ker π. Translating the support of f' by
negatives of a full fiber translated into the kernel partitions
the kernel. Copy to all cosets with separate palettes. This gives
the claimed additive index. The orders 212,106,53 are excluded
respectively by the direct test in SixAxes.md, Pairs.md and
SpectralComplete.md. This leaves 2 and 4.

## One extra with several directions

If m is constant plus one occurrence at z, the two neighbors of
a hole in any active direction have value z. Let A be the set of
nonzero projections of the signed shifts. Since we have disposed of
order two, A has at least two elements. At any inactive neighbor of
a hole the value is either a hole or z. Otherwise from a hole x
and a neighbor x+c of value j≠z, the next point x+c+v for every
active v must have value j−π(v), as only z can precede a hole.
It must also have value z by using the inactive step from x+v.
This is impossible for two different projections.

Consequently it is impossible for one coset of the active subgroup
to have only holes and z values. The same property would pass to
each inactive neighbor coset by (1) and the preceding observation,
then to all of L. Every hit u exhibits all projected values at u−T,
and there must be a hit since two consecutive holes are impossible.

For active v,w with distinct projections, x a hole forces x+v+w
a hole, by comparing the two possible incoming z values. This makes
v+w a period of the set of holes by using both signs. If A is not
contained in {a,−a} for any a, the same holds for equal projections.
Indeed choose an active b whose projection differs from both signs
of theirs and add the periods v+b,w−b. All even active walks from
a hole would now end at holes, with z on all odd walks. This is the
impossible coset just discussed. Therefore only the case A={a,−a}
remains, and a generates H.

## The cyclic case and an integer height

In every remaining case write H=C_w with w≥3, active projections
±1, and E the interval {l,l+1,...,l+b−1} modulo w, 1≤b≤w−2.
Write u=l+b−1. At a hole the next value in a positive active step
is u and the previous one is l. For two positive steps v,v',
the displacement v−v' is a period of the holes. Otherwise at
x+v−v' reached from a hole x by the two orders one would have
to see both u+1 and l−1, unequal since b≤w−2.

Each inactive step c is also a period of the holes. Indeed if
x is a hole and x+c a nonhole of value j, considering x+c+v
and x+c−v for a positive step shows

    j in {l,u+1} ∩ {u,l−1}.

This is impossible unless b=1. In the latter case j=z=l=u,
and x+c+v and x+c−v are both holes by (1). More generally a pair
of points separated by c, one a hole and one z, becomes a pair
of the opposite types after any active step. This follows by
applying (1) at the z end and the known z value at the neighbor
of the hole. Iterating gives a whole active coset of holes and
z values, already excluded.

To permit relations among the chosen shifts, pass to a free
lattice L' on a list of generators obtained from V by orienting
each active one positively. Let ρ:L'→L map the basis to this
list, and let g:L'→Z give height one on the active generators,
zero on the others. We have πρ=g modulo w. Choose lifts t' of
the labels t along a spanning tree in their connected graph,
starting at zero. The heights of these lifts fill an interval
[L0,R0] of integers, since they change by at most one on every
tree edge. There are at least two heights since T generates H.

Pull f, the holes and the y values back along ρ. The holes are
unions of complete height levels by the periods proved above,
which generate ker g in L'. Choose a sample with a hole at zero
and infinitely many hole levels in both directions. This exists
by the positive hole probability and recurrence under one active
shift. More explicitly, a last or first hole on the integer orbit
has probability zero by stationarity and disjointness of its
translates. The argument applies almost surely at every translate.

## Between consecutive holes

Translate two consecutive hole heights to 0 and K+1, with K≥1.
On the levels 1 through K the value y is constant on each level
and decreases from u by one per step, ending at l. Hence
K≡b modulo w. If a hit has height d, it forces nonholes at every
height in [d−R0,d−L0] by using the actual lifted labels. Whenever
this interval meets [1,K], it must therefore be contained in [1,K].
Hits serving the first level have d=1+R0 and the label used there
has height R0. In particular R0≡u modulo w. All hits serving the
run have heights d≡1+R0 modulo w by (1) and the value at level one.

Average the pulled-back function on each level along boxes in
ker g, using a common convergent subsequence. Denote the resulting
means by f_d. Translating by each lifted label changes the averages
only by boundary errors after the change of height. Define

    P(X)=Σ_(t in T) X^(R0−g(t')),
    F(Y)=Σ_(j≥0, 1+R0+jw≤K+L0) f_(1+R0+jw) Y^j.

The coverage equations on the run give the polynomial identity

    P(X) F(X^w) = 1+X+...+X^(K−1).

Indeed a hit at height d contributes to the coefficient indexed
by d−g(t')−1, and every such contribution lies within the run.
If K=b<w this already forces F constant. Otherwise write K=kw+b
with k≥1. Comparing the residue classes of exponents zero and b
modulo w shows F(Y) divides both 1+Y+...+Y^k and 1+Y+...+Y^(k−1).
Their difference is Y^k, so F is constant.

It follows that the K label heights are equally populated.
As there are 211 labels, a prime number, and at least two heights,
K=211 and each label height occurs once. The same argument applies
to every finite run. Thus all holes form precisely the levels
congruent to zero modulo 212. Membership is invariant under the
kernel of ρ, so g mod 212 descends to L. The 211 consecutive distinct
heights give an additive injection at order 212, a contradiction.
This finishes the proof.

The argument uses no assumption on a color action or periodicity
of U. All exclusions of small indices are the earlier finite or
spectral results specifically cited above.
