# Propp’s Aztec-diamond Conjecture 4 modulo sixteen

Let L count Propp’s tilings by square and horizontal skew tetrominoes. Define L₀(m)=L(2m)/2^(2m−1) and L₁(m)=L(2m−1)/2^(m−1), as in [Propp, §4](https://arxiv.org/pdf/2204.00158#page=9). For all m≥1 both sequences have period 16 modulo 16, with exact blocks

    L₀: 1 5 7 15 5 1 11 11 9 13 15 7 13 9 3 3
    L₁: 1 3 11 13 13 15 7 9 9 11 3 5 5 7 15 1

Both periods are minimal, since the residues at m=1 and m=9 are 1 and 9. This proves k=4 for both parity sequences in Conjecture 4. The conjecture across all powers remains open. Use the boundary Gram matrix, row divisions, and basis change from [the published modulo-eight argument](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/ProppAztecConjecture4ModuloEight.md). The checker independently tests the formulas on orders 1 through 320.

## Even orders

In the center-out coordinates from the modulo-eight proof, with overall signs omitted, extend an old left half by appending zero and applying I+2U or I+2V, where U is the strict prefix sum and V the strict suffix sum. They alternate, beginning with U at birth for each seed difference d_i. Multiplying any row by −1 has no effect on either its norm or the determinant. Use d₁=x₁, d₂=x₂, d_i=x_i−x_{i−2} for i≥3. For i≥2 write h=i−2. Its birth row is

    d_i(k)=2(k+h²−k²+2h) for 1≤k≤h, then 1+2h,1.

There are always two adjacent odd positions i−1,i. The total is 2 modulo four at birth. For either map the sum of all corrections, including the new position, is odd by adjacency of the odd pair. Thus the total toggles by two modulo four each step, and is 2 on a prefix input and 0 on a suffix input. The even entries modulo four stay fixed outside the odd pair: every prefix or suffix correction there contains zero or two odd entries. In particular positions past i are divisible by four.

### Old norms repeat after eight extensions

For i≥2, start at any current half-length H≥i. On the first H entries, treat U and V as fixed H by H matrices. On that block, the actual extensions agree with these fixed maps, except that each suffix step adds twice the sum of the entries in the appended tail to every old coordinate. The tail is divisible by four. Thus every such correction to the head lies in 8Z/16Z and its propagation through future fixed maps is trivial modulo sixteen.

After eight steps the product of the fixed matrices is (I+2A+4B)^4 in either starting order, with A=U+V=J−I and J the all-ones matrix. Reducing the binomial expansion gives I+8(A+A²)=I+8(H−1)J modulo sixteen. It fixes the head modulo sixteen because the head sum was even.

Modulo eight each prefix step adds four to every tail coordinate, including its new position, since the prefix input sum is 2 modulo four and all existing tail entries are multiples of four. Suffix steps leave existing tail entries unchanged modulo eight and append zero. If the eight steps start with a prefix, the tail sum divided by four has parities 1,0,1,0 at the four suffix inputs. Indeed the four prefix steps toggle 1,3,5,7 positions respectively. If they start with a suffix, every prefix step toggles an even number of positions and the four suffix inputs all have tail sum 0 mod eight. In both cases the four suffix corrections to the head sum to zero modulo sixteen. The final tail has an even number of entries equal to four modulo eight, so its total squared norm vanishes modulo 32. Thus the normalized D_i(m)=||d_i||²/2 has period eight in m for m≥i.

### Shifting the birth index by eight preserves normalized norms

At birth for d_{i+8}, remove its first eight entries z. The remaining entries match d_i modulo sixteen by the displayed birth formula, since h and the coordinate labels have both increased by eight. The entries of z have one constant even residue modulo four. Their sum is 0 modulo eight and their squared norm is 0 modulo 32 at birth. In fact z_k=2(C+k−k²) for a constant C. Over the eight indices, Σ(k−k²)=−168, and exactly four of the even values k−k² equal 2 modulo 4, so the sum of their squares is 0 modulo 8. Expanding gives both congruences.

Under the same extension operations on the longer row, the front block stays at a constant residue modulo four because each correction is even, including the suffix sum of the remaining block with its two odd positions. Its sum mod eight is unchanged because its weighted correction sum uses the weights 0,…,7, with total 28, and any constant supplied by the rest appears eight times. Its norm mod 32 is unchanged as well. Writing the update as z+2R, the norm changes by 4Σ(z_k R_k+R_k²). If z≡2 mod 4 entrywise, every summand in parentheses is zero mod eight since R_k is even. If z≡0 mod 4, each R_k/2 has the same parity, being zero for a prefix and the parity of half the remaining sum for a suffix. With eight terms that norm change vanishes again. Since the front sum is zero modulo eight, its prefix correction to the remaining coordinates vanishes modulo sixteen. Its suffix correction to those coordinates is zero. Hence the remaining coordinates track the shorter row modulo sixteen and the extra front block gives no norm contribution modulo 32. This proves D_{i+8}(m+8)=D_i(m) mod 16 for all m≥i≥2.

### The exceptional first seed

The lone odd coordinate of d₁ is at position one. For m=2r or 2r+1 there are r farther coordinates equal to 2 modulo four: a prefix step flips all existing far flags and appends a flag, and a suffix appends an unflagged zero. The first coordinate is unchanged at a prefix and gains 4r modulo eight on the suffix from length 2r. With s=⌊(m−1)/2⌋, it follows that

    D₁(m) ≡ 1+4⌊m/2⌋+4s(s+1)   (mod 16).

For odd i≥3 the raw dot product d₁·d_i is 4 modulo eight. To see this at birth, put h=i−2 odd and let x=d₁ at length i. The last two entries of x are 2S_h,0 modulo eight, with S_h the sum of d₁ at length h, because the last two moves were prefix then suffix. The coefficient of x₁ in the birth dot product is 6 modulo eight. Other entries of x are even. At the remaining positions ≤h the coefficient is 2 or 6, which give the same contribution against an even entry. At position i−1 the coefficient differs from 3 by 0 modulo 4, which also suffices. The dot product is therefore 4x₁+2S_i+2S_h≡4, using S_i≡S_h+2 mod 4. This sum relation follows because the prefix has h odd correction entries and the subsequent suffix has none.

Once the seeds coexist, for a common map the raw dot product changes, modulo eight, by 2(S_x S_y−x·y)+4 R_x·R_y. At a prefix the old sums are odd and 2 mod 4 respectively, and their odd correction positions intersect in exactly one position. The two contributions of four cancel. At a suffix there is no odd correction for d₁, and the other sum is 0 mod 4. Therefore the dot product remains 4 modulo eight. Even i have opposite reversal sign and are orthogonal.

### Determinant and period

The normalized entries between two different indices ≥2 are multiples of four, by the existing modulo-eight proof. The reciprocal first-row entries have factors four and two. Thus the only nonidentity terms that can survive are a single transposition of d₁ and an odd i≥3. Each contributes −8 relative to the odd identity product. Consequently

    L₀(m) ≡ (∏_{i=1}^m D_i(m))·(1−8⌊(m−1)/2⌋)   (mod 16).

All old factors are unchanged under m→m+16. In the new block, pair i with i+8. The birth shift and eight-extension period show that each pair has the same value modulo 16. At fixed m the published modulo-eight formula for D_i(m), i≥2, has period four in i. Thus the eight squared factors pair again by i modulo four, since congruence modulo eight implies equality of squares modulo sixteen. They form a product of odd fourth powers, equal to 1 modulo sixteen. This proves the even-order period.

## Odd orders

The last seed is all ones. For each old seed with birth index j<m, write t=m−j, let X be its unique odd left coordinate at distance j from the center, and let E_{j,t} count the indices k<j with k+t−1 odd. The modulo-eight proof gives that the other left coordinates are even, with x_k/2 odd exactly at those E positions. All positions beyond j are multiples of four. The center is zero for odd t and twice the previous left sum for positive even t.

At the first extension X=−(2j−1). On an antisymmetric input the extension keeps X unchanged modulo eight, since its formula at j is X+2Σ_{k>j}x_k. It sets the center to 2X+4E_{j,t} mod 8. On a symmetric input the next odd coordinate is −X−4E_{j,t}−c mod 8. Since E_{j,t}+E_{j,t−1}=j−1 and the preceding step kept X fixed modulo eight, the symmetric step sends X to −3X−4(j−1) modulo eight. Its square therefore changes by 8j modulo sixteen. Consequently the old normalized diagonal is

    D_j(m) ≡ (2j−1)² + 8j⌊(t−1)/2⌋ + 4E_{j,t} + 2·[t even]  (mod 16).

Here each flagged even entry contributes four, and a nonzero center gives 2 modulo sixteen because its half is odd. The last diagonal is 2m−1.

Let r=⌊m/2⌋ count odd old indices. Each transposition between a pair of old odd indices contributes −4 relative to the identity term, and the others contribute zero. Indeed the normalized old-old entry is 2 modulo 4 precisely for two odd indices, by the mod-eight argument, and the diagonals of such a pair agree modulo 4, so their product is 1 modulo 4. An old antisymmetric seed is orthogonal to the final seed. For an old symmetric seed the raw dot product with it is 2Σ x_k+c≡4X+4(E_{j,t}+E_{j,t−1})≡4j (mod 8). The two reciprocal entries have row divisors 2 and 1, so this transposition contributes −8 relative to the identity precisely when both j and m are odd.

Each term using at least four off-diagonal factors vanishes because all such factors are even. For a 3-cycle the reversed permutation has the same sign and product because the normalized Gram differs from a symmetric one only by row scalings. Pairing the two orientations kills these terms mod 16. Thus

    L₁(m) ≡ (2m−1)·(∏_{j<m}D_j(m))·[1−4 binom(r,2)−8r·[m odd]]  (mod 16).

On increasing m by 16 the old factors and the bracket remain unchanged. Among the 16 new factors, pairs j,j+8 agree mod 16, since t changes by eight in the opposite direction and E increases by four. Each squared factor is 1+8(E_{j,t}+[t even]) mod 16. Among the first eight of these factors the sum of E parities is even, because shifting j by four and t by minus four increases E by two. The indicator [t even] is also even in sum over eight. Hence the new factors multiply to 1 modulo sixteen. This proves the odd-order period and gives the listed block.

## Verification

Run `node ResearchNotes/check-propp-conjecture-4-mod-sixteen.cjs` from the repository root. Direct normalized Gram determinants and the formulas agree for board orders 1–320. This replay checks the formulas, not the unbounded range on its own. At higher moduli, additional off-diagonal terms can survive; the proof does not claim a uniform lifting step.

See also the [linear certificate and the exact periods through modulo 32,768](ProppAztecConjecture4LinearCertificate.md) and the [exact eventual periods at every precision](ProppAztecConjecture4ExactEventualPeriods.md).

**Follow-up:** The [full proof](ProppAztecConjecture4FullProof.md) establishes periodicity from the first board at every power of two.
