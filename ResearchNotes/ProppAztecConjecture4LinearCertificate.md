# A linear-size period certificate for Propp’s Aztec-diamond sequences

Let F be either normalized sequence L₀(m)=L(2m)/2^(2m−1) or L₁(m)=L(2m−1)/2^(m−1) from Propp’s Conjecture 4. For k≥1 set D=7(k−1) and C=3(D+1). Fix an even positive shift h and an integer c. To prove

    F(m+h)−F(m) ≡ c (mod 2^k) for every m≥1,

it is sufficient to check it on 1≤m≤2C+1=42(k−1)+7. The certificate comes from an exact rational generating function for a suitable integer lift of the sequence modulo 2^k. Its denominator is a power of 1−z of degree linear in k.

[Propp’s Conjecture 4](https://math.colgate.edu/~integers/x30/x30.pdf#page=8) · [Boundary Gram proof and normalization](https://github.com/Caleshu/math-conjectures/blob/cb8f2bce30ec50e5735450a8aa6e4a25ce67ad16/ResearchNotes/ProppAztecConjecture3.md) · [Center-out recurrences](https://github.com/Caleshu/math-conjectures/blob/cb8f2bce30ec50e5735450a8aa6e4a25ce67ad16/ResearchNotes/ProppAztecConjecture4ModuloEight.md)

## 1. Truncate the expansion using the total power of two

Use the normalized Gram matrix M=I+E from the cited proofs. Its determinant is F(m) and E≡0 mod 2. For even boards use the half-Gram in the basis d₁=x₁, d₂=x₂, d_i=x_i−x_(i−2) for i≥3. For odd boards use the full Gram of the original seeds. The normalized row divisors are 1 for the first even or last odd row and 2 otherwise. For convenience extend the m=0 case by the empty matrix and determinant 1.

Expand det(I+E)=Σ_S det E[S,S]. Modulo 2^k only sizes t=|S|≤k−1 contribute. At fixed t and permutation, split the summation into cases according to which selected rows have divisor 2. Write 2^b for the resulting total row divisor, with b≤t. Express the product in that term with denominator 2^b, putting the identity-matrix subtraction over the row divisor for every entry. The numerator is then a product of raw dot products or the corresponding identity subtractions. Use the recurrences below to expand its seed coordinates. In a term with explicit numerator factor 2^q, discard it when q≥k+b. Each discarded term divided by 2^b is itself a multiple of 2^k. The total retained sum, including the empty minor, is therefore an integer F̃(m) congruent to F(m) mod 2^k. Each retained term has q≤k+b−1≤2(k−1). Individual retained summands can be rational before summing.

## 2. Bound the number of indices and the polynomial degree together

All coordinates are in the left half, counted outward from the center. At half-length H let R_H pad by one zero, and let U_H and V_H be the strict prefix and suffix sums with input length H and output length H+1. All their coefficients are comparisons of ordered indices subject to the input and output lengths. Signs of individual seeds can be removed by conjugating M by the diagonal sign matrix.

For even boards, the maps are R_H+2U_H and R_H+2V_H, alternately starting with the prefix. The birth entries of d_i for i≥2 and a=i−2 are 2(p+a²−p²+2a) for p≤a, then 1+2a and 1 at the last two positions. The d₁ birth entry is 1. Split 1+2a into its constant and even parts. Each nonconstant birth choice has a factor 2 and degree at most two in the indices. Every non-padding correction has a factor 2 and adds at most two free indices, its time and one input coordinate. Padding steps only preserve the coordinate labels.

For odd boards the final seed is all ones. For j<m an old seed starts after its first extension as an antisymmetric row of half-length j, with left entries −2p for p<j and 1−2j at p=j, and center zero. On an antisymmetric input x the next left half is A_Hx=(R_H+2V_H)x and the center is 2Σ x. On the ensuing symmetric input a with center c, change the overall sign so that the next left half is (R_(H+1)+2U_(H+1))a+c·1 and the center is zero. The resulting pair is double padding plus three kernels with factor 2 and one kernel U_(H+1)V_H with factor 4. The three kernels are R_(H+1)V_H, U_(H+1)R_H and the all-ones kernel. A simple correction adds at most its time and one input coordinate. The compound correction adds at most its time, one input coordinate and one internal coordinate, which is within two indices per factor of 2. There can be a final unpaired antisymmetric step A_H with the same bound. A final nonzero center is twice the sum of the preceding half. Split the exceptional birth entry 1−2j into constant and even parts. Again, every nonconstant birth term supplies a factor 2 and has degree at most two.

For a determinant term of size t there are t support indices. A factor from a half-dot product needs one shared endpoint coordinate, and one from a center product needs at most two endpoint coordinates for the two center sums. The final all-ones row fits the same accounting. Choose either left or center products when both occur. Those endpoints and the t support indices cost at most 3t free indices in total. The rest of the indices come from choosing correction times and kernels. For each freely summed index beyond the 3t allowance, charge it to a map correction. Charge the degree of the polynomial weight to the nonconstant birth pieces. The sum of the free-index count and the degree is at most 3t+2q, since the two charges use disjoint factors of 2. Constant identity terms do not add to the count. Thus the free-index count plus weight degree is at most 3(k−1)+4(k−1)=D.

Each retained term has a polynomial weight summed over indices in [0,m] with order, fixed-offset comparisons and parity conditions. Sorting the t support indices once lets each permutation of size t be fixed throughout the summation. Reversal tests depend only on parity, and the exceptional birth rows and identity terms use comparisons to 1 or m. Coordinates at a map step only compare with each other or with the step length H, H+1 or H+2. Birth comparisons use offsets through two. The even step window is i≤H<m. Odd pairs start at H≡j mod 2 with j≤H. When m−j is odd, the final paired half-length is m−1, so H≤m−3. When m−j is even, it is m−2, so H≤m−4. A single final A_H uses H=m−2. All other comparisons have offsets of absolute value at most two. In particular after fixing all residue classes modulo 2, each comparison in the halved indices has offset of absolute value at most two. The H≤m−4 bound uses H≡m modulo 2, so it becomes an offset of exactly two. The H≤m−3 bound has opposite parities and also remains within two.

## 3. One rational series controls every shifted difference

Write m=2x+e and each variable index as twice an index plus its fixed parity. The endpoints become 0 and x. Sort the variables together with the endpoints in all possible weak orders. For each gap between distinct successive values choose a fixed length 1, a fixed length 2, or length 3+g for an arbitrary nonnegative integer g. This resolves all comparisons, since any comparison crossing a gap of at least 3 has magnitude greater than 2, and all smaller gaps have specified lengths.

For one such case let G be the number of gaps, L the number of gaps of length at least 3 and s the sum of the fixed and minimum lengths. Then s−L≤2G. With the endpoints 0 and x the remaining variables satisfy x=s+Σg. A polynomial weight of degree d becomes a polynomial of degree at most d in the g variables after substituting x. Expand the weight in products of binom(g_i,a_i) with a=Σa_i≤d. The generating function in x of one product is z^(s+a)/(1−z)^(L+a). If L=0 the single point contributes a constant times z^s. As G≤number of free indices+1, we have L+a≤D+1. Giving every term denominator (1−z)^(D+1) makes each numerator degree at most

    D+1+s−L ≤ D+1+2G ≤ 3(D+1)=C.

Sum over every term type and fixed parity. The generating function of the integer sequence a_x=F̃(2x+e) is therefore P_e(z)/(1−z)^(D+1), with deg P_e≤C.

Advancing a sequence by r=h/2 multiplies its generating function minus its first r terms by z^(-r). After putting it over the same denominator, the numerator degree is at most max(C−r,D)≤C. Hence the generating function of a_(x+r)−a_x−c over this denominator still has numerator degree ≤C, for either parity. Its coefficients obey the homogeneous recurrence of (1−z)^(D+1) at every x>C. The recurrence has integer coefficients and the current term has multiplier one. Checking m=1 through 2C+1 includes x=1 through C on each parity. Since C≥D+1, the difference congruence then follows at every later x by induction. The check need not use the artificial even value at m=0.

Applying the certificate with h=c=2^(k−1) for k≥2 proves the stronger half-shift identity if all prescribed tests pass. Two applications give period 2^k. The nonzero change under the half shift makes that period minimal, since the least period of a one-sided periodic sequence divides each of its periods.

## 4. Evaluate the certificate without large boards

The same denominator shows that, on each parity, the coefficient sequence a_x mod 2^k is the reduction of a Newton polynomial of degree at most D from x=C−D onward. To construct it, use the D+1 values at x=C−D,…,C. Its coefficients in the basis binom(x−(C−D),j) are the initial finite differences on that interval. It agrees there by Newton interpolation. From x=C+1 onward both this polynomial and a_x obey the recurrence of (1−z)^(D+1). The recurrence has current coefficient one, so they agree modulo 2^k at all later indices.

Thus every shifted index in the certificate can be evaluated by finite differences using only the directly computed residues for m≤2C+1. When the shifted index lies within the direct range, it can be read directly. Half-shift verification at a fixed precision therefore needs only linearly many small board indices, even though the half shift itself is exponential in k. The supplied checker computes its Newton coefficients independently from the exact Gram determinant residues for each precision. Run `node ResearchNotes/check-propp-linear-period-certificate.cjs` from the repository root.

The Newton representation also proves eventual periodicity at every precision. For k≥2 put T=2^(k+floor(log₂ D)). Since v₂(binom(T,j))≥v₂(T)−v₂(j)≥k for 1≤j≤D, Vandermonde's identity shows that shifting x by T fixes every Newton basis element modulo 2^k. Thus 2T is an eventual period in m, valid for m≥2(C−D). This is not the sharp period 2^k from the start asked for by Propp.

## 5. Exact periods through modulo 32,768

The checker passed the stronger half-shift congruence for both sequences for every k from 5 through 15. The respective numbers of comparisons for each sequence were 175, 217, 259, 301, 343, 385, 427, 469, 511, 553 and 595. In total 8,470 comparisons passed. It used direct determinants for orders 1 through 1,190. A separate exact run modulo 512 for orders 1 through 1,198 matched all 599 values of each sequence evaluated by the finite-difference routine, including its extrapolated values. Separate direct Gram runs modulo 32 and 128 and a separate base run modulo 1,024 matched on their overlapping ranges. Together with the published lower moduli, the two sequences have exact period 2^k for 2≤k≤15.

The [exact eventual-period theorem](ProppAztecConjecture4ExactEventualPeriods.md) sharpens the tail bound to the predicted period at every precision.

**Follow-up:** The [full proof](ProppAztecConjecture4FullProof.md) establishes periodicity from the first board at every power of two.
