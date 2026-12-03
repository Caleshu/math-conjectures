# Propp's Conjecture 4 modulo four

Let L(n) be the count of Aztec diamond tilings by square and horizontal skew tetrominoes. Define L₀(m)=L(2m)/2^(2m−1) and L₁(m)=L(2m−1)/2^(m−1) for m≥1. Then

    L₀(m) ≡ (−1)^⌊(m−1)/2⌋                       (mod 4),
    L₁(m) ≡ (2m−1)(−1)^⌊(m−1)/2⌋                 (mod 4).

These are the two exact period-four patterns observed in [Figure 9 of Propp’s paper](https://math.colgate.edu/~integers/x30/x30.pdf#page=8). This proves the modulo-four instance of Conjecture 4 for every order. The conjecture’s general assertion covers all powers of two and remains open here.

## Odd order

Use the boundary Gram matrix from the proof of Conjecture 3. At n=2m−1 its last seed is all ones, and every earlier seed has precisely one reflected pair of odd entries. A symmetric earlier seed has center 2 modulo 4. An antisymmetric one has center 0. In either case the contribution of a pair of even entries to the norm is zero modulo 8. The contribution of the unique odd pair is 2 modulo 8. Thus the earlier seeds' norms are 6 modulo 8 for symmetric seeds and 2 modulo 8 for antisymmetric seeds.

All off-diagonal Gram entries are multiples of 4 by the earlier proof. Dividing the earlier rows by 2 leaves all off-diagonal entries even. Modulo 4 only the identity permutation can contribute to the new determinant, since any nonidentity permutation has at least two off-diagonal factors. There are ⌊(m−1)/2⌋ symmetric earlier seeds, since each extension flips the reversal sign, and the final norm is n. This gives the formula for L₁(m).

## Even order

Set n=2m and index seeds by i=1,…,m. The two reversal blocks of the Gram matrix divided by 2 are the left-half Gram matrices. Replace each left-half vector x_i for i≥3 by d_i=x_i−x_(i−2) using the original vectors on the right, and let d_1=x_1, d_2=x_2. This is a unimodular change within each reversal block. The resulting Gram matrix is diagonal modulo 4 with diagonal 1,2,…,2 by the prior minimum-index congruence. Divide all but its first row by 2. Again the determinant modulo 4 is just the product of its diagonal entries. The first entry is 1 modulo 4. To find the remaining entries modulo 4 it suffices to know the norms of d_i modulo 8.

The two extension maps on a left half x of length h are, up to overall sign,

    P(x)_p = x_(p−1)+2 ∑_(q≥p)x_q,
    A(x)_p = x_(p−1)+2 ∑_(q≤p−2)x_q.

Here x_0=0 and only 1≤q≤h enter the sums. Symmetric x extends by −P and antisymmetric x by A. For each i≥2, d_i has exactly two adjacent odd entries at every order from its own seed onward, since modulo 2 each extension shifts every entry right by one place. For i≥3 the two entries come from subtracting the two nested suffixes of lengths i and i−2. For i=2 they come from the all-ones seed on its left half.

Each extension preserves the norm of d_i modulo 8. For either map write it as shift plus twice a correction, ignoring the overall sign. The norm changes by 4 times the sum of the shift-correction dot product and the correction norm, modulo 8. Modulo 2 the shift-correction dot product counts ordered pairs of odd positions strictly in one order, so it is 1. The correction norm has parity equal to the sum of the correction entries. An odd input at position q contributes q times for P and h−q times for A. Two adjacent positions make either sum odd. Thus the change in norm is zero modulo 8.

For i=2 the starting norm is 2. For i≥3 put h=i−2. When seed i is first introduced, the older seed has left half −A(P(1,…,1)) after two extensions from length h. The vector d_i therefore has first two entries odd. For p≥3, the shifted P value is 1+2(h−p+2), and the prefix sum in the A correction has parity p−3 because the first P entry is even and the later entries are odd. Consequently each of the h remaining entries of d_i is congruent to 2h modulo 4. Its norm is 2 modulo 8 if i is even and 6 modulo 8 if i is odd. The normalized diagonal entries are therefore 1 for even i and −1 for odd i≥3. Counting the latter gives the formula for L₀(m).

## Reproducible checks

The [standalone checker](./check-propp-conjecture-4-residues.cjs) computes the normalized determinants modulo 256 at orders 1 through 560. Run it with `node ResearchNotes/check-propp-conjecture-4-residues.cjs`. It checks the formulas modulo four, and checks the predicted period modulo each power of two up through 256 wherever both indices are in range. The checks above modulus eight, including 48 comparisons at modulus 256, are finite evidence only.

## Sources

- Propp, §4 and Figure 9: https://math.colgate.edu/~integers/x30/x30.pdf#page=8
- [Proof of Conjecture 3 and the boundary Gram formula](./ProppAztecConjecture3.md)

The [modulo-eight follow-up](./ProppAztecConjecture4ModuloEight.md) proves both sequences modulo eight at all orders. Checks above eight remain finite evidence.

**Follow-up:** The [full proof](ProppAztecConjecture4FullProof.md) establishes periodicity from the first board at every power of two.
