# Separable projections of the palette to 53 groups

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Assume that the colors of a proper 212-coloring are
partitioned into 53 groups of four, and that the group index has the
form
    Y(x)=Σ_p Y_p(x_p) in F53
for arbitrary univariate functions of each prime exponent. Then
exactly one of those functions must be nonaffine. The residual choice
of four colors inside each group may be completely arbitrary.

Here and below x ranges over the integer exponent lattice. A putative
coloring on the nonnegative lattice of this form has a limit on the
integer lattice by simultaneous translation and compactness, also of
this form. The result concerns the limit in that case. The all-affine
case is excluded by SpectralComplete.md.

## Two moments and a short recurrence

Put K_p=floor(log_p 211), a_p(i)=Y_p(i+1)−Y_p(i),
and b_p(i)=a_p(i+1)−a_p(i). Use T for forward shift on a sequence.
Define
    H_p(X)=Σ_(i=1..K_p) floor(211/p^i) X^(i−1).
For a fixed x subtract Y(x) from all the group indices on x+T211,
where T211 is the arithmetic label set. Adjoin their single missing
index h(x), so each group occurs exactly four times. The first
moment over F53 gives
    h(x)=−Σ_p H_p(T) a_p(x_p).
The second moment is zero as well. Take a forward difference in each
of two distinct coordinates p,q and divide by two. Only cross terms
survive, giving
    Σ_(i,j) B_ij b_p(x_p+i−1)b_q(x_q+j−1)=0,
    B_ij=floor(211/(p^i q^j))+floor(211/p^i) floor(211/q^j).
The indices i,j range from 1 to K_p,K_q. Write B(X,Y) for the
bivariate polynomial with these coefficients in powers i−1,j−1.

Call a prime sparse if u(i)=ζ^(Y_p(i)), ζ a primitive 53rd root,
has a nonzero homogeneous linear recurrence of order at most K_p
over Q(ζ). The following facts apply to such primes.

* A bi-infinite sequence of a finite alphabet with such a recurrence
  is periodic. Trim zero end coefficients so the finite states have
  unique predecessors and successors. At most K_p Fourier frequencies
  occur, by applying the recurrence to its finite Fourier expansion.
* For a frequency of order 53^a m with 53 not dividing m, the orbit
  under automorphisms fixing ζ has size φ(m) times
  53^max(0,a−1). Hence a≤1. Some frequency has m=1. Otherwise
  a product of the polynomials Φ_m(X^53) for all occurring m would
  annihilate u, yet reduction modulo 1−ζ sends u to the constant one
  and every Φ_m(1) is prime to 53. Thus for m>1 we have φ(m)≤K_p−1.
* The product over these m, now including m=1, also annihilates
  u−1. Divide by ζ−1 and reduce modulo ζ−1 to see that it annihilates
  Y_p over F53. Thus the shift eigenvalues on the span of all shifts
  of b_p have orders 1 or m>1 with φ(m)≤K_p−1.
* If Y_p is nonaffine there is some eigenvalue of order >1.
  Otherwise the same is true of the spectrum of Y_p as regards orders
  (taking two differences preserves all other eigenvalues).
  The above annihilator has root 1 with multiplicity 53 modulo 53,
  so Y_p would have period 53. On F53 a nonaffine graph determines
  at least 28 directions by the plane direction theorem used in
  Cylinders.md. For every slope determined the Fourier coefficient
  of ζ^Y_p at that slope is nonzero, since a zero sum would require
  all 53 residues to occur once. This contradicts K_p≤7.

For fixed values of all exponent coordinates other than p, collect
the Fourier equation of the 212 indices at ζ according to the exact
p-exponent k of a label. Write W_k for the sum of ζ to the relative
index contributed by the other primes on this block. Then
    Σ_(k=0..K_p) W_k u(i+k) = −ζ^(h(x)) u(i).
The top W_k is nonzero. Its number of terms is between 1 and 12.

If H_p(T)a_p is constant then p is sparse by this equation. It follows
that Y_p is affine, since H_p(T)b_p=0 and H_p has no zero of any
allowed order by nonlinear.py (for primes above 13 it is a nonzero
constant). In particular every nonaffine prime has a varying contribution
to the missing index.

## Two nonaffine primes

Take two such primes p<q. If pq>211 the mixed equation is just the
product of the two differences of the missing-index contributions,
impossible. Hence p≤13. The top block in the p equation contains no
factor q, since q p^(K_p)>211 for every such pair. Vary the q coordinate
between two choices giving different contributions to h, dividing the
equation each time by ζ to that contribution. Subtraction eliminates
the right side and leaves the top coefficient nonzero. Thus p is sparse.

The same works for q if p q^(K_q)>211. Otherwise, either a subtraction
somewhere still gives a nonzero recurrence, making q sparse, or all
coefficients W_k in the q equation are proportional as the p coordinate
varies, with the same proportionality as the missing contribution.
In the latter case, at each exact q-exponent k, the multiset of relative
indices from the other primes translates by the change in that missing
contribution. Indeed equality at ζ of sums of equal length forces equality
of the multiplicities, as their differences are constant by Φ_53.
Take first moments and sum the equations over k≥j. This gives
    Σ_i B_ij b_p(x_p+i−1)=0 for every j.
Every shift eigenvalue for b_p must therefore be a common root of
all the column polynomials. The DEFECT and BIG checks of nonlinear.py
exclude any nontrivial allowed order (for K_q=1 use the single column).
The cases q≤13 with p q^(K_q)≤211 are (2,3),(2,7),(3,7). A sparse
q>13 would already have K_q=1 and hence be affine.

Thus both primes must be sparse and at most 13. Take a nontrivial
eigenvalue α on the shifted span of b_p and β on that of b_q, over an
algebraic closure of F53. Independent translations and linearity
allow replacing the two sequences by corresponding eigenvectors
in the mixed equation, giving B(α,β)=0. The PAIR check in nonlinear.py
leaves just p=2,q=3 and α=β=−1. It enumerates the possible orders d,e
and takes n=lcm(d,e). Any simultaneous pair of primitive elements of
orders d,e can be written as X^(n/d), X^(j n/e) for some primitive
n-th root X and j coprime to e. The polynomial gcd with Φ_n detects
any such X. The bound used for orders follows from φ(m)²≥m/2,
immediate by multiplying the prime-power factors.

For (2,3) the polynomials B(X,−1) and B(−1,X), respectively, have
coefficient lists beginning at degree zero
    27,14,33,43,49,51,52   and   47,27,15,35.
They take values 4 and 18 at 1, and have nonzero derivatives
36 and 49 at −1. Evaluating one sequence at an eigenvector as above
shows that these polynomials annihilate b_2 and b_3 respectively.
All eigenvalues left are therefore −1 with simple minimal factors.
The two step sequences have the form
    a_2(i)=A+u(−1)^i,        a_3(i)=B+v(−1)^i,       u,v≠0.
No third prime can be nonaffine by the pair check.

## Excluding those two alternating steps

Let W be the additive weight with W(2)=A,W(3)=B and the fixed steps
elsewhere. Write P_ij for the sum of ζ^W(n) over labels whose
2-exponent and 3-exponent have parities i,j. The four block sizes
P_00,P_10,P_01,P_11 are 106,53,35,17. In the four choices of signs
the missing index is h₀−17(±u)+(±v), since 70 labels have odd
2-exponent and 52 have odd 3-exponent. Subtract the two equations
of the 212 terms for opposite v signs. This gives for z=u,−u
    P_01 + ζ^z P_11 + ζ^(h₀−17z)=0.
Subtract these two equations. Thus
    P_11 = ζ^h₀ Σ_(j=−8..8) ζ^(2ju).
The 17-term lists agree exactly. Rescale all F53 weights so 2u=1.

Let D_m denote the even-even labels through m. The weights on D_35
form a cyclic interval I of length 17, by division of the P_11
labels by 6. Those on D_70 form its corresponding interval of length
35 as follows. The P_01 labels are 3 times D_70, and the displayed
equation for z=u is a sum of 53 terms equaling zero. The complement
of W(D_70) is therefore a length-18 interval consisting of
W(D_35)+A+u and the one preceding residue (subtract B throughout).
Also P_10=0 by the full Fourier equation at the two signs of u,
since the P_01,P_11 and hole terms have already cancelled. The
P_10 labels are twice D_105, so W is bijective from D_105 to F53.

Write I=[−s,16−s] with 0≤s≤16 since W(1)=0. Put x=A+u in ordinary
residues. The complementary interval L=[x−1−s,x+16−s] is disjoint
from I since D_35⊂D_70, so 18≤x≤36. Set a=W(4), b=W(5) with their
representatives in I. Then a=2x−1−53, since 2x−1 lies in [35,71].
Both 2a and 2b belong to I as ordinary integers, since 16 and 25
are in D_35 and the double of I cannot meet I±53. Consequently
    −3s/2 ≤ 2a+b ≤ 24−3s/2.
But 2a+b=W(80) modulo 53 must be in L. The lower end of L is
26+a/2−s, above the displayed interval by at least two, and its
upper end minus 53 is −10+a/2−s, below the interval by at least
two. This is impossible. A direct finite check is also available
in parityY.cpp, which never gets past the labels generated by 4 and 5.

## Reproduction and scope

Run python3 nonlinear.py. There should be no BIG or DEFECT line, exactly
one PAIR line as above, and a nonzero constant gcd for each H_p.
The argument is a necessary condition on a separable 53-group index.
It has not established that an arbitrary coloring admits such an index,
nor has it excluded a single nonaffine prime by itself.
