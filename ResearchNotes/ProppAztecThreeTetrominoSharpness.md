# When the three-tetromino Aztec divisibility bound is sharp

Let B(n) count tilings of the order-n Aztec diamond by square, horizontal straight and both horizontal skew tetrominoes (A356514). The known lower bound v₂(B(n))≥floor(n/2) is attained exactly when

    n is not congruent to 6, 7, or 8 modulo 12.

In the other three classes the valuation is at least floor(n/2)+1. This determines sharpness at every order. The larger exact exponents in the exceptional classes remain open. [Propp’s observation](https://math.colgate.edu/~integers/x30/x30.pdf#page=12) · [A356514](https://oeis.org/A356514) · [Existing binary-nullity proof](https://github.com/Caleshu/math-conjectures/blob/27b60ef6e423d527b742bdf8a860e736061f688e/ResearchNotes/ProppAztecThreeTetrominoDivisibility.md)

## The form on the binary kernel

Use the planar matching graph G_n with rows of lengths 1,…,n,n,…,1. Let K be its integral skew adjacency matrix for a Pfaffian orientation. Index rows from zero downward. Orient horizontal edges right in even rows and left in odd rows. In an unequal-row strip orient each downward-left edge upward, and each downward-right edge downward exactly when the upper row is even. Orient the middle joining edges downward. The triangular faces and middle rectangles are clockwise odd. Thus det K=B(n)^2.

Put h=floor(n/2). The binary kernel of K has dimension 2h. As in the existing proof, a half-solution is determined by its last row u and its within-half adjacency contribution f at that row. They are palindromes, and f has sum zero. Both halves in a full kernel vector are parameterized by (u,f) and (f,u), where u and f both belong to the zero-sum palindrome space P₀. Identify P₀ with F₂^h using its first h coordinates. In odd length its middle coordinate is zero.

For kernel vectors use the alternating form B₂(x,y)=xᵀKy/2 modulo two, on any integral lifts. It is well-defined by the binary kernel condition. Lift a basis of the kernel together with a complement to an integral change of basis of odd determinant. The skew form on the complement is nonsingular modulo two, so elimination over the 2-adic integers leaves a kernel block divisible by two. After division by two its reduction is B₂, since the cross terms were themselves even. Hence v₂(det K)=2h exactly if B₂ is nonsingular.

## Reduce to an h by h matrix

In a half, use the interval seeds U_s for s=1,…,n. Their row r is zero when r<s and otherwise is the sum modulo two of the initial segments of lengths s and r−s. At the boundary,

    u(U_s)=p_n(s)+p_n(n−s),     f(U_s)=e_s+e_(n+1−s).

The signed half form, divided by two on palindromic lifts, gives an alternating form H with coefficients

    H(U_s,U_t)=F(max(s,t)) for s≠t,
    F(t)=floor((n−1)/2)−floor((t−1)/2) modulo two.

The same formula applies to the lower half read from its outer tip. The horizontal edges cancel in reflected pairs. The two edges in a reflected pair in an odd one-based strip cancel, whereas those in an even strip contribute the mod-two overlap used in the single-triangle valuation proof. The mirror change of direction in the lower half changes at most the common sign on each such pair, which has no effect modulo two. The printed interval-overlap proof applies unchanged to this half form. [Interval seeds and overlap calculation](https://github.com/Caleshu/math-conjectures/blob/27b60ef6e423d527b742bdf8a860e736061f688e/ResearchNotes/ProppTriangularMatchingValuation.md)

For 1≤a≤h, let X_a and Y_a be the half-solutions whose boundary pairs in P₀ coordinates are (e_a,0) and (0,e_a). Then X_a=U_a+U_(n+1−a). The half-solution with simultaneous boundary e_a on both sides is

    Z_a=X_a+Y_a=Σ_(s=a+1)^(n+1−a) U_s.

Indeed its f has the reflected pair at a,n+1−a, while its u is e_a as a palindrome. Equivalently, sum X_j for j>a and add U_(n+1−a), adding the center singleton U_(h+1) when n is odd. The latter cancels the central boundary value. The boundary map is injective, so these descriptions specify the same solution.

Use the full kernel basis (X_a,Y_a) and (Y_a,X_a), with each pair denoting the top and bottom halves. The block form of B₂ is

    [ S  T ]
    [ T  S ],

where S=H(X,X)+H(Y,Y) and T=I+H(X,Y)+H(Y,X). The identity is from the middle joining edges, whose reflected pairs give twice the dot product of the first h coordinates; when n is odd the middle coordinate vanishes. Both S and T are symmetric over F₂ and S has zero diagonal. Adding the first block row to the second and then suitably adding one block column to the other gives determinant det(S+T)^2. Thus the remaining test is the matrix

    M = S+T = I + (H(Z_a,Z_b))_(a,b=1)^h.

For a<b, the seed interval of Z_b lies inside that of Z_a. Its self-pairing cancels. The left outer interval of Z_a contributes (b−a) times the sum of F on the Z_b interval; the right outer interval contributes the sum of its F values times the length of Z_b. Explicitly,

    H(Z_a,Z_b)
      = (b−a) Σ_(t=b+1)^(n+1−b) F(t)
        + (n+1−2b) Σ_(t=n+2−b)^(n+1−a) F(t)         in F₂.

## Odd orders

If n=2h+1 the second sum has zero multiplier. Pairing t with n+2−t in the first sum shows each pair contributes h modulo two. There are h+1−b such pairs. Thus if h is even, M=I. If h is odd, the off-diagonal value is (b−a)b for a<b. It is one precisely when a is even and b is odd.

Write h=2ℓ+1. The first odd coordinate is isolated in the off-diagonal graph. Order the remaining odd and even coordinates separately. The reduced matrix has two identity diagonal blocks and upper rectangular block C, now square of order ℓ, with ones on and above its diagonal. Its determinant is det(I+CCᵀ). The inverse of C is the unit upper bidiagonal matrix D. Congruence by D converts this determinant to det(I+DDᵀ). This is tridiagonal with off-diagonal ones, and diagonal ones except for the final zero. The leading all-one-diagonal tridiagonal determinants satisfy d_j=d_(j−1)+d_(j−2), with d₀=d₁=1. For ℓ≥2 the last zero makes the determinant d_(ℓ−2). For ℓ=0 or 1 it is respectively one or zero. Thus the matrix is singular precisely when ℓ≡1 modulo three, or n≡7 modulo 12.

## Even orders

Let n=2h and first take h≥1. In the h by h form M replace Z_a by W_a=Z_a+Z_(a+1) for a<h, and keep W_h=Z_h. This is a congruence, on both the identity summand and the H summand. For a<h the half-solution W_a is the sum of U_(a+1) and U_(n+1−a), while W_h=U_(h+1). Consequently the new matrix has the path adjacency on indices 1,…,h, a one at (h,h), and these additional symmetric off-diagonal entries:

    t_b = h+b modulo two                            for a<b<h,
    g_a = floor(h/2)+h+ceil(a/2) modulo two           for a<b=h.

For b<h the H entry is F(b+1)+F(n+1−b), since the two rightmost-endpoint contributions cancel. For b=h it is F(h+1)+F(n+1−a). The path adjacency and the last diagonal one are the Gram matrix of the neighboring differences applied to I.

Here is a finite transfer certificate for the determinant of this bordered matrix. For unknown vector (x₁,…,x_(h−1),z) write x₀=0 and require x_h=z. Treat w=Σ_(b<h)t_b x_b as an initial unknown and carry running sums p=Σ_(b<a)x_b, r=Σ_(b<a)t_b x_b, L=Σ_(b<a)g_b x_b. The equation at a<h solves for the next unknown. On the seven coordinates (xprev,x,p,r,w,z,L) its transfer is

    (x, xprev+t_a p+w+r+t_a x+g_a z, p+x, r+t_a x, w, z, L+g_a x).

Start at (0,x₁,0,0,w,z,0), perform h−1 steps, and require zero for each of

    x+z,    r+w,    xprev+L+z.

These are respectively the boundary identification, consistency of w, and the last-row equation. This gives a three by three matrix on (x₁,w,z) with exactly the same kernel as the original matrix. At h=1 the recurrence has no steps and the same conditions apply.

The pair (t_a,g_a) is 4-periodic in a and depends only on h modulo four. In each of the four phases, the product of the first twelve transfers is the identity. This can be verified by applying the displayed transfer to the seven standard basis vectors, as in the supplemental code. Because a twelve-step block starts in the same phase, the end conditions depend only on h modulo twelve. For completeness, the columns of the three by three matrix are

    h   columns
    1   100 010 101
    2   111 110 101
    3   001 000 111
    4   010 000 011
    5   100 010 111
    6   001 110 011
    7   100 111 010
    8   010 011 110
    9   001 000 010
    10  111 000 110
    11  100 111 101
    12  001 011 101

The singular cases are h≡3,4 modulo six, or n≡6,8 modulo twelve. The empty case n=0 is sharp. Combining the even and odd orders proves the theorem.

## Verification and a remaining question

The checker runs all 28 identity tests for the twelve-step transfer and regenerates the table. It also reconstructs the integral signed graph independently and directly checks 5,340 entries of S+T through order 40 by paired kernel lifts, along with the even bordered form. At each singular case S+T has corank one, as also follows in the odd case from the tridiagonal recurrence with unit neighboring entries. This gives corank two for the larger form B₂: in block coordinates it has the same kernel dimension as [S,M; M,0]. Indeed, if r spans ker M, then rᵀSr=0 because S is alternating. Therefore for each u in ker M the equation Mv=Su is solvable, with a one-dimensional space of homogeneous solutions. This leaves two free binary coordinates. This identifies the only two directions where further 2-adic analysis is needed. The all-order sharpness claim concerns the known lower bound, with no assertion of a formula for higher valuations. [Checker](check-propp-three-tetromino-sharpness.cjs)

No priority claim is made. Run `node ResearchNotes/check-propp-three-tetromino-sharpness.cjs` from the repository root.

**Second lift:** The [next divided pairing](ProppAztecThreeTetrominoSecondLift.md) gives exact exponents in eleven of the twelve classes. See also the [small determinant](ProppAztecThreeTetrominoBoundaryDeterminant.md) and the [weighted extensions](ProppAztecThreeTetrominoWeightedSharpness.md).
