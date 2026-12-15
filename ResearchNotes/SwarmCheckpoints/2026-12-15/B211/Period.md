# No period quotient through order 845

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Scope.** A 212-coloring of the arithmetic exponent lattice L, if one
exists, has no period subgroup of finite index at most 845. This is a
restriction on the size of a periodic example. Arbitrary colorings need
not have any finite-index period subgroup. No conclusion of 213 follows.

Use T={t(n):1≤n≤211} as in SixAxes.md. The present argument uses the
six-axis period theorem there, including its finite checks. For a quotient
h:L→G of order m through which the coloring factors, write A=h(T). Its
211 elements must be distinct. For every color class U in G the sum A+U
has unique representations. Indeed a repeated representation would put
two equal-colored points at a difference from A−A. Thus |U|≤floor(m/211).
If m=211q+r, 0≤r<211, the bound of 212 classes forces r≤q. When m≤845,
q is at most four and some U has size q. For r=0 the packing is a tiling,
which lifts to L and gives a forbidden 211-coloring (use the 211 translates
of U as classes). For q=1 the only additional case is order 212, excluded
by SixAxes.md or the direct injection check. The cases left to consider are

    423, 424, 634, 635, 636, 845.

## A cyclic progression observation

If U is a progression of q terms with step generating G, identify G with
Z/m so the step is 1. The circle images h(t)/q, in circumference m/q,
are separated by at least one. Number them in increasing order from 0,
whose input is 1. The 211 gaps have total excess r/q over one each.
When r<q, an oriented arc between points of this set has as many steps
as the floor of its length. For ab≤211, the arc from h(b) to h(ab)
and that from 0 to h(a) are equal in length. The ranks therefore give
an additive injection modulo 211, which is impossible.

This also excludes r=q. If the ranks are not additive, the two arcs for
some product differ by a step, so their length is integral, and likewise
after exchanging a and b. Thus h(a)/q,h(b)/q,h(ab)/q are integral. If all
positions are integral we have an additive injection modulo 212. Otherwise
the partial sums of the gap excess, increasing from 0 to 1, show that the
integral positions in signed coordinates are consecutive integers −v,...,u.
Write c=210−u−v for the number of nonintegral positions. Those lie in
the interval [u+1,211−v] of length c. For integral positions the rank
modulo 211 equals the signed coordinate modulo 211. Failure of rank
additivity requires the sum of the two signed coordinates to differ
from the signed product coordinate by ±212. Both summands then have the
same sign and each has absolute value at least 212−u−v=c+2. Their
distances to the nearest multiple of 212 are also at least c+2.
Consequently adding either cannot take a nonintegral position to another
nonintegral position. Since min(a,b)≤14, every prime p≤13 multiplies
that smaller factor to an input ≤211. Its position must be integral.
The first six weights therefore generate a group of size at most 212,
contrary to SixAxes.md.

## One and two holes

At 423 the step of the two-point U generates G. Otherwise every coset of
the step subgroup has odd size and hence at least one hole. Apply the
progression observation.

For any one-hole sum A+U translate the sets to make the hole zero.
In the group ring write J for the sum of the group elements and 1 for
the identity. Then AU=J−1. The convolution of A with −U is again a
packing since (−U)−(−U)=U−U, so A(−U)=J−g for some group element g.
Multiplication by A is invertible over the rationals since J−1 is.
Thus −U=gU, in multiplicative group-ring notation. In other words U is
centrally symmetric. At 634 the group is cyclic (634=2·317). A reflection
has at most two fixed points, so a symmetric three-set has one fixed point
and is a progression. Its step generates since otherwise every proper
coset of its span has size coprime to three and at least one hole.
At 845 the group has odd order. A symmetric four-set has no fixed point
and can be written after translation as {0,a,b,a+b}. The 422-element
set W=A+{0,a} and W+b are disjoint and omit one point. As at 423, b
generates the group. Alternation around its odd cycle gives W as 422
successive points of step 2b. With these coordinates choose W=[0,421].
Then A and A+a partition this interval. Take the sign of a to make the
ordinary positive step d at most 421 (swapping the two parts if needed).
There is no wraparound in a pair of points of the interval. Each residue
chain modulo d in the interval must have even length. Consequently d
divides 422 with even quotient, so d=1 or 211. In either case A is itself
a progression of length 211 with a generating step. In these coordinates
A lies in a signed integer interval [−v,210−v] containing zero. Every
product relation on T lifts to integer addition since the discrepancy
has absolute value at most 420, less than 845. Reduction modulo 211 is
again impossible.

At 635=5·127, U must generate the cyclic group by differences, since
each coset of a proper subgroup would have at least one hole. Some
difference is a unit. Indeed a triple of points in a product of two
prime fields for which every pair shares a coordinate is constant in
one coordinate. Scale and translate to U={0,1,a}. The two omitted points
have distinct residues. Evaluate the sum identity at a primitive 635th
root ζ. On taking the norm over the primitive characters the two holes
give a product of modulus one, since their ratio is a nontrivial root
of odd order d and Φ_d(−1)=1. Thus the algebraic integer 1+ζ+ζ^a has
norm 1, positive by conjugation. Reduce that integer modulo 5081 using
the primitive 635th root 2 there. The enumeration in period.py gives
only a=2,318,634, all progressions with generating step. The progression
observation applies.

## Three points at order 636

First suppose U has repeated residues under projection to C3. Three
equal residues would allow only 3 floor(212/3)=210 elements of A.
For a 2+1 split write U={0,a,b}. Its differences generate G. To see this,
put K=⟨a,b⟩. Its order is divisible by three just once. A full packing
in any K coset would give counts x_i for the three C3 classes of A
in that coset, satisfying 2x_i+x_{i−1}=|K|/3 after a cyclic relabeling.
All x_i would equal |K|/9, impossible. Thus each coset has at least
three holes and there are only three in total.

Let f=1_A. The sums of f on all translates of either U or −U are 0 or 1,
with exactly three zeros in each orientation. Two such triangles sharing
an edge, {x,x+a,x+b} and {x+a+b,x+a,x+b}, show that
|A minus (A+d)|≤3 at d=a+b, and by rechoosing the reference vertex also
at 2a−b and 2b−a, and their negatives. These generators include 3a and
3b in their span and have nonzero projection to C3, so they generate G.
The bound adds along a path. Every one of a,b,b−a translates A disjointly
and must therefore have distance at least ceil(211/3)=71 in this graph.

The breadth-first check in period.py enumerates all triples of this
type in C636 and C318 × C2, identifying translations, changes of reference
point, permutations and simultaneous multiplication by a unit. The only
survivor is {0,1,213} in C636. Its difference 212 has order three, so
A projects injectively modulo 212, impossible by the direct check.

We may now write G=H × C3 with |H|=212, U={(u_i,i):i=0,1,2}.
Translate to u_0=0 and let K≤H be generated by u_1 and u_2.
In any coset of K × C3, A contains at most k=|K| points by packing.
All but one coset are full and one has k−1 points. In each of the
three phase layers the sum A+U consequently has exactly one hole,
and likewise for A−U. Applying the shared-edge inequality separately
on each phase gives, for any phase slice S⊂K of A on that coset,

    |S minus (S+d)| ≤ 1 for d=u_1+u_2, 2u_1−u_2, 2u_2−u_1.

The bound is zero in full cosets. The three shifts generate K since
their span contains 3u_1 and 3u_2 and 3 is a unit on H. Thus on each
full coset all points have the same phase and project bijectively to K.

If one shift vanishes, U is an arithmetic progression, treated below.
Otherwise, on the exceptional coset every slice has size 0,1,k−1 or k.
Here are details. If 2≤|S|≤k−2 and a shift d generates a proper nontrivial
subgroup, at most one d-cycle is partial and that cycle is a single run.
One of the other shifts generates the quotient by d. Consecutive cycle
counts around that quotient have total positive variation at most one.
Hence their range is at most one. Every full or empty cycle is then of
the same type and the lone partial one can cost only one point, impossible.
Thus all three nonzero shifts generate K. A slice is an interval in the
cycle determined by one shift. An interval of size between 2 and k−2
loses at most one point under another nonzero shift only for a shift by
±1 in that cycle. The three shifts cannot all be ±1 since the first is
the sum of the last two and k≥4.

If all k−1 exceptional points belong to a single phase, projection to H
is injective on A. Otherwise k−1≤3, and the only remaining divisor of
212 with this possibility is k=4 with three singleton phases. In this
case the three differences of U of phase 1 have distinct K coordinates
(their coincidence would give a progression). They sum to zero, hence
the unused K coordinate is the sum of all of K. The three corresponding
differences of A must all use that unused coordinate and also sum to zero.
This forces the unused coordinate to be zero, so K=C2 × C2 and the
three exceptional points have identical H coordinates. In H=C2 × C2 × C53
the difference set of U is precisely the six elements with last coordinate
zero, nonzero Klein component and nonzero C3 component. This is mode 4
in smallshape.cpp.

## Progressions at 424 and 636

At 424, a two-set U has step of even order. An odd order greater than one
could only be 53 and would leave at least eight holes. At 636 a progression
step has order divisible by three by the residue analysis above. Thus
for q=2 or 3 the step has order qk with k dividing 212. In each step
cycle at most k points of A can occur. All cycles are full except one
with k−1, and all points in a full cycle agree in phase modulo q along
the cycle. If k=1, quotient by the step gives an additive injection to
order 212. If k=212, use the circle argument. The other k are 2,4,53,106.

For k=2 or 4 the step lies entirely in the factor R of order 4q when
G=R × C53. A nonzero C53 component of h(t(2)) is forced since an
entire column can hold only four labels. Normalize it to 1.
For q=2 the cases up to automorphism are C8 with step 1 or 2, and
C4 × C2 with step (1,0). At q=3,k=2, projection to H is injective.
Indeed each full cycle has two points of the same phase and the
exceptional cycle is a singleton. For q=3,k=4, R=C12 with step 1.
These four cases and the nonprogression case above are exactly the
five modes of smallshape.cpp. Each available-row mask enforces avoidance
of all nonzero differences of U as well as equality. Another mask
requires uniform phase on the full cycles. When two points violate
uniformity, that can happen only in one exceptional column. For k=2
the ordinary masks alone suffice. The root intersection can test
uniformity on just one cofactor per distinct column as a preliminary
filter, before testing all points at insertion. The same prime order,
interchangeability and symmetry reductions as in Quadratic.md apply.

For k=53 or 106 normalize the step in R × C53 to (w,1).
Here R has order 4q and w has order q or 2q respectively. The cases are

| q | R | w at k=53 | w at k=106 |
|---|---|---|---|
| 2 | C8 | 4 | 2 |
| 2 | C4 × C2 | (2,0) or (0,1) | (1,0) |
| 2 | C2³ | a nonzero element | none |
| 3 | C12 | 4 | 2 |
| 3 | C2² × C3 | (0,0,1) | (1,0,1) |

These follow by scaling cyclic coordinates and elementary basis changes.
The cosets of ⟨w⟩ in R identify the step cycles, and the phase is the
coordinate along w modulo q since 53 is prime to q. The longshape.cpp
program first enumerates row assignments for six primes obeying capacity
and uniformity except possibly in one cycle. It stores the possibilities
as a prefix tree. If the first four row weights generate a group of
order at most two, the 68 smooth labels would have to inject into a
subgroup of C106. The direct test in period.py excludes this. If the first
six row weights generate a group of size at most four, SixAxes.md excludes
the coloring. For each remaining prefix the search assigns C53 weights,
avoiding the q−1 multiples of the step in both directions and the point
itself. Simultaneous negation of all weights permits the first column
weight to be in 0,...,26. The search tests every newly assigned point.

## Checking

Run python3 period.py, and the checks in SixAxes.md. Compile smallshape.cpp
and longshape.cpp separately with clang++ -std=c++17 -O3. Run

    ./smallshape 0 0 8 0 53 90
    ./smallshape 1 0 8 0 53 90
    ./smallshape 2 0 8 0 53 90
    ./smallshape 3 0 12 0 53 90
    ./smallshape 4 0 12 0 53 90
    ./longshape 0 9 27 90

The final parameter is a CPU timeout. Require DONE for every mode,
with no survivor in smallshape and zero final nodes in longshape.
Logs smallshape.log and longshape.log used smaller timeouts. In the
long-cycle runs no assignment even reached the point after prime 19.
This proves the stated finite-index bound only.
