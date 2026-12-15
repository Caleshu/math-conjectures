# Five-point transversals at period 1060

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G=H × C5 with H an abelian group of order 212, written
H=F53 × D with |D|=4. Write A for the injective image in G of
the 211 labels in the exponent lattice L under an onto additive
map. A proper coloring through G requires every class U to
have size five and A+U to have unique sums, since no class
can be larger. This note assumes one packing with

    U = {(u_i,i): i in C5}.

**Conclusion.** In projection to F53 × C5 the graph U must be
centrally symmetric, with nonconstant F53 entries. That is,
after a shift of the labels i and of the F53 coordinate the
entries are 0,a,b,−b,−a. There is no need for any equation on
the D entries in this conclusion. The proof in this note and
FiveCubic.md and FiveLift.md does not assume a classification
of homometric five-sets.

The packing itself gives a coloring with one class U and its
212 translates by H. Thus earlier single-color results apply.
In particular the C5 component of the label map must be nonzero
on at least one of the primes 2,3,5,7. Otherwise that coloring
has a common period subgroup of index dividing 212 on those
four axes. Its index is at least 68 and cannot be 106 by
smooth106 in period.py, or 212 by FourAxes.md. Also the F53
entries of U are nonconstant. Otherwise U is contained in one
coset of a subgroup of index 53 and the color just constructed
contradicts OneClass.md and SpectralComplete.md. These facts
use the earlier checks specified there.

## Holes and their two possible relations

Let V,V' be the holes of A+U,A−U respectively. Both are graphs
with one entry per phase in C5, since each summand of A
contributes one point to each phase. With bar for reflection
and * for convolution we have

    V*bar(U)=V'*U,        V*bar(V)=V'*bar(V').

This follows directly by substituting V=J−A*U, V'=J−A*bar(U),
where J is the constant one. In particular V' is a translate
of V or of bar(V). Here is a proof of this last assertion.

For a graph of five points write the five increments in H
between successive phases in cyclic order. Its difference
multiset records both the multiset of increments and the
multiset of the five sums of neighboring increments. These
determine the cyclic increment list up to reversal. To see
this, label the increments a,b,c,d,e in order around a
pentagon, distinguishing even equal entries. A second order
is another cycle on the same vertices. Compare the edges,
which represent the neighboring sums.

* If the two cycles share three edges they differ by a switch
  on two disjoint edges, say ab,cd replaced by ac,bd. Equality
  of those two sums as multisets gives b=c or a=d. Reversing
  the common path with these equal endpoints changes nothing
  in the ordered list up to dihedral symmetry.
* If they share two edges, the complement cycle of the second
  shares three with the first. Thus after cyclic relabeling and
  reversal the two orders are abcde and abecd. The remaining
  sums b+c,d+e,e+a must be a permutation of a+d,b+e,c+e.
  In the six possible matchings, indexed by the right-hand
  positions in left-hand order, the following equalities suffice
  for the required dihedral agreement by substitution.

      123     d=b, a=c        132     d=c, a=b
      213     a=c=e           231     c=d=e, a=b
      312     a=b=e           321     b=d=e

* Four shared edges are impossible unless the two cycles are
  the same, and one shared edge is excluded by complementation.
  For disjoint cycles, if any equal sums are matched on incident
  edges the two other endpoints have equal entries. Swap them in
  the second cycle to obtain a shared edge and apply the above.
  Otherwise each edge matches its unique disjoint edge in the
  other cycle. Thus with increments h_i we have
  h_i+h_(i+1)=h_(i−1)+h_(i+2). Their consecutive differences
  have period two, hence are constant. Five is a unit on H,
  so all the h_i agree.

Reversing the increments is reflection of the graph up to
translation, proving the assertion. The argument only needs
the absence of elements of order five in H.

## Centered projections

In the next formulas write u_i,v_i,v'_i for just the F53
coordinates. Translate U to make Σ_i u_i=0 and A independently
to make the sum of its F53 entries zero. Let n_i be the number
of members of A in phase i. Summing positions in each phase gives

    v_i=−Σ_j n_j u_(i−j),       v'_i=Σ_j n_j u_(j−i).             (1)

Indeed the sum of all F53 entries in the phase is zero.
In particular V and V' are already centered modulo 53.

On the space of zero-sum lists on C5 over F53 each cyclic
convolution is either zero or invertible. This follows since
the cyclotomic polynomial of order five is irreducible over
F53, by the order four of 53 modulo five. If v is nonconstant
and V' is a translate of V then the first convolution identity
above makes the projected U centrally symmetric. More explicitly
v'_i=v_(i−s) gives n*(bar(u)+τ_s u)=0 where bar(u)_i=u_(−i)
and τ_s u(i)=u_(i−s). Since v≠0 we may cancel n.

If v is nonconstant and V' is a translate of bar(V), we may
translate A in phase to make the reflection of the two hole
graphs in phase just negation. The sum constant of the H part
has zero F53 coordinate. In fact it can also be removed by
a translation of A in D whenever needed. For the latter point
use the relation V*bar(U)=V'*U. It makes the list of 25
differences V−U symmetric about that same sum constant.
Odd cardinality forces a fixed term, so the constant is twice
a group element. Choose the translating element with zero
F53 coordinate. We then have

    V*bar(U)=U*bar(V),    v'_i=−v_(−i).

By (1), n_i=n_(−i) modulo 53, using invertibility of u on the
zero-sum space. FiveCubic.md and FiveLift.md prove the claimed
projected symmetry in this case.

## Constant projected holes

Suppose v=0. Then v'=0 as well. Projecting V*bar(U)=V'*U
to F53 shows that the multiset of u_i equals its negative.
Some value occurs once since this is a nonconstant symmetric
multiset of five elements. If V' was a translate of bar(V),
we can now also write it as a translate of V. Indeed above
an F53 value y with u_i=y and u_j=−y both singletons,
the equation compares V minus the unique U point at −y
with V' plus the unique U point at y.

Write V'=s+V. Suppose the D entries of V vary. Take a character
η of D which is nonconstant on these entries. The five η values
on the phases of V have nonzero Fourier coefficients at every
nontrivial phase character, by irreducibility of the fifth
cyclotomic polynomial over Q(i). Use η on the D component and
any nontrivial phase character in the convolution equation,
with arbitrary F53 character, and cancel the V factor.
By inversion in F53, for every y the two lists obtained from
bar(U) and s+U at y, weighted by η, differ only by a constant
as functions on the phases. For y≠0 the sum of their support
sizes is at most four by the multiset symmetry, so this
constant is zero. Their phase supports therefore agree. They
agree for y=0 by taking the complementary phases. This gives
the desired projected symmetry.

Lastly suppose all of V has the same H coordinate. Translate U
so u_0=0 in H and let K be the subgroup of H generated by its
entries, k=|K|. As the F53 coordinate varies, k=53,106 or 212.
In each coset of K × C5, A has at most k members by the packing.
There is one exceptional coset with k−1 and all others have k.
Choose origins in these cosets. The hole set in the exceptional
coset is an entire vertical C5 line and there are no other holes.

For every nontrivial character η of K and nontrivial phase
character, U has nonzero Fourier coefficient since η(u_i) is
nonconstant. This uses irreducibility of the fifth cyclotomic
polynomial over the field of k-th roots of unity. All mixed
coefficients of A within each coset hence vanish by the packing
equation. Its indicator matrix has zero mixed differences and
so depends only on one of the two coordinates. Indeed if two
rows differ, they differ by a constant and are the all-zero
and all-one rows, making every row constant. In a full coset
A is one phase, and in the exceptional one it is a union of
C5 lines. Thus k−1 is divisible by five and k=106.

The full and exceptional cosets are a parity partition of the
labels, by an additive map to C2. Write j for the additive
phase of the original labels before translations. If parity
zero is full, the labels 1 and the squares of all four small
primes show that j vanishes on those primes, already excluded.
If parity one is full, the least prime q of parity one is at
most 17, since there are 112 labels smooth through 17.
All primes of parity one have the same phase t, and all primes
of parity zero through 211/q have phase zero by multiplying
by q. For q≤5 the label q³ gives 2t=0, again impossible.
For q≥7 the 5-smooth labels all have parity and phase zero.
There are more than 21 such labels, already from
1,2,4,8,16,32,64,128 and their multiples by 3,9,27 up to
211. But each phase of the exceptional coset has exactly 21.
This contradiction finishes the constant projected case.
