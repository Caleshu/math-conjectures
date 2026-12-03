# The number of bottom-row runs in Hardin’s arrays

Take a binary triangle of side m in which each bit above the bottom agrees with at least one of its two children. This is the binary column of Hardin’s A214352. Let w be its bottom word, let A_m(w) count triangles with that word, and write D(w) for the positions of bit changes after bracketing w with zeros. Thus k(w)=|D(w)|/2 is the number of runs of ones in w. This statistic is on the A214352 representation. In the representation of A183278 that forbids monochromatic up-triangles, undo the alternating row flips before taking the statistic.

For nonnegative real weights y_0,…,y_m at the change positions, define

    G_m(x;y) = Σ_w A_m(w) x^k(w) ∏_(i∈D(w)) y_i.

Every zero of every nonconstant G_m(x;y) is real and strictly negative. This holds at every side and with any of the position weights set to zero. In particular, for a uniformly sampled A214352 binary triangle, the number of bottom-row runs of ones has exactly the distribution of a sum of independent Bernoulli variables. The run counts are ultra log-concave. There is also a single Pfaffian of order at most m+2 for the full weighted polynomial.

[Hardin’s A214352](https://oeis.org/A214352) · [Hardin’s A183278](https://oeis.org/A183278) · [Matching bijection and integral boundary matrix](ProppHardinsBinaryArrays.md)

## Why all roots are negative

Put n=m+1 and take Propp’s augmented equilateral triangle E_n. Call its n vertices on the bottom row boundary vertices for this argument. Allow them to be monomers and require every other vertex to be matched. Give an edge the weight equal to the product of y_i over the bottom vertices incident to it. Give each allowed monomer the same activity t. Write H_n(t) for this monomer-dimer polynomial.

For fixed covered bottom set D, each matching has edge weight ∏_(i∈D)y_i and monomer weight t^(n−|D|). The matching bijection gives 3^k A_m(w) such matchings when D=D(w), k=|D|/2, and the bracketed change map is a bijection with the even bottom subsets. Therefore

    H_n(t) = Σ_w 3^k(w) A_m(w) t^(n−2k(w)) ∏_(i∈D(w)) y_i
           = t^n G_m(3/t²;y).

For completeness, the multivariate monomer-dimer nonvanishing argument is short. Give all vertices complex monomer activities z_v of positive real part, and write Z_F for the polynomial on an induced subgraph F with nonnegative edge weights b_vu. Partition matchings according to what covers v. Induction on |F| gives

    Z_F / Z_(F−v) = z_v + Σ_(u adjacent to v) b_vu / (Z_(F−v) / Z_(F−v−u)).

Every denominator on the right has positive real part by induction, starting with the single vertex. Its reciprocal also has positive real part. Hence the displayed ratio has positive real part and Z_F is nonzero. This is the Heilmann–Lieb half-plane property in the form needed here. [Heilmann and Lieb, Theory of Monomer-Dimer Systems](https://collaborate.princeton.edu/en/publications/theory-of-monomer-dimer-systems-2/)

Now give the required matched vertices activity ε>0 and the bottom activity t. These polynomials have no zeros in the open right half-plane. As ε decreases to zero they converge locally uniformly to H_n. The limit is nonzero, since the term from w=0 has coefficient one at t^n. Hurwitz’s theorem leaves H_n with no roots in the open right half-plane. By H_n(−t)=(−1)^nH_n(t), the roots are all on the imaginary axis. Since G_m(0;y)=1, any root x of G_m is nonzero. Taking t with t²=3/x gives a nonzero root of H_n, which forces x to be strictly negative.

Write G_m(x;y)=∏_(j=1)^d(1+α_j x) for α_j>0. Under the probability measure proportional to ∏_(i∈D(w)) y_i on individual triangles, G_m(x;y)/G_m(1;y) is the product of the probability generating functions of independent Bernoulli variables with probabilities α_j/(1+α_j). Newton’s inequalities give log-concavity after dividing coefficient k by binom(d,k). For instance, the uniform polynomial at m=5 is 1+243x+982x²+160x³. Both conclusions include every nonnegative assignment of position weights, and the constant case is the empty Bernoulli sum.

## One small Pfaffian for the weighted count

Use zero-based indices and the boundary matrices from the matching bijection, S_1=0 and S_n=J_n+T_nᵀS_(n−1)T_n. The upper part of J_n is one on the first superdiagonal and zero elsewhere. T_n takes adjacent pair sums.

All even principal Pfaffians of S_n are nonnegative. First, T_n is totally nonnegative. In any nonzero determinant term each row uses its own column or the next one. Columns assigned to two increasing rows must increase, since two distinct choices cannot cross. Thus each square minor is zero or one. The Pfaffian minor summation formula shows that every principal Pfaffian of T_nᵀS_(n−1)T_n is a nonnegative combination of principal Pfaffians of S_(n−1). On adding J_n, expand the Pfaffian by deciding which pairs come from J_n. Each such pair is adjacent in the original indices and hence adjacent among the remaining indices of the minor. Moving an adjacent pair to the front uses an even permutation. Every contribution is consequently nonnegative. The induction begins with S_1 and the empty Pfaffian. The absolute value in the fixed-word formula can therefore be dropped.

Let N be the smallest even integer at least n. Pad S_n and y by a zero last row, column and weight when n is odd, and put Y=diag(y). Let B_N be skew with B_ij=(−1)^(i+j+1) for i<j. Then

    G_m(x;y) = Pf(B_N + x Y S_n Y).

To see the sign, expand the Pfaffian of the sum over the even subsets D placed in the second summand. For |D|=2k the shuffle putting D first has sign (−1)^(Σ_(i∈D)i+k). The matrix with all upper entries one has Pfaffian one at every even order by expansion along its first row. Hence the principal Pfaffian of B_N on the complement of D is (−1)^(Σ_(i∉D)i+N/2−k) by diagonal conjugation. Multiplying signs gives (−1)^(N(N−1)/2+N/2)=1. The second summand contributes x^k Pf(S_n[D])∏_(i∈D)y_i, as required. Padding contributes no nonzero terms involving the dummy index. The use of a Pfaffian for a boundary monomer-dimer generating function is classical. This identity gives the explicit small Pascal-matrix form for Hardin’s arrays. [Giuliani, Jauslin and Lieb, A Pfaffian Formula for Monomer-Dimer Partition Functions](https://arxiv.org/abs/1510.05027)

## Verification and priority

The standalone checker computes triangle counts with a direct row dynamic program. It compares all 4,094 bottom words through length 11 to the signed Pascal minors. It also checks the single Pfaffian at x=0,1,−2 at each size for cycling position weights 1,2,3,4, and certifies 72 distinct negative-root intervals by exact rational signs across the tested uniform and weighted polynomials. The proof gives real-rootedness, without a claim of distinct roots in general. The scoped search found the OEIS sequence, the general monomer-dimer property and the boundary Pfaffian literature. Priority for this particular application to the run statistic remains unverified. [Checker](check-propp-hardin-runs.cjs)

Run the checker from the repository root:

```sh
node ResearchNotes/check-propp-hardin-runs.cjs
```
