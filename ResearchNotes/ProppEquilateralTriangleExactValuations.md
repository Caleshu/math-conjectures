# Exact powers of two at two families of equilateral triangle sizes

Let M_n count perfect matchings of Propp’s augmented equilateral triangle in Figure 15, with n exterior vertices along the bottom. For q=2^r, r≥1, set s=(q−1)/3 for even r and s=(q+1)/3 for odd r. Then

    v₂(M_q) = (q−2s)/2,
    v₂(M_(q+2)) = (q+1−s)/2   if q≠4,
    v₂(M_6) = 5.

These are exact valuations. At sides 1,024 and 1,026 the exact exponents are 171 and 342, respectively. The proof also gives a size-n Pfaffian for every even side, replacing the straightforward signed adjacency Pfaffian of size n². The exact valuation at other even side lengths is not determined here. This concerns the companion question about powers of two. The original Problem 31 concerned powers of three and was settled earlier. The proof below independently recovers the factor 3^(n/2). [Propp’s Figure 15](https://library.slmath.org/books/Book38/files/propp.pdf#page=32) · [Prior 3-divisibility proof](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1n10) · [Previous nullity and lower-bound proof](ProppEquilateralTriangleTwoDivisibility.md)

## Integral boundary Pfaffian

For each elementary up-triangle, call the original vertices L, A, R for left, apex and right, and let C be its inserted center. Orient the six edges L→A, A→R, L→R, A→C, C→L and C→R. These orientations agree throughout because each edge belongs to a single up-triangle with center. Each of the three small bounded faces inside an up-triangle has one or three clockwise edges. An unfilled down-triangle has exactly one clockwise edge. Thus this is a Pfaffian orientation by Kasteleyn’s planar face rule. [Kasteleyn’s theorem](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v9i1r29/pdf/#page=5)

Order the original vertices first and the centers last. The integral skew adjacency has blocks D, B, −Bᵀ, 0. In the column of B for a center, the apex entry is +1 and both lower-corner entries are −1. With bottom row free, the equations Bᵀu=0 extend a unique integral vector using u_A=u_L+u_R. Arbitrary integer right-hand sides likewise extend uniquely with bottom row zero. The kernel basis from bottom unit vectors and the lifts of the right-hand-side unit vectors therefore give a unimodular basis of the exterior lattice. After the associated congruence, each center row and column couples only to its corresponding lift, by an entry of magnitude one. Expanding the Pfaffian along those rows and columns leaves, up to sign, the restriction of D to the kernel basis.

Write L∧R for the difference between the two ordered tensor products of the exterior evaluation maps. In a single cell the oriented exterior edges contribute L∧A+A∧R+L∧R=3 L∧R because A=L+R on the kernel. If S_n is the sum of the wedges of adjacent values over all rows of the Pascal triangle of bottom length n, then

    M_n = 3^(n/2) |Pf(S_n)|.

Equivalently S_1 is zero and S_n=J_n+T_nᵀS_(n−1)T_n, where J_n has upper adjacent entries one and T_n maps a row to its consecutive pair sums. This gives a short integral algorithm for exact matching counts and valuations.

Use homogeneous polynomials on two copies of the boundary coordinates, with variables X,Y and U,V. The evaluation at a triple (a,b,c) is X^aY^b(X+Y)^c on the first copy, and the analogous value on the second. The exterior corners of a cell with a+b+c=n−2 are obtained by multiplying by X, X+Y and Y. Thus the coefficient matrix of

    (XV−YU) h_(n−2)(XU,YV,(X+Y)(U+V))

is S_n up to a common sign. Here h_m is the complete homogeneous symmetric polynomial of degree m.

## Coefficients after a change of variables

Work in the ring of 2-adic integers with a primitive cube root ω adjoined. Its residue field is F₄. Make the same change of variables on both copies,

    X=a+b,       Y=ωa+ω²b,
    U=a′+b′,     V=ωa′+ω²b′.

The change is invertible over this ring because ω²−ω is a unit. Its induced change on homogeneous monomials is also invertible. It therefore preserves 2-adic Pfaffian valuation. Write P=ab′, R=ba′, x=aa′, y=bb′, z=P+R and Δ=P−R. The wedge XV−YU is a unit times Δ. The three arguments of h_m become z+λ_η with λ_η=ηx+η⁻¹y for η in {1,ω,ω²}. Let H_m=h_m(z+λ_1,z+λ_ω,z+λ_(ω²)) and T_m=H_m at z=0, with T_m=0 for m<0. The generating function and its coefficients are

    Σ_m H_m t^m = 1/[(1−zt)^3−3xy t²(1−zt)−(x³+y³)t³],
    H_m = Σ_(d=0)^m binom(m+2,d+2) z^(m−d) T_d.

For the second identity, each factor 1−(z+λ)t equals (1−zt)(1−λ t/(1−zt)). Expanding the resulting series in T_d gives the displayed binomial. The specialization z=0 also gives T_m=3xy T_(m−2)+(x³+y³)T_(m−3).

The coefficient matrix of ΔH_(n−2) in degree n−1 has an exact residue-class decomposition. Multiplying a,a′ by ω and b,b′ by ω² fixes P,R and cyclically permutes the three linear arguments of h. A monomial at row index i and column index j, with indices denoting the exponents of a and a′, acquires factor ω^(n−1−i−j). Thus its coefficient is zero unless i+j≡n−1 mod 3. One residue class pairs with itself and the other two pair with each other. The Pfaffian factors, up to sign, into the Pfaffian on the self-paired class and the determinant of the coupling between the other two classes, which have equal size in the cases used below.

## Three specializations at powers of two

Let q≥4 be a power of two and H=q/2. According to the residue of q modulo 3, the following mod 4 expressions for T_(q−2) hold:

    if q≡1 mod 3,  T_(q−2) ≡ −xy (x^(q−1)−y^(q−1))/(x³−y³),
    if q≡2 mod 3,  T_(q−2) ≡ (x^(q+1)−y^(q+1))/(x³−y³).

Each quotient is an ordinary polynomial. All its nonzero coefficients after including the prefactor are −1 in the first case and +1 in the second. The x-exponents j run through 1 mod 3 or 0 mod 3, respectively. There are s(q) such indices. The same support statement modulo 2 holds for q=2, when T_0=1.

Here is a derivation and two identities also needed below. The ordinary partial fractions for a complete homogeneous polynomial give

    3(x³−y³) T_m = Σ_η (x−ηy) η^(−2) λ_η^(m+2).

Indeed λ_η−λ_θ=(η−θ)(x−κy) for the third root κ, and the product of the two differences of η from the other roots is 3η². At m=q−2, use binom(q,k)≡0 mod 4 except at k=0,H,q, with binom(q,H)≡2. This follows from k·binom(q,k)=q·binom(q−1,k−1) and the oddness of the second binomial. The middle contribution 2(xy)^H is independent of η, so its sum in the partial fractions vanishes. Summing the pure powers uses Σ_η η^j=3 when 3 divides j, and zero otherwise. The result is the two displayed formulas. Dividing by x³−y³ is legitimate after checking the polynomial identity, since this monic polynomial is a nonzero divisor in the polynomial ring modulo 4.

Modulo 2, T_(q−3)=0. In the usual partial fraction numerator, the sum of the other two λ values equals the current λ, since the three λ sum to zero. The numerator therefore becomes Σ_η λ_η^q=0 by Frobenius. As a result T_q≡xy T_(q−2) mod 2 by the recurrence. Also

    T_(q−1) ≡ (x+y)^(q−1)+(x+y)T_(q−2) (mod 2).

For the last identity, in characteristic two put p=A+B and t=A+C for the three arguments of h. The standard partial-fraction numerator after substituting B=A+p,C=A+t shows h_(q−1)(A,B,C)=A·h_(q−2)(A,B,C)+(p+t)^(q−1). With z=0 one has A=x+y and p+t=B+C=A. Since every binomial coefficient at q−1 is odd, T_(q−1) has coefficients one precisely at indices j≡0 mod 3 for q≡1 or j≡2 for q≡2. This is the complement of the two residue classes filled by (x+y)T_(q−2).

## Exact valuation at side q

At side q≥4 use the binomial expansion to write

    H_(q−2) ≡ T_(q−2)+2 z^H T_(H−2) (mod 4).

Modulo 2, multiplying the first term by Δ gives disjoint off-diagonal pairs at indices j,j+1 for each supported j of T_(q−2), so the paired-residue determinant is a unit. The self-paired class consists of all the remaining q−2s indices. Its block is even. After division by two its reduction comes only from Δ z^H T_(H−2), which modulo two equals z^(H+1) T_(H−2). Each supported monomial x^j y^(H−2−j) contributes pairs (j,j+H+1) and (j+1,j+H), because z^(H+1)=(P^H+R^H)(P+R) modulo two.

If q≡1, then H≡2 and the supported j are 0 mod 3 up to H−2. The self class is 0, and the first pairs cover it exactly. The low indices run from 0 to H−2 and the high ones from H+1 to q−1, all in steps of three. If q≡2, then H≡1 and the supported j run from 1 to H−3 in steps of three. The self class is 2, and the second pairs cover it exactly. Their low indices run from 2 to H−2 and the high ones from H+1 to q−3, again in steps of three. Thus the divided block is invertible modulo two and its Pfaffian is a unit. Before division it contributes valuation (q−2s)/2. The side q=2 is K₄ and directly has count three.

## Exact valuation at side q+2

Assume q≥8 to keep the binomial positions distinct. Expanding (1+t)^(q+2)=(1+t)^q(1+t)² modulo four in the second coefficient identity gives

    H_q ≡ z^q + 2 z^(H+2)T_(H−2) + 2 z^H T_H
          + z² T_(q−2) + 2z T_(q−1) + T_q       (mod 4).

In ΔH_q, combine the two middle-length terms using T_H≡xy T_(H−2) mod 2 and PR=xy. Their sum modulo four is

    2(P^H+R^H)(P³+R³) T_(H−2).

Indeed z^(H+3)+xy z^(H+1)=(P^H+R^H)(P³+R³) over F₂. Also, z^qΔ consists modulo four of the two corner pairs (0,q+1) and (1,q), with upper entries −1 and +1 respectively, and the near pair from 2(xy)^H Δ. Finally z²Δ=P³−R³+xy Δ, and 2zΔ=2(P²+R²) modulo four.

### Self-paired class

For q≡1 this class is 1, and for q≡2 it is 0. Only z²Δ T_(q−2) and the appropriate corner pair contribute to it modulo four. The near pairs have distances one or two. The combined middle-length pairs have distances H+3 and H−3, neither a multiple of three. The chain with step three is therefore closed into a cycle by one corner pair. At q≡1 the chain extends from 1 to q, and all its upper entries are +1 modulo four because T_(q−2) has coefficients −1. Its closing upper entry is also +1. At q≡2 the chain extends from 0 to q+1, and all upper entries are −1, including the closing edge. The cycle has even length s+1≥4. Its two perfect matchings give the same Pfaffian sign when the vertices are sorted along the chain, because both are noncrossing in that order. Hence its Pfaffian is 2 modulo four and its valuation is one.

### Coupling between the other classes

Order rows by residue 0 for q≡1, or by residue 1 for q≡2, and columns by residue 2. The only odd entry is the top-right corner pair. To check this, modulo two the distance-one pieces ΔT_q and xyΔ T_(q−2) cancel, and all remaining pairs other than the corners are in the self-paired class. Eliminate this odd pivot. The correction to the remaining submatrix is a product of even entries, so is zero modulo four. Divide the remaining submatrix by two. Its diagonal occurs at column index j=i−1 for q≡1 and at j=i−2 for q≡2, where i,j are the original monomial indices.

The divided block is upper triangular modulo two. All short pairs have distance at most two. In the chosen residue classes the column indices are spaced by three, so no short pair lies below the diagonal. The pairs of distance three are in the self-paired class. The long pairs from the combined middle-length term can only appear above the diagonal in this row and column ordering. More explicitly the supported exponents l of T_(H−2) have the same residue as the chosen row class. The P^H terms have row index of residue 2 and column index of the chosen row residue, so belong to the transposed block. The R^H terms in the chosen block have j−i=H+3 or H−3, both positive. Thus no entry appears below the claimed diagonal.

For q≡2, the diagonal with j=i−2 comes from 2(P²+R²)T_(q−1). It has divided coefficient one at each position by the support formula for T_(q−1).

For q≡1, the diagonal with j=i−1 comes from the coefficient at x^j y^(q−j) in

    T_q+xy T_(q−2)+2(xy)^H ≡ (x³+y³)T_(q−3)+2(xy)^H (mod 4).

Use the partial-fraction expression for T_(q−3), with λ_a^(q−1) and q−1≡0 mod 3. The coefficient at j≡2 in (x³−y³)T_(q−3) is b_(j−1)−b_j, where b_j=binom(q−1,j). In fact the root sum selects exponent j−1≡1 from x times the first monomial and exponent j≡2 from −ay times the second. The plus version x³+y³ gives the same result modulo four since T_(q−3) is even. Dividing (1+t)^q≡1+2t^H+t^q by 1+t shows b_j≡(−1)^(j+[j≥H]) mod 4. Thus b_(j−1)−b_j is two modulo four for adjacent indices on the same side of H, and zero at j=H. The extra term 2(xy)^H supplies exactly the missing coefficient. Every divided diagonal entry is therefore one.

The coupling determinant consequently has valuation equal to its size minus one. Its size is s+1 for q≡1 and s for q≡2. Adding the self-paired Pfaffian valuation one gives (q+1−s)/2 in both cases. At q=2 and q=4 the exact boundary Pfaffian gives M_4=54 and M_6=4,320, which gives the asserted small cases.

## Verification

The checker compared the boundary formula to full signed-graph Pfaffians at every even side through 12. Direct integer boundary Pfaffians independently matched the modular pivot valuations at all even sides through 34. The modular replay verified 19 distinct family sizes through side 1,026. In addition, a separate direct computation of the mod-4 polynomial blocks verified the self-cycle and the divided triangular coupling for q=8,16,32,64,128,256,512. A separate unsigned count by recursive matching enumeration agreed at sides 2, 4, 6, 8, and 10, without using a Pfaffian or orientation.

Run the [checker](check-propp-equilateral-exact-valuations.cjs) from the repository root:

```sh
node ResearchNotes/check-propp-equilateral-exact-valuations.cjs
```

See also the [powers-of-three result](ProppEquilateralTriangleThreeDivisibility.md) and [Hardin’s binary-array interpretation](ProppHardinsBinaryArrays.md).
