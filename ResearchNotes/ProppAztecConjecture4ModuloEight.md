# Propp's Aztec-diamond Conjecture 4 modulo eight

Let L(n) count the order-n Aztec diamond tilings by square and horizontal skew tetrominoes, with L₀(m)=L(2m)/2^(2m−1) and L₁(m)=L(2m−1)/2^(m−1). Both sequences modulo eight have period eight for every m≥1. Their blocks starting at m=1 are

    L₀  1 5 7 7 5 1 3 3
    L₁  1 3 3 5 5 7 7 1

The odd-order formula simplifies to L₁(m)≡2⌊m/2⌋+1 mod 8. The even-order formula is the diagonal product given below. This proves the k=3 instance of [Conjecture 4](https://math.colgate.edu/~integers/x30/x30.pdf#page=8). The conjecture ranges over all powers of two. The starting Gram determinant and modulo-four congruences are from the [Conjecture 3 proof](./ProppAztecConjecture3.md) and [modulo-four follow-up](./ProppAztecConjecture4ModuloFour.md).

## Odd orders

At order 2m−1 there is a final seed equal to the all-ones vector, and old seeds indexed by j=1,…,m−1, with starting row length 2j−1. Write the left-half coordinates of an old seed as x_k, where k is distance from the center. Let c be its center entry and t=m−j the number of extensions. The reversal sign is symmetric for even t and antisymmetric for odd t. By the boundary recurrence in the prior proof, the new left coordinate is the new center minus the quantity c+x_k+2Σ_(l<k)x_l. The new center is zero for a symmetric input and 2Σ_l x_l for an antisymmetric input. Thus the two extension formulas for the left coordinates are

    symmetric input       y_k = −x_k − 2Σ_(l<k)x_l − c
    antisymmetric input   y_k = −x_k + 2Σ_(l≥k)x_l.

The first extension of the all-ones seed gives x_k=−2k for k<j and x_j=−(2j−1). Thereafter j remains its sole odd left coordinate. For k<j, either map toggles the parity of x_k/2. For k>j, neither map toggles it, including the newly padded coordinate. Indeed the only odd x occurs at j, and a symmetric old seed has c/2 odd because the previous step from an antisymmetric row set its center to twice the sum. Thus the left coordinates away from j satisfy

    x_k/2 ≡ k+t−1 (mod 2) if k<j, and x_k/2 ≡0 if k>j.

The normalized old diagonal is its full squared norm divided by two. An odd left entry contributes 1 modulo 8. A flagged even left entry contributes 4. The center term c²/2 contributes 2 if t is even and zero otherwise. Thus, putting E_j=binom(j,2)+(m−j−1)(j−1), the diagonal is 1+4E_j+2·[m−j even] modulo 8.

For two old seeds j<l of the same sign, the left dot product modulo four gets a contribution only at j, of value 2·[(m−1) odd], because j and l have the same parity. The two centers add 2 modulo four exactly when both signs are symmetric. Therefore their normalized off-diagonal entry is 2 modulo 4 when j is odd, and 0 otherwise. Opposite signs are orthogonal. Interaction with the final seed has the divisibilities already proved in the modulo-four case. Its row toward any old seed has entries divisible by four, while the reciprocal entries are even. Every off-diagonal entry is even, so using at least three of them gives zero modulo eight. A transposition pairing the final seed with an old seed also vanishes, by the factors four and two. Thus only single old-seed transpositions can contribute among the nonidentity terms. Each old-seed transposition with both indices odd contributes 4, independent of the odd diagonal factors.

There are s=⌊(m−1)/2⌋ old symmetric seeds and r=⌊m/2⌋ odd old indices. Also Σ_j E_j=binom(m,3)+binom(m−1,3)≡binom(m−1,2) mod 2. The first equality follows by summing binom(j,2) and counting triples by their middle position in the second sum. Hence

    L₁(m) ≡ (2m−1)·[3^s + 4·(binom(m−1,2)+binom(r,2))]  (mod 8).

The right side has period eight. Its eight residues give 2⌊m/2⌋+1 mod 8 as claimed.

## Even orders

Use the prior unimodular change in the two reversal blocks of the half-Gram matrix. On the left half set d₁=x₁, d₂=x₂ and d_i=x_i−x_(i−2) for i≥3, where x_i is the seed born at order 2i. For each coordinate use k counted inward from the center side of the row, so as the row grows the old entries keep their k labels and one zero is padded at the large end. Rewriting the prior extension formulas gives, up to its overall sign, x_k+2R_k, where R is the strict prefix sum for a symmetric input and the strict suffix sum for an antisymmetric input. A seed difference follows the same map as both its constituents.

For i≥2, write h=i−2. At its starting half-length i, the last two entries of d_i are 1+2h and 1, and for 1≤k≤h its entry is

    2(k+h²−k²+2h).

For h>0 this follows by extending the all-ones row of size h twice, first with the negative prefix map and then with the suffix map, then subtracting it from the new seed. The first map without the negative sign gives 2k−1 for k≤h, and 2h at the padded position. The prefix of odd numbers sums to a square, giving the formula. At h=0 the formula is simply d₂=(1,1). Modulo two, d_i has its odd coordinates precisely at positions i−1,i thereafter. Every even entry keeps its residue modulo four up to the global sign, since the odd part of the correction is supported only inside the odd pair. Its even entries therefore remain 2 mod 4 when i is odd and k≤i−2, and 0 mod 4 otherwise.

### Diagonal entries

The initial squared norm of d_i, divided by two, is 1+2h(h+1)+2h·[h odd] mod 8. The even entries contribute 4h·[h odd] to the norm modulo 16 and the last two contribute (1+2h)²+1. At any later step the norm changes by 4(x·R+R·R) modulo 16. The correction R has precisely one odd coordinate, so R·R≡1 mod 4. For either map x·R=Σ_(k<l)x_k x_l. Modulo four this is the product of the two odd entries, since terms with an even entry occur twice against the two odd entries. Each step changes the sign of that product modulo four by adding 2 to exactly one odd entry. At half-length k this product is 1 mod 4 for even k and −1 for odd k, from its initial value 1+2h. Thus the norm increases by 8 mod 16 on extending from any even half-length, and is unchanged on extending from an odd one. It follows that for i≥2 the normalized diagonal at half-length m is

    D_i(m)=1+2h(h+1)+2h·[h odd]+4·(⌊(m−1)/2⌋−⌊(i−1)/2⌋)  (mod 8).

For d₁ the lone odd coordinate stays at k=1. The cross term x·R is even. On a symmetric step, at odd half-length k, the prefix correction has k odd entries, so the squared norm increases by 4 mod 8. On an antisymmetric step the suffix correction has no odd entry. The unscaled first diagonal is therefore D₁(m)=1+4⌊m/2⌋ mod 8.

### Off-diagonal entries

For 2≤i<j of the same parity, the dot product d_i·d_j is 0 modulo 8. First prove it at half-length j, when d_j has just appeared. Their disjoint odd pairs imply the dot product remains fixed modulo eight after this. Indeed, if x,y are the two vectors and R_x,R_y their strict corrections of the same type, the new dot product modulo eight is −x·y+2(Σ x)(Σ y). The product 4R_x·R_y vanishes since their sole odd correction positions are distinct. The sums are both even, so the second term vanishes. A dot product initially zero therefore remains zero.

To calculate at half-length j, both even-coordinate flags already determined above give a contribution of 4(i−2) if i is odd and zero if i is even from k≤i−2. At the odd pair i−1,i of d_i, one can use its initial odd residues 1+2(i−2),1 for the calculation. The intervening number of steps is even, so both residues toggle together in each pair of steps, up to global sign. The even entries of d_j at these two positions have the same residue modulo four, so simultaneous toggling changes their dot contribution by 0 modulo eight. A global sign also has no effect because the pair contribution is a multiple of four. With h=j−2 and F_k=k+h²−k²+2h, the pair contributes 2(F_(i−1)+F_i+2(i−2)F_(i−1)) mod 8. This is 4 for even i and 0 for odd i by reducing i modulo four and h modulo two.

At positions k>i, d_i has entries divisible by four. Those strictly before the odd pair of d_j thus contribute zero. The two entries of d_i at k=j−1,j are 4,0 modulo eight. To see this, its sum is initially 2 mod 4 and toggles by 2 every step, because each correction has exactly one odd entry. Its symmetric steps therefore always start with sum 2 mod 4. Such a step adds 4 to each existing or newly padded coordinate beyond i. An antisymmetric step leaves all far coordinates unchanged mod 8, and pads one zero. The last two extensions before j are symmetric then antisymmetric, so the two newest coordinates have residues 4,0. Their dot contribution is 4. Adding the contributions yields 0 mod 8 in both parity cases. Opposite-sign seeds have zero dot product exactly.

The prior modulo-four change of basis also shows that each off-diagonal dot product involving d₁ is divisible by four. After dividing the rows other than the first by two, the normalized entries between indices at least two are divisible by four. The entries involving index one have factors four in its row and two in the reciprocal column. Thus every nonidentity determinant term vanishes mod 8, giving

    L₀(m) ≡ ∏_(i=1)^m D_i(m)  (mod 8).

When m is increased by eight the old factors are unchanged. For the new factors with i≥2, the formula is unchanged when i is increased by four at fixed m, so the eight added factors form a square of an odd product and multiply to 1 mod 8. This proves the period. Evaluating m=1,…,8 gives the displayed block.

## Verification

The standalone checker computes the normalized determinants directly at orders 1 through 320, validates the two formulas, and verifies 338,120 transformed even Gram off-diagonal entries against the congruences proved above. Run `node ResearchNotes/check-propp-conjecture-4-mod-eight.cjs` from the repository root. [Checker](./check-propp-conjecture-4-mod-eight.cjs)

The [modulo-sixteen follow-up](./ProppAztecConjecture4ModuloSixteen.md) proves that both normalized sequences have exact period sixteen modulo sixteen at every order.

**Follow-up:** The [full proof](ProppAztecConjecture4FullProof.md) establishes periodicity from the first board at every power of two.
