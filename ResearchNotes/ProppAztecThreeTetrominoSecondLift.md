# The second factor of two for the three-tetromino Aztec counts

Let B(n) be the A356514 count of order-n Aztec diamonds tiled using square and horizontal straight and skew tetrominoes. Write h=floor(n/2). Then

    v₂(B(n)) = h       if n is outside the classes 6,7,8 modulo 12,
    v₂(B(n)) = h+1     if n≡7 or 8 modulo 12,
    v₂(B(n)) ≥ h+2     if n≡6 modulo 12.

Only the exact valuation in the class 6 modulo 12 remains open. The first line is the earlier sharpness theorem. The new result follows by evaluating the next divided form on its two-dimensional radical. [A356514](https://oeis.org/A356514) · [Sharpness theorem](https://github.com/Caleshu/math-conjectures/blob/75e068ba562b00bedffc5dd1ff0e346841646236/ResearchNotes/ProppAztecThreeTetrominoSharpness.md) · [Explicit radical words](ProppAztecThreeTetrominoSingleEdgeWeights.md)

## The scalar for the next division

Use the established integral Pfaffian matrix K. Its binary kernel has dimension 2h; the first divided form on that kernel is xᵀKy/2 modulo two. For an exceptional order let x,y be the two zero-one lifts of the explicit radical vectors. On each triangular half they are given by 12-periodic seed words v,w. The full vectors have top and bottom words (v,v) and (w,w+v), respectively. The word selection depends only on n modulo 24. Every word has even parity on a full block.

Put r_x=Kx/2 modulo two and r_y=Ky/2 modulo two. Since x,y lie in the radical of the first divided form, r_x and r_y are orthogonal to the binary kernel. Thus one can solve Kb_x=r_x and Kb_y=r_y over F₂. The corrected lifts x+2b_x and y+2b_y are killed by K modulo four. The second divided pairing is

    λ(n) = xᵀKy/4 + b_xᵀr_y   (mod 2).

Indeed, expanding the pairing of the corrected lifts produces three additional binary terms, all equal to b_xᵀr_y by the two equations for the b vectors. The initial integer division by four is valid by the radical condition. The value is independent of the chosen solutions.

To relate this to the count, eliminate a nonsingular alternating complement to the binary kernel over the 2-adic integers. Factor two out of the remaining 2h rows and then eliminate a nonsingular complement to the two-dimensional radical of the first divided form. In doing so one can use representatives corrected to satisfy Kx′≡0 modulo four, as above. Factoring two from the last two rows gives modulo two the alternating matrix with off-diagonal entry λ(n). Thus λ=1 gives v₂(det K)=2h+2 and v₂(B(n))=h+1. If λ=0, the last two rows each supply another factor of two, giving v₂(B(n))≥h+2. This uses the earlier proof that the first divided radical has dimension exactly two.

## Computing b_x by an inhomogeneous half recurrence

Read each triangular half from its tip. Label a site in row r, column i by a=i−1 and b=r−i. Thus a,b≥0 and r=a+b+1. The binary forcing on the rows before the join is R_r(i), the corresponding entry of r_x. For a particular solution on a half, start with zero in its first row. Given rows u_(r−1),u_r, put

    g_(r+1)(i) = Σ_(j<i) R_r(j),
    u_(r+1)(i) = u_r(i)+u_r(i−1)+u_(r−1)(i−1)+g_(r+1)(i).

All operations here are over F₂, and out-of-row entries vanish. The sums of adjacent entries of u_(r+1) give exactly the adjacency equation on row r, by cancellation of the repeated terms.

There is a rectangular-prefix description of this recurrence. Write a row as a Laurent polynomial in z, with positions indexed by physical coordinates x=2i−r−1. Multiplication by L=z+z⁻¹ is the sum of the two embeddings of a preceding row. The Green kernel for u_(r+1)=L u_r+u_(r−1)+g_(r+1) at an elapsed distance d is Σ_(j=0)^d z^(d−2j). It has starting values 1,L and obeys the recurrence by cancellation in characteristic two. Thus the contribution of a source at coordinates (A,B) to (a,b) is one precisely when A≤a and B≤b. The particular solution at (a,b) is the inclusive rectangular prefix of g, which at source (A,B) is

    g(A,B)=Σ_(p=0)^(A−1) R(p,A+B−1−p).

Here R is the forcing on the preceding row in the same left-right coordinates. The empty sum is zero.

Let u and f denote the two boundary arrays of a particular half, with f equal to its last-row adjacency contribution from within that half. The remaining seam residual on the top is r_x at the top seam plus f_top+u_bottom, and the lower residual is analogous. Both residuals are palindromes: subtract the particular two halves from any existing solution and use the known homogeneous boundary image P×P₀. In that image P is the palindrome space and P₀ its zero-sum subspace. Correct each half by a homogeneous solution with f=0 and u equal to the opposite residual. For a palindromic seed word α, the interval-seed formulas give f=0 and u_i=α_i. In fact f_i=α_i+α_(n+1−i), and u_i=T+P(i−1)+P(n−i)=P(i−1)+P(i) when the word is a palindrome. Therefore use the opposite residual itself as the seed word. If G(s) is its binary prefix, the correction at (a,b) is

    G(a+b+1)+G(a)+G(b).

This constructs b_x in quadratic rather than full-matrix time.

## A period bound for λ

A vertex of either half is specified by (a,b,d), where d=n−r and a+b+d=n−1. All are nonnegative. The forcing R in the interior of either half depends only on a,b modulo 12 and whether each equals zero, with n fixed modulo 24. To see this, the original vectors x,y evaluate as sums of binary prefixes of their 12-periodic even-parity seed words. Thus the values are 12-periodic in a,b. Signed adjacency uses neighboring positions at distance at most one in these coordinates, except for absent neighbors at the two row edges where a=0 or b=0. The signed orientations are periodic in the row parity. Taking Kx/2 modulo two preserves this description because Kx at a vertex is an even integer given by those exact local data. At the seam the extra opposite-row term is governed by the separate flag d=0.

For fixed n modulo 24, extend the nonseam forcing R to the whole quadrant by these same rules. This is possible since any interior position occurs before the seam of a sufficiently large order in the same class. It is a sum over F₂ of a function periodic modulo 12 in both coordinates, two such functions restricted respectively to a=0 and b=0, and a correction at (0,0). Write the periodic part as U(a,b). In g(A,B), its contribution is Σ_(p=0)^(A−1) U(p,A+B−1−p). This is periodic in A with period 24, and in B with period 12. Shifting A by 24 keeps the summands unchanged and adds two complete periods in p. The line a=0 contributes a periodic term when A>0, which can be written as a periodic function minus its restriction to A=0. The line b=0 contributes only when B=0 and A>0. The point (0,0) contributes only at (A,B)=(1,0). Taking the inclusive rectangular prefix now makes the periodic terms 48-periodic in both coordinates. The line terms have the same property, apart from possible indicators for a=0 or b=0, and the point term contributes the step a≥1. Thus the particular half solution depends only on a,b modulo 48 and on the two zero flags.

At the seam, u and f of the particular solution involve only the last two rows and nearest neighbors. The opposite-row residual word therefore depends on n,a,b modulo 48, with possible boundary corrections at a or b equal to 0 or 1. Fix n modulo 48. For n≥4, this word is a 48-periodic word with at most four corrections, at indices 1,2,n−1,n. Its prefix G(s) is consequently periodic modulo 96 in s, with extra terms determined by s and n−s being 0, 1, or at least 2. In G(a+b+1), G(a), and G(b), these flags are determined by placing each of a,b,d in the three categories 0,1,≥2. Thus the corrected b_x, and hence its product at a vertex with r_y, is a function of n,a,b,d modulo 96 and their three boundary categories.

Sum that product over all a+b+d=n−1 in both halves. For a given choice of the three categories and residues, each unrestricted variable has a least allowed value at most 97 and increases in steps of 96. If k variables are unrestricted, there are binom(t+k−1,k−1) choices, with t the remaining total after dividing by 96. For n≥300, each compatible residue choice with k>0 has t≥0 because the sum of least values is at most 291. Cases with k=0 contribute zero at these orders. Increasing n by 384 increases t by four, and all the displayed binomial coefficients have degree at most two and period dividing four modulo two. Thus b_xᵀr_y has period dividing 384 for n≥300.

The other term uses xᵀKy modulo eight. The signed summand at each vertex is periodic modulo 12 in a,b,d with the same fixed boundary categories, once n modulo 24 is fixed. The same composition argument with step 12 and arithmetic modulo eight applies. The binomial coefficients of degree at most two have period dividing 16 modulo eight. Thus xᵀKy modulo eight has period dividing 192 for n≥300. The division by four gives a value modulo two with the same period. Together both terms prove λ(n+384)=λ(n) for all exceptional n≥300.

## Finite certificate and conclusion

Check each exceptional order below 300 and one further complete block of 384 consecutive orders, namely all exceptional orders in 0≤n≤683. The checker evaluates both summands via the signed graph and inhomogeneous recurrence, and checks directly at every tested order that Kb_x=r_x modulo two. For all 171 orders it returns λ(n)=0 at n≡6 modulo 12 and λ(n)=1 at n≡7 or 8 modulo 12. The bound just proved propagates these values to every exceptional order. [Standalone certificate](check-propp-three-tetromino-second-lift.cjs)

Run `node ResearchNotes/check-propp-three-tetromino-second-lift.cjs` from the repository root.
