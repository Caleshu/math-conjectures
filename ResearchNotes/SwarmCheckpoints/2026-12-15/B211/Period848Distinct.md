# Four distinct projections at order 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue Period848Projection.md. Suppose the four projections of U to
P=F53 are distinct. Then U itself is a parallelogram in G, namely
a translate of {0,a,b,a+b}. We prove this for a packing A+U, with no
assumption about the other colors. We use the two holes identities
of that note, with four holes V and four reflected holes V'.

## No nonzero D period of V

Write G=D × P as before. At any character η of D, the pure η sum
of A is nonzero. The number 211 is odd and a vanishing sum of dyadic
roots has even length, by pairing antipodes using the cyclotomic
polynomial. For any nontrivial character χ of P the (η,χ) sum of U
is nonzero. Its four nonzero coefficients are at different positions
and Φ_53 is irreducible over the dyadic cyclotomic field, by the
degree formula for roots of coprime orders.

Suppose V has a nonzero period in D. Take a period τ of order two.
For each η with η(τ)≠1, the pure η sum of U is zero by A*U=J−V,
with J constant one. Hence the D projection of U is invariant by τ.
At those same η and all nontrivial χ the coefficient of A vanishes.
Thus 1_A(x,y)−1_A(x+τ,y) is independent of y∈P for each x∈D.

Consequently in each pair of D rows x,x+τ of A, the occupied
P-sets coincide or one is full and the other empty. Two full rows
together are impossible because U has a pair of D coordinates
differing by τ. At least one full row occurs since |A| is odd.
It implies that the D coordinates of U are all distinct, as a full
P row cannot pack against a repeated D coordinate. They make two
τ-pairs. Translate U so their images in D'=D/⟨τ⟩ are 0,w.

Write m_x for the total A count in a pair of rows at x∈D'. On each
of the two output rows at x the sum count is m_x+m_(x−w)≤53.
The total deficit over the eight x is two. At least six outputs
therefore have odd count. Every odd m_x is 53 and contributes to
two outputs. Thus there are exactly three full rows and six
outputs already exhausted. Any other occupied τ-pair must feed
both remaining outputs.

If w has order two, the D coordinates of U lie in a subgroup H of
order four, the inverse image of ⟨w⟩. The three full rows are in
distinct cosets of H and each occupies its A-class completely.
The other class has 52 labels. After translating each class into
H × P, U packs with every class and tiles with every full one.
Translate U by the 53 elements of one full class to partition
H × P into 53 colors. On each coset with fixed D coordinate this
partition is a translate of the P-coordinate, since that full
class is a whole P row and the four D coordinates of U are distinct.
Using different palettes in the four H-cosets gives an additive
index-four coloring. Every internal difference of a full class
is trivial on D, so on each R-coset of Cylinders.md each residual
symbol is a hyperplane given by the P-coordinate. This contradicts
that result.

Otherwise the two remaining outputs can be fed by just one other
occupied τ-pair. Thus the support B of m has size four with B and
B+w partitioning D'. In particular B+2w=B. Since 0∈B, if B lies
in any subgroup of order four of D', A lies over its inverse image
in a subgroup of order 424. Two points of U differing by τ in D
give a forbidden two-point packing there by Period.md. We may
therefore suppose B spans D'. This excludes order eight of w.
For order four put K=⟨2w⟩. Then B consists of K and one more
coset t+K. In D'/K the image of t generates the order-four group.
All labels thus project to 0,1 in this cyclic group. Each prime
through 13 must project to zero by its square. Hence the labels
smooth through 7 lie in the subgroup of size 212 over K. Their
differences cover this subgroup by the finite check of FourAxes.md.
This cannot pack with two U points differing by τ in D.
This completes the exclusion of a D period of V.

## The defect in lifting a symmetry

Center the projection of U. Its four positions ±a,±b form a
symmetric multiset by Period848Projection.md. Use F_c for the mask
of ±c on P and write u_j for the D coordinate at a position j.
Let c_a=u_a+u_(−a), c_b=u_b+u_(−b) and v=c_a−c_b in D. If v=0
then the opposite pairs have equal sums in G, as desired. Assume
v≠0 throughout the rest of the proof.

By projecting V*bar(U)=V'*U onto P, the projections of V and V'
agree, say with multiset W. Indeed F_a+F_b is invertible under
convolution over the rationals, by the prime-order cyclotomic
polynomial. Let σ_V(j) be the sum in D of the elements in the
j fiber of V and similarly for V'. Taking the sum of D entries
in each projected coefficient gives

    (F_a+F_b)*X = v F_a*W,    X=σ_V−σ_(V')−c_b W.

Here X is a D-valued function supported on W. All its values are
multiples of v. To see this, reduce modulo ⟨v⟩. Convolution by
F_a+F_b on functions of zero total with values in any finite
abelian 2-group is invertible. Over F2 the mask is a monomial
times (1+Z^(a+b))(1+Z^(a−b)), and each factor has only constants
in its kernel since the exponents generate P. Constants of zero
total vanish since 53 is odd. The result lifts by successive
reduction on 2-groups, or by an odd determinant on the augmentation
lattice. Subtracting a constant to obtain zero total is legitimate
since multiplication by 53 is an automorphism. Therefore the
reduced X must be constant and hence zero off W and everywhere.

Reduce X in ⟨v⟩ to a bit, sending v to 1. Partition the four
occurrences in W into two lists W_1,W_2 with W_2 giving those
multiplicities modulo two. This is possible independently at each
occupied position, including repeated positions. The equation says

    F_a*W_1 + F_b*W_2 = 0  modulo two.

Draw four edges with the W entries as midpoints and the respective
endpoints obtained by adding and subtracting a or b. Every degree
is even. Two doubled edges give W with all counts even. Otherwise
there is a four-cycle with steps ±2a,±2b. Using just one length
gives repeated edges. With two of each, each length occurs once
in each orientation since a≠±b. Alternating the lengths gives
a rectangle whose midpoints are a translate of ±a,±b. With three
of one length and one of the other, the repeated length has
one orientation throughout, so up to scaling the U positions
are 0,1,2,3 and W is a translate of the multiset 0,1,1,2 in the
same coordinates.

## When W is a translate of the projected U

Translate both hole sets to project to U and −U respectively. Use
V_i=U_i+x_i and V'_j=−U_j+y_j, with x_i,y_j in D. As in (1) of
Period848Projection.md, compare the shifts on each ordered difference.
Write i* for the projected position opposite i. Except when U projects
to a progression of length four, the differences between opposite
points are unique and give x_i=y_(i*). Indeed another representation
would give a three-term progression, requiring a=±3b or b=±3a.
In the progression case use indices 0,1,2,3, where i*=3−i.
The differences ±3 give x_3=y_0, x_0=y_3. Sums at ±2 then give
x_2=y_1 and x_1=y_2 as well.

Now take a difference between points from different opposite pairs.
Its two opposite representations i−j and j*−i* have distinct
D differences u,u' since v≠0. In the progression case a central
opposite-pair contribution to this same projected difference
cancels by x_i=y_(i*). Thus the multiset identity reduces to

    {u+x_i, u'+x_(j*)} = {u+x_(j*),u'+x_i}.

Consequently x_i=x_(j*). These edges across the two pairs give
all x equal. Then V is a translate of U, excluded by Matrix.md.

## Even W and the exceptional progression

If W is concentrated at one position, comparing each projected
coefficient of V*bar(U)=V'*U makes V a translate of V' by both
c_a and c_b. This gives the forbidden D period v. If W consists
of two doubles at separation t, consider either of those fibers.
At each projected sum supplied only by this fiber its two-element
D set is a translate of the corresponding V' fiber by c_a or c_b.
Unless both members of one opposite pair have their sums repeated,
both relations apply. The same is true on the other double by
reflection of ±a,±b. This again gives period v of V. The exception
requires e.g. both a−t,a+t in {±a,±b}, so we have a three-term
progression there. This gives the four-term progression as above
and separation t equal up to sign to its step.

The cases now left have projected U at 0,1,2,3, and W supported in
0,1,2 after translation (two doubles at distance one, or 0,1,1,2).
In this normalization represent V' at its reflected-comparison
positions by translating it so that the projected mask of bar(U)
is also at 0,1,2,3. This means adding 3 to V' in P when adding 3
to bar(U). In the identity V*bar(U)=V'*U no polynomial degrees
wrap modulo 53.

Translate U to start at the origin. For any character η of D with
η(v)≠1 write x=η(u_1), y=η(u_2), z=η(u_3). Thus z≠xy. Evaluate
the D coordinates using η and let Z record the P coordinate. With
Q=1+xZ+yZ²+zZ³ and Q* its reversed conjugate we have

    V_η Q* = V'_η Q,
    Q−zQ* = (1−z/(xy)) Z (x+yZ).

Their greatest common divisor has degree at most one. Thus with
two doubles V_η vanishes identically by degree, for every such η.
This gives the excluded period v. In the 0,1,1,2 case V_η has
nonzero endpoints, hence the common linear factor is required.
Substitution of −x/y gives z=(y/x)³. This identity holds for all
characters with η(v)≠1. They generate the whole dual group, since
a character trivial at v is a quotient of two nontrivial there.
Consequently in G one has

    U={0,t+w,2t+w,3t},     t=U_2−U_1,    w∈D,    v=−2w

up to the sign of v. Normalize the D coordinate of V at position
zero to be zero as well by translating A. Dividing Q by its linear
factor yields

    V_η = 1 + (η(w)−1) η(t_D) Z + η(t_D)² Z²,

where t_D is the D coordinate of t. Indeed Q factors as
(1+η(t_D)Z) times this quadratic. Hence at the middle position
the two phases relative to t_D are η(w) and −1. Their sum is
nonzero and determines the unordered pair. If η(w) had order at
least eight then η² would still detect v, but the squared pair
would include 1 in place of −1. It follows that w has order four.

In fact V={0,t+w,t+2w,2t}. The final singleton follows by separation
of characters. For the middle pair the difference of its indicator
from the asserted one has Fourier coefficients zero at all η
detecting v, hence is invariant under v=±2w. Any negative term
would require a negative term at the other end of its v-pair,
although the two proposed points do not differ by v. There is
therefore no negative term, giving equality.

At a pure D character with η(w)=1 and η(t_D) of order four, the
sum on U is zero whereas that on V is (1+η(t_D))²≠0. Hence t_D
has order at most two modulo ⟨w⟩ by extending characters from the
cyclic subgroup of that quotient. Put H=⟨w,t_D⟩. Its size is
four or eight, so some H × P coset has no holes. On that coset
A tiles with U. At every nontrivial P frequency the sum of U
with any H character is nonzero by its four different positions,
so the part of A in this coset is a union of whole P rows.
In particular the four D coordinates of U must be distinct.

If t_D is outside ⟨w⟩ and 2t_D is an odd multiple of w, then
either 2t_D+w=0 or t_D+w=3t_D, violating this distinctness.
Otherwise there exists a character with η(w)=−1 and η(t_D)=±1.
Indeed for t_D outside ⟨w⟩ the relation on doubling now allows
either sign, and inside it the sign is prescribed. Extend from H
to D. At this character the U sum vanishes and the V sum is two,
again impossible.

This finishes the proof. Central symmetry with four distinct
projected positions has no fixed point, giving the asserted
parallelogram. This step alone does not exclude its packing.
