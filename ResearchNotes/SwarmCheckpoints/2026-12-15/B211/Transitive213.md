# A transitive action over a 213-residue phase

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let h:L→H=C213 map T to all 213 positions except two in different
classes modulo three. Suppose a proper 212-coloring has the form

    c(x)=b(x)+F(h(x)) in G=F53 × K,   K abelian of order four,

with b additive, F arbitrary. This is the general transitive action
of ker h since gcd(213,212)=1, as in PhaseThree.md. Write Y for the
F53 coordinate of b. We will prove the following alternative.

* The Y coordinates of labels reflected about the midpoint of the
  holes have constant pair sum in F53.
* The whole correction F depends only on the phase modulo 71.

The first alternative is impossible for the published weights of
Wang–Wang, as shown in Reflection213.md. The second alternative
is not excluded here. The argument requires no condition on either
the difference of the two holes modulo 71 or the coordinate Y(2).

## Fourier equations

Translate the label phases so the holes are at ±d. Thus d≠0 modulo
three. Write A_i=b(t_i)+s where s=Σ_i b(t_i) in G. This normalization
makes Σ_i A_i=0 since 212 annihilates G. We use i both for the label
index and, when convenient, its phase in H. For every base phase t
the two lists

    A_i+F(t+i),             −A_i+F(t−i)

are injective. The second follows from the first by shifting the base
for a hypothetical collision. They have the same single missing color

    V(t)=c0+F(t−d)+F(t+d),    c0=Σ_(g∈G)g−Σ_(t∈H)F(t).

For any nontrivial character ρ of G, put v(t)=ρ(F(t)), w(t)=ρ(V(t)).
At any character χ of H with v̂(χ) nonzero, the sums on the two lists
show that the Fourier coefficient of the following array vanishes:

    D_ρ(i)=ρ(A_i)−conjugate(ρ(A_(−i))),

with the two holes set to zero. Also ŵ vanishes wherever v̂ vanishes.
Here and below conjugate choices in the Fourier transform make no
difference to the arguments concerning a whole order of frequencies.
Nonvanishing at a single primitive character of a given order extends
to all characters of that order by cyclotomic coprimality.

View arrays on H as three rows by 71 columns. The characters of order
213 are the mixed frequencies. Their absence is equivalent to the
array being a sum of a row function and a column function. The absence
of order 71 means all column sums are identical, and the absence of
order three means all row sums are identical.

Write f for the F53 coordinate of F and use ρ=ψ a pure nontrivial
character of F53. The coefficient v̂(1) is nonzero since 53 does not
divide 213. Consequently Σ_i D_ψ(i)=0. If the mixed frequencies of v
are absent, either f is a row function or it is a column function.
Indeed for fixed two rows their v-difference would be constant across
all columns. An ordered difference of two distinct 53rd roots
determines both, since there are no antipodes. The presence of a
nonzero difference thus forces those two rows and hence all rows to
be constant across columns. With no differences the function depends
only on the column. The row case is excluded by PhaseThree.md.

## Reflection whenever the relevant two orders occur

If v has order 71 and order 213 frequencies, D_ψ depends only on the
row. The holes are in different rows, so two rows vanish and the total
sum kills the last. This is the first alternative in the statement
since ρ is faithful on F53.

The same conclusion follows if there is a twist ρ=ψη, η a character
of K, whose v has both orders, provided that either

1. f depends only on the column and is nonconstant, or
2. the pure ψ has mixed frequencies but no frequencies of order 71.

Indeed D_ρ is zero on the two rows containing holes. Equality of
the mixed phases forces equality of their 53rd-root components by
coprimality, hence D_ψ is zero in both rows. In case 1 the pure v has
all order 71 frequencies, so the column sums of D_ψ vanish. In case 2
the pure v must have all order three frequencies. Otherwise the
multiset of f values would be identical on every row and also on
every column, since sums of the same number of 53rd roots determine
the multiset. Each total multiplicity would then be divisible by
both 3 and 71, forcing constancy. Thus D_ψ depends only on the column.
Both cases imply full vanishing.

In case 1, suppose some η sees variation of the K component within a
column. For the twist ψη the column sums of v are 53rd roots times
nonzero Gaussian integers, each integer being a sum of three fourth
roots. These cannot be constant as f varies across columns.
A row difference nonzero in one column cannot be constant across
all columns either, again by coprimality of 4 and 53 and the
nonconstancy of f. Thus there are both required orders. If no η
sees such variation then F is a column function, the second alternative.

## When the scalar correction has equal column multisets

Only case 2 remains. The multiset of the three f values in each
column is a common P since the pure v has no frequencies of order
71. The same applies to the F53 coordinate of V by the equation
for ŵ. P is not constant since f has mixed frequencies.

First suppose P has two distinct values. Mark the unique value of
multiplicity one in each column. In the three pairs formed by
t−d,t+d while t runs over one column, either the two marks pair
together, or they do not. The two possibilities give different
multisets of sums over F53, so one alternative holds everywhere.
Pairing the marks together would give f(t−d)=f(t+d) identically.
If d is nonzero modulo 71 this forces constancy. Otherwise it makes
f depend only on the column. Both are excluded. In the remaining
case the multiset of sums is ΣP−P, counting multiplicities.

Now suppose P has three distinct values. The pairings between the
two three-element columns give permutations of the three values.
For the identity the multiset of sums is 2P, meaning the individual
entries doubled. For either three-cycle it is ΣP−P. These are
different. If they were equal, subtract the mean from the triple.
Multiplication by −2 would permute the centered triple, impossible
since −2 has order greater than three. Each transposition has a
repeated sum, and the three choices have different multisets since
the repeated sum is the sum of the two exchanged entries. Therefore
all permutations are the identity, all are the same transposition,
or all are three-cycles. The identity has already been excluded.
The same transposition cannot persist under a shift of odd order
because the three distinct values all occur. Thus again the multiset
of sums is ΣP−P.

Summing the completed lists at the pure character over all phases
shows |Σ_i ψ(A_i)|=1, since the two correction multisets have the
same absolute character sum and the three-entry sum is nonzero.
By Parseval and Σ A_i=0 the scalar counts are each four except
three copies at zero. The character equation now gives that P is
centrally symmetric, since its character sum equals that of a
translate of −P. This rules out the two-value possibility.

In the remaining three-distinct case, every twist ψη still has
mixed frequencies. Otherwise for each two rows the difference of
the mixed v values is constant across columns. The unordered pair
of underlying f values is forced by this difference, since a linear
relation over the Gaussian field involving at most four 53rd roots
has its coefficients identically zero after collecting like terms.
Intersecting the pairs for a fixed row gives its f value independent
of column, contrary to the mixed frequencies of the pure v.

If any such twist has order 71 frequencies too, the first alternative
has already been proved. Otherwise the column sums agree for every
twist. Comparing coefficients of the three 53rd roots in P shows
that for each fixed f value the K component of F is independent of
the column. Here all η may be used, and they separate points of K.
Hence the entire F has a fixed three-element column multiset P0
in G, with the three distinct first coordinates in P. The three-cycle
description now shows V has column multiset c0+ΣP0−P0 in G.
Every nontrivial character of G has a nonzero sum over P0, since
three unit complex numbers summing to zero would have a primitive
third-root ratio and 3 does not divide 212. Thus summing the lists
at each character gives |Σ_i ρ(A_i)|=1 for all nontrivial ρ.
Parseval then means the 211 elements A_i are distinct, an additive
injection into order 212 excluded in SixAxes.md. This ends the proof.
