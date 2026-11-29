# Exact powers of two in Propp's triangular matching sequence

Let P(n) count perfect matchings of the triangular lattice graph with rows of sizes 1 through n. For n≡0 or 3 modulo 4, the count is positive and

    v₂(P(n)) = ⌊(n+1)/4⌋.

The other positive orders have odd vertex count and no perfect matching. For the zero-based OEIS A071093 index k, this is v₂(a(k))=⌈k/2⌉. Equivalently the j-th term counted from one has exponent ⌊j/2⌋, as suggested in Propp's §6. Here we interpret the displayed floor as the exponent of 2, with one-based term numbering. The empty graph contributes a(0)=1. This proves the exact valuation. The suggested periodicity of the odd part is a separate problem. Priority is unverified.

## Signed adjacency

Number vertices by (r,i), with 1≤i≤r≤n from the top row down. Neighbors include consecutive vertices in the same row, and (r,i) connects to (r+1,i) and (r+1,i+1). In the usual plane drawing use x=i−(r+1)/2 and y=−r. For the skew signed adjacency K, give the edge left-to-right within row r sign (−1)^(r−1). Give the edges to the next row signs +1 and (−1)^r, respectively. The signs for the reverse direction are negatives.

Both types of triangular bounded face have an odd number of clockwise arrows. For a triangle with one upper vertex, the sign product in the counterclockwise direction (upper, lower-left, lower-right) is −1. For a triangle with two upper vertices, the sign product in the clockwise direction (upper-left, upper-right, lower) is +1. These products are equivalent to the clockwise-odd condition for triangles. The planar Pfaffian rule gives det K=P(n)^2 at admissible orders.

## Binary kernel from interval seeds

Work over F₂ and write p_r(j) for the prefix of length j in row r. For each seed s between 1 and n define an array U_s by taking row r zero for r<s and taking row r equal to p_r(s)+p_r(r−s) for r≥s. The nonempty rows are centered intervals or zero, hence palindromic.

These arrays solve the adjacency equations at every row r<n. To verify this, write D_r for adjacent differences from length r+1 to r, E_(r−1)=D_(r−1)^t for the contribution from row r−1, and T_r for path adjacency within row r. Over F₂ the row equation reads D_r u_(r+1)=T_r u_r+E_(r−1)u_(r−1). Denote the unit vector at position j by e_j, treating it as zero outside the row. For r≥s+1 the prefix identities are D_r p_(r+1)(j)=e_j, E_(r−1)p_(r−1)(j)=e_1+e_(j+1), and T_r p_r(j)=e_1+e_j+e_(j+1). These give e_s+e_(r+1−s) on both sides. The same value holds at r=s because u_s is all ones and u_(s−1)=0. At r=s−1 the difference of the next all-ones row is zero, as are the preceding equations.

The interior solution space has dimension n, since the first entry in each row is free and the preceding row equation determines the remaining entries successively by adjacent differences. The U_s form a basis since their first nonzero rows are distinct. The remaining row-n adjacency contribution of U_s is e_s+e_(n+1−s). Therefore the kernel of K modulo 2 has basis V_s=U_s+U_(n+1−s) for 1≤s≤⌊n/2⌋, with a middle singleton V_s=U_s when n is odd. It has dimension d=⌈n/2⌉.

## The form after dividing by two

For binary kernel vectors x,y define B(x,y)=xᵀKy/2 mod 2, using any integral lifts. This is well-defined, since changing a lift by twice an integer vector adds zero after division modulo 2, by the kernel condition for the other vector. Use the palindromic 0–1 lifts. The terms from horizontal edges cancel against their reflections, with any fixed edge contributing zero. In odd row-to-row strips the two reflected edge signs are opposite, so the terms cancel there too. In even strips the signs agree. Thus, after dividing by two, the form is the sum over even r of

    Σ_(i=1)^r ( x_(r,i)y_(r+1,i) + y_(r,i)x_(r+1,i) ) mod 2.       (1)

The right-hand side is a binary bilinear expression on all arrays, so it can be evaluated on the interior seeds and then restricted to the kernel.

For s<t let F(t) be the parity of the number of even rows r with t≤r<n. Expression (1) on U_s,U_t equals F(t). To see this, set r=2h. An active row-r seed s is a centered interval of half-width a_s=|h−s| with 2a_s cells. Its row-(r+1) version has odd length 2b_s+1 for b_s=max(h−s,s−h−1). When aligning the common left-edge indices i, an even interval from s and an odd interval from t are nested. Their overlap has odd size precisely when a_s>b_t. If both seeds are active at row r, exactly one of a_s>b_t and a_t>b_s is true. If both indices are ≤h this follows from a_s>a_t and b=a. If both are >h it follows from a_t>a_s and b=a−1. If s≤h<t the two comparisons are a_s≥a_t and a_t>a_s. If t=r+1, it is active only in the next row and b_t=h≥a_s, so there is no odd overlap. Later seeds contribute zero. This proves the formula for (1).

For two distinct paired kernel seeds s<t, the four terms from their constituent seeds sum to F(t)+F(n+1−t). Since

    F(u) = ⌊(n−1)/2⌋ − ⌊(u−1)/2⌋ mod 2,

this is 1 for n=4m and is the parity of t for n=4m+3.

For n=4m the form therefore has matrix I+J of even size 2m, where J is all ones. It is nonsingular because (I+J)^2=I in this size over F₂.

For n=4m+3 the paired-seed block of size 2m+1 has off-diagonal entry equal to the parity of the larger index. Its radical for m≥1 is spanned by e_1+e_2. In fact the even rows force x_3,x_5,…,x_(2m+1)=0 by successive suffix sums. The odd rows beginning at index 3 then force x_2=x_1 and x_4,x_6,…,x_(2m)=0. Pairing its radical generator with the middle singleton seed gives F(n)+F(n−1)=1. Adding this seed therefore gives a nonsingular matrix. For n=3 the paired block has size one and its only basis vector pairs with the singleton by F(2)+F(3)=1.

## Recover the exact valuation

Lift a binary basis consisting of a complement and the kernel to integral columns of a matrix of odd determinant. Apply the corresponding congruence to K. All rows and columns in the kernel block are even. Divide the last d rows by two. The resulting matrix modulo 2 is block lower triangular. Its upper-left block is the nonsingular form on the complement and its lower-right block is B, also nonsingular. Thus v₂(det K)=d, and det K=P(n)^2 gives v₂(P(n))=d/2=⌊(n+1)/4⌋. In particular the matching count at every admissible positive order is nonzero.

Run `node ResearchNotes/check-propp-a071093-valuation.cjs` from the repository root. The checker evaluates B directly using the signed edges, tests its rank and the interval recurrence through side 40, and independently compares exact signed determinants with the squared OEIS counts through side 16.

### Odd-part periodicity: a clarification

Write O(k) = a(k)/2^ceil(k/2) in the zero-based indexing of A071093. The stronger rule that O(k) modulo 4 depends only on k modulo 4 is false, even without the empty graph: a(2)=6 and a(6)=216893681800 give O(2)=3 and O(6)=27111710225, with residues 3 and 1. Both counts are reproduced by the signed-determinant checker. This does not refute 2-adic continuity, which allows a larger input modulus, or Propp’s specific example modulo 16.

Using the [OEIS table through k=44](https://oeis.org/A071093/b071093.txt), every pair in range separated by 8, 16, or 32 gives equal odd-part residues modulo 8, 16, or 32 respectively. These are finite checks only.

- Propp's observation in §6: https://math.colgate.edu/~integers/x30/x30.pdf#page=11
- OEIS A071093: https://oeis.org/A071093
- Clockwise-odd planar Pfaffian rule: https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_6/PDF/v6i1r6.pdf

See [modular checks through triangular side 96](ProppTriangularMatchingOddPart.md) for bounded evidence on the separate odd-part question.
