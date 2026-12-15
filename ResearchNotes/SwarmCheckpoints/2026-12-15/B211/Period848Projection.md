# Four points at period 848, symmetry of the projection

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let G=D × F53 with D any abelian group of order 16. Suppose the
injective image A of the 211 arithmetic labels admits unique sums
with a set U of four points. These hypotheses are necessary for any
proper 212-coloring through a quotient of order 848, since each color
class would have to have size four. Then the multiset of projections
of U to F53 is centrally symmetric and is not constant.

Two preliminary exclusions will be used.

* U has no difference of order two. Otherwise quotient by it. The
  projected A remains injective since the corresponding two translates
  were disjoint. These translates already occupy both points above
  each projected sum. A third translate therefore gives a two-point
  packing at order 424, excluded by Period.md.
* Write V,V' for the four holes of A+U,A−U respectively. Neither V
  a translate of U nor V' a translate of −U is possible, since adding
  the translating element to A gives a unique tiling, excluded by Matrix.md.

Use convolution notation for multisets and bar for negation. As in
Period846.md we have

    V*bar(V)=V'*bar(V'),           V*bar(U)=V'*U.

## Four-point moments modulo 53

Here all projections retain multiplicities. Center any four-entry list
in F53 by subtracting its mean, and use m_j for its j-th power sum.
For a centered list put P(X)=Σ exp(xX)/4 over its entries, using the
formal series through degree seven. Write κ_j for j! times the
coefficient in log P. These cumulants add on sums of independent
uniform lists with multiplicities and pick up (−1)^j under negation.

Four entries are determined up to sign by κ_2,κ_4,κ_6. Indeed these
give m_2,m_4 and then m_3² by Newton's identities. To make the last
claim explicit, write μ_j=m_j/4. The list polynomial is

    X⁴−2μ₂X²−(4/3)μ₃X+2μ₂²−μ₄.

Hence μ₆=3μ₂μ₄−2μ₂³+(4/3)μ₃² and
κ₆=μ₆−15μ₂μ₄−10μ₃²+30μ₂³ has nonzero μ₃² coefficient.
For a nonsymmetric list κ₃=μ₃≠0 by the same polynomial.
Then κ₃,κ₅,κ₇ determine the whole centered list. Indeed

    μ₅=(10/3)μ₂μ₃,
    μ₇=2μ₂μ₅+(4/3)μ₃μ₄−(2μ₂²−μ₄)μ₃,
    κ₅=μ₅−10μ₂μ₃,
    κ₇=μ₇−21μ₂μ₅−35μ₃μ₄+210μ₂²μ₃.

The coefficients of μ₂μ₃ in κ₅ and of μ₃μ₄ in κ₇ are nonzero
modulo 53. These formulas follow by expansion or the given polynomial.

Assume the projection of U nonsymmetric. The first convolution
identity says that V' projects to a translate of the projection
of V or of its negative, by the even cumulants. The former option
would give κ₃(U)=0 by the second identity. In the latter option the
odd cumulants through seven of V and U coincide. Hence V projects
to a translate of U and V' to the corresponding translate of −U.
The translating constants agree by taking means. We may translate A
and both hole sets to remove that common constant. Translating U
independently translates V and V' oppositely.

## Four distinct projected points

Index the points U_i by their projected positions i. Write
V_i=U_i+x_i at i, V'_j=−U_j+y_j at −j, with x_i,y_j in D.
For each fixed difference t the two multisets over i−j=t agree,

    {U_i−U_j+x_i} = {U_i−U_j+y_j}.                          (1)

For a uniquely represented difference this gives x_i=y_j. For
a repeated nonzero difference the index set must contain a three-term
progression, since two disjoint representations would give central
symmetry. If there is none, the unique differences give all the
shifts equal. With just one progression, the unique undirected
differences include the triangle on its endpoints and the fourth
point, plus the edge from the fourth point to the middle point.
The equalities in both directions again give all shifts equal.

With two or more progressions normalize one to 0,1,2. The fourth
point must be one of −2,−1,1/2,3/2,3,4 by completing pairs in
this triple. The values −1 and 3 give symmetry. The others all
normalize the set to 0,1,2,4 by translation and scaling. Then
differences ±3,±4 give

    x_4=y_0=y_1=r,     y_4=x_0=x_1=s.

Summing the shifts in (1) at 1 and −1 gives
x_2=2r−s, y_2=2s−r. At 2 the same procedure gives x_2=y_2.
Thus 3(r−s)=0 in D, giving r=s. Again V is a translate of U,
contrary to the preliminary exclusion.

## A triple and a singleton

Take a triple B in the zero fiber and a point t in a nonzero fiber.
Write the singletons of V,V' as t+r,−t+s. Comparing the nonzero
differences in the second convolution identity gives the other
fibers as B+s and −B+r. At difference zero the multiset
B*bar(B)−δ_0 is invariant by r−s. Its coefficient at zero is two.
The number of places with coefficient two is odd by reflection,
since no nonzero involution occurs. No odd-sized nonempty set in
D can have a nonzero period. Thus r=s, impossible again.

## A double and two singletons

Let B={0,l} be the double at zero and t,u the two singletons with
respective nonzero projections a,b, where b≠−a. If b≠2a and
a≠2b the differences ±a,±b show that the shifts of both singleton
points in V coincide and likewise for V'. Indeed the two-element
fiber on the other side is obtained as a translate of B or −B,
and has no nonzero period since l is not an involution. Comparing
at b−a equates the shifts, as required for the contradiction.

Otherwise take b=2a. Write V,V' at the outer two singletons as

    t+x, u+r       and       −t+y, −u+s.

Comparison at ±2a gives their zero fibers B+s and −B+r. Summing
the shifts at a and −a gives

    2x−y=r,    2y−x=s.

Let δ=x−y, so r−s=3δ. If δ=0 we are done. Otherwise the two-element
submultisets from the differences between a and zero must overlap,
as each is part of a common three-element multiset. Hence
x−r=−δ belongs to {l,−l}. Exchange the points in B and translate
if necessary so l=δ. Subtract the common shift s, leaving

    s=0,    r=3δ,    x=2δ,    y=δ.

At difference zero canceling one 0 and one 3δ gives

    {0,δ,−δ,2δ} = {3δ,4δ,2δ,δ}.

Since δ is neither zero nor an involution this forces order four.
At difference a the multiset equation is

    {t+2δ,t+δ,u−t+3δ} = {t+3δ,t+2δ,u−t+δ},

so u=2t. Quotient by ⟨δ⟩. Here V projects exactly to the multiset
of U, namely {0,0,t,2t}. This last mask has no Fourier zero since
2+z+z² cannot vanish on the unit circle. If J is the constant one
on the quotient, projection of A*U+V=1 gives

    (A_projected+δ_0)*U_projected=4J=J*U_projected.

Cancellation gives an injection of the 211 labels into an abelian
group of order 212, already excluded in SixAxes.md.

## A constant projection

Finally suppose U projects to one position and translate it into D.
Every F53 column of A has size at most four and all but one size
four. At a full column its D entries tile D with U. Their four
translates of U partition D and separate the four or three entries
in every translated column by the given packing. This would give
a coloring with additive index 53, impossible by SpectralComplete.md.

The remaining projected shapes of U are two doubles, a central double
with two opposite singletons, and four distinct points in opposite
pairs after centering. The result concerns period 848 only.
