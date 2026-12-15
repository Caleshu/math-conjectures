# The three-phase case of a transitive action over C213

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let h:L→C213 be any additive map taking the 211 labels to distinct
phases with two holes in different classes modulo three. No proper
212-coloring of the form

    c(x)=b(x)+F(h(x)),       b:L→F53 × K additive, |K|=4,

can have the first coordinate of F depend just on the argument modulo
three. This includes every transitive action of ker h with that
restriction on the first coordinate. Indeed with a transitive action
we have a finite abelian extension as in Transitive210.md, now split
since 213 and 212 are coprime, giving the displayed form.

For a constant first coordinate of F the assertion follows from
SpectralComplete.md. Suppose it is nonconstant. The following proof
only uses that earlier test for the constant case. At the end of the
nonconstant argument it uses Period.md at order 636.

## The scalar counts

Recenter the list of phases by subtracting the midpoint of the two
holes, so they are ±d, d nonzero modulo three. All base phases still
occur, and there are 71 labels of residue zero modulo three and
70 of each other residue. Write Y_i for the label coordinates in F53.
We may translate these coordinates to have sum zero since 211≡−1
modulo 53. Translate the three values f_j of the first coordinate of
F to have sum zero as well. At phase t modulo three the list of
Y_i+f_(t+h_i) has each field element four times except one missing
occurrence. The missing entry is −f_t, by summing.

For any nontrivial 53rd root ζ the sum P=Σ_j ζ^(f_j) does not vanish.
Summing over t gives

    (Σ_i ζ^(Y_i)) P = −conjugate(P).

Consequently the Y_i counts have Fourier sums of absolute value
one at every nontrivial character. Parseval gives the minimum sum
of squares, so they equal four except one three-list, which must
be at zero by the normalization. Thus P is real. Cyclotomic
irreducibility shows the multiset of the f_j is invariant under
negation. Nonconstancy, shifting the base t and rescaling all F53
values therefore allow f_0=0, f_1=1, f_(−1)=−1.

Let n_j(k) be the number of labels with h_i≡j modulo three and
Y_i=k. Their sum over j is 4−[k=0]. Using t=0 and this total gives
n_(−1)(k+1)=n_1(k), by telescoping and their equal totals. Using
t=1 next gives

    n_1(s)−n_1(s−3) = [s=2]−[s=0].

Hence n_1 is one everywhere with an extra copy on 2,5,...,50.
The other counts follow. Group the labels at positions ℓ modulo
159 determined by

    ℓ ≡ −Y_i mod 53,       ℓ ≡ h_i mod 3.

Each position carries one label, except the double positions

    2,5,...,50,          54,57,...,105,        109,112,...,157.

Each translate and chosen first color coordinate uses a consecutive
triple of positions, with corrected phases −1,0,1 in that order.
Conversely every consecutive triple arises. The only triples of
total size three start at 51,106,158. All others have four labels.

## A recurrence on the long runs

Write z_i=h_i modulo 71 and use (j,z) for the arguments of F by
the Chinese remainder theorem. If its K component is nonconstant
in z at any j, choose a character η of K seeing that variation,
and a nontrivial character χ of C71 at which the Fourier sum is
nonzero. Put

    v_j=Σ_z η(F_K(j,z)) conjugate(χ(z)),
    B_ℓ=Σ_(i at ℓ) η(b_(K,i)) χ(z_i).

For every full triple the K values use every color once for each
base z. Taking the Fourier coefficient in z gives

    v_(−1) B_ℓ + v_0 B_(ℓ+1) + v_1 B_(ℓ+2) = 0.             (1)

At a single position |B_ℓ|=1. At a double position B_ℓ is a sum
of two 284th roots with distinct 71-components, because phases
h_i are all distinct. It is nonzero and has modulus different
from one. In fact cancellation would require equal 71-components,
and modulus one would require a primitive third root as their ratio.

At least one coefficient in (1) is nonzero. All three must be
nonzero, since a recurrence between only two positions at distance
one or two would prescribe a constant modulus ratio. In a long
full run some pair at that distance consists of singles and
another has a double and a single.

Consider the run of full starts 0 through 50. The recurrence extends
its sequence B_0,...,B_52 in both directions. The squared moduli have
a linear recurrence with nonzero constant coefficient of order at
most four, also on taking stride three. For example use the tensor
product of the invertible two-dimensional recursion with its
conjugate and take a third power for that stride. The same holds
with bound five after subtracting one. The runs of at least five
consecutive ones in each of the positions 3j and 3j+1 show, by
that recurrence, that |B_(3j)|=|B_(3j+1)|=1 for every integer j in
the extension. All values are bounded since adjacent pairs of
singles are bounded and determine the next term.

The solution cannot consist of just one geometric progression, as
the moduli are not all equal. Boundedness in both directions now
forces two distinct characteristic roots of modulus one, both used.
A repeated root would give either an unbounded linear factor or a
single geometric progression. For the ratio γ of these roots the
squared modulus has the form

    C + D γ^ℓ + conjugate(D) γ^(−ℓ),      D≠0.

If γ³ is different from ±1 this cannot be constant on all multiples
of three by independence of three different exponentials. If γ³=−1,
both D and Dγ must be purely imaginary by the two constant
subsequences. This would force γ real, so γ=−1, which would make
the middle coefficient in (1) zero. Hence γ is a primitive third
root. The recurrence must be

    q² B_ℓ + q B_(ℓ+1) + B_(ℓ+2) = 0,

where q=v_0/v_1 and the two roots are q times the primitive third
roots. Thus B_(ℓ+3)=q³ B_ℓ within the runs. The ratio of two
single-position terms at this stride shows q³ is a 284th root.
In fact q itself is a 284th root, since q lies in the field of
284th roots which has no primitive third root by cyclotomic
coprimality.

## Incompatible intervals

Write q=εχ(r) for a fourth root ε and r modulo 71. On normalizing
B_ℓ by q^(−ℓ), the three consecutive sums add to zero on each full
window and repeat with period three on each run. A nonzero sum
of two unit complex numbers determines the unordered pair uniquely.
Thus within any run, the normalized 71-components repeat at distance
three. At a double they are exactly those of the two neighboring
types of singles, because the term at the double is the negative
sum of the two single terms. In particular they are distinct.
Here runs of labels, including their endpoints, are

    0 through 52,     52 through 107,     107 through 159,

using position 159 as a second name for 0. The element r is nonzero,
since otherwise distinct single labels at distance three would have
equal phase modulo both three and 71.

Measure the offsets of labels at position ℓ in the form
(z_i−rℓ)/(3r) modulo 71. The names X,Y,Z below denote these normalized
offsets. Their values are constant for each single type on each run.
Because consecutive runs share a single endpoint, and replacing 0
by 159 subtracts 53 from the offset, the full table follows.

| Run | ℓ=0 mod 3 | ℓ=1 mod 3 | ℓ=2 mod 3 |
|---|---|---|---|
| 0 to 52 | X | Y | X,Y |
| 52 to 107 | Y,Z | Y | Z |
| 107 to 159 | X−53 | X−53,Z | Z |

Look at z_i/(3r) in phase class zero modulo three. These 71 residues
must be distinct. They consist of the intervals modulo 71

    X+[−17,17],        Y+[18,35],        Z+[18,35].

The first interval merges the first and last runs with one shared
point. The other two must tile its complementary 36 consecutive
positions by intervals of length 18. Thus {Y,Z}={X,X+18}. Since
the first doubles require X≠Y we have Y=X+18, Z=X.
But in phase class one modulo three, subtract 1/3 from every
z_i/(3r). Among the results are Y+[0,35] from the singles and
Z+[36,52] from the last run's doubles. These intersect, contradicting
the distinctness of the original phases.

Thus the entire correction F depends only on the residue modulo
three. The resulting coloring has a period quotient of order at most
3·212=636. This is impossible by Period.md.
