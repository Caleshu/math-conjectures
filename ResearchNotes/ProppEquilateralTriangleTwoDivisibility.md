# Powers of two in the equilateral-triangle matching counts

Let E_n be the augmented equilateral triangular lattice in Figure 15 of Propp’s 1999 survey. Its bottom row contains n exterior vertices, and the graph has n² total vertices. Let M_n be its number of perfect matchings. For odd n, M_n=0. At n=2, M_2=3. For every even n≥4, M_n is even.

There are explicit unbounded powers of two dividing the matching counts in two families. Let q=2^r, r≥1, and put s=(q−1)/3 for even r and s=(q+1)/3 for odd r. Then

    2^((q−2s)/2) divides M_q,
    2^((q+1−s)/2) divides M_(q+2).

In fact q−2s and q+1−s are the exact nullities over F₂ of the ordinary adjacency matrices in the respective families. They imply lower bounds for the 2-adic valuations of the counts. For example M_6=4320 has valuation 5, whereas this bound at n=6 is 2. At side 1026 the exact nullity is 684, so 2^342 divides the matching count.

Propp’s Problem 31 concerns divisibility by 3. The published proof by Hwang, Sheikh and Hartke gives 3^(n/2) for all even n and one more factor when n≡1 mod 3 in the notation here. Their n counts rows of triangles and is one less than the bottom-row vertex count. Propp’s later survey credits an earlier unpublished solution by Doug Lepro. Dunkelberg gave a separate proof of the general 3^(n/2) bound. The statements above concern Propp’s adjacent observation about possible powers of 2. The scoped literature check did not establish priority for them. [1999 survey, Problem 31 and Figure 15](https://library.slmath.org/books/Book38/files/propp.pdf#page=32) · [Propp’s later survey and history](https://faculty.uml.edu/jpropp/eom.pdf#page=43) · [Hwang, Sheikh and Hartke, Theorems 1–2](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1n10) · [Dunkelberg, Theorem 3.2](https://arxiv.org/html/2609.38493v1#S3)

## From the graph to a Pascal triangle

The exterior vertices are triples v=(a,b,c) of nonnegative integers summing to n−1. For each triple u of sum n−2, the three corners u+e_1,u+e_2,u+e_3 and a new center form a K₄. These blocks share exterior vertices and each edge belongs to just one block. Write B for the exterior-by-center 0/1 incidence matrix. A vertex v belongs to as many blocks as it has positive coordinates. Over F₂ set D_vv to this number modulo two. The ordinary adjacency matrix is

    A_n = [ B Bᵀ + D   B ]
          [ Bᵀ          0 ].

The equation Bᵀx=0 says the three exterior values in every block sum to zero. In rows counted up from the bottom, each value is the sum of the adjacent two below. Every bottom row extends uniquely and the extension also works for arbitrary prescribed right-hand sides of Bᵀx=b. Thus B has full column rank. Write W=ker Bᵀ, of dimension n. If Bᵀx=0, the remaining kernel equation for A_n is Dx+By=0. It has a unique y precisely when Dx belongs to the image of B. That image is W⊥ under the ordinary dot product. Consequently nullity(A_n) equals the nullity of the n-dimensional form G given by xᵀDx′ on W.

For n≥3 take x to be one on the noncorner boundary vertices and zero elsewhere. In a cell with one or two zero coordinates in its defining triple u, exactly two of its corners receive one. If no coordinate of u is zero then no corner receives one. A cell with three zero coordinates occurs only at n=2. Thus x is a nonzero vector in W. Its support has D_vv=0, so it belongs to the radical of G. When n is even the adjacency matrix is alternating and has even rank, so its positive nullity is at least two.

For even n a perfect matching exists. Match each inserted center to the top corner of its triangle, and pair the remaining bottom row along its horizontal edges. Choose a planar Pfaffian orientation. Its integral skew adjacency K reduces to A_n modulo two and has determinant M_n². If A_n has nullity ν, row operations over F₂ lifting to integral row swaps and row additions make at least ν rows of K even. Hence 2^ν divides M_n². In particular 2^(ν/2) divides M_n. The n=2 graph is just one K₄. [Kasteleyn’s theorem, as stated by Kuperberg](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_9/PDF/v9i1r29.pdf#page=5)

## The common polynomial calculation

Represent a vector in W by a linear functional on the homogeneous polynomials of degree n−1 in X,Y over F₂. The value at (a,b,c) is the functional applied to X^a Y^b (X+Y)^c. This gives the relation at each cell and the monomials on c=0 give arbitrary bottom values. For a second copy U,V put A=XU, B=YV, C=(X+Y)(U+V), using these letters only for the polynomial calculation. The coefficient matrix of h_d(A,B,C), where h_d is the complete homogeneous symmetric polynomial, is the Gram matrix for the sum over the whole exterior triangle of degree d. Because D weights just the corners and the strict interior, the coefficient matrix representing G is

    h_(n−1)(A,B,C) + h_(n−1)(A,B) + h_(n−1)(A,C) + h_(n−1)(B,C).

Indeed the extra summands remove each noncorner boundary vertex and count each corner twice, which has no net effect.

Now put p=A+B and t=A+C. The identity

    h_d(A,B,C) =
      [A^(d+2)(B+C)+B^(d+2)(C+A)+C^(d+2)(A+B)]
      / [(A+B)(B+C)(C+A)]

follows by partial fractions of the generating function for h_d. It is a polynomial identity after clearing denominators. At d=q−2, Frobenius gives

    h_(q−2)(A,B,C) = (p^(q−1)+t^(q−1))/(p+t) = h_(q−2)(p,t).

At d=q−1, the same expansion gives

    h_(q−1)(A,B,C) = A h_(q−2)(p,t) + (p+t)^(q−1).

Indeed when substituting B=A+p, C=A+t into the numerator, the terms A^q pt cancel. The surviving terms after division are A(p^(q−1)+t^(q−1))/(p+t) and (p^q+t^q)/(p+t).

Over F₄ let ω²+ω+1=0. Make the same invertible change in each pair of polynomial variables,

    X=a+b,  Y=ωa+ω²b,
    U=a′+b′, V=ωa′+ω²b′.

Then p=u+v and t=ωu+ω²v for u=ωaa′ and v=ω²bb′. The coefficient c_j of u^j v^(q−2−j) in h_(q−2)(p,t) equals one when j≡1 mod 3 for even r, or when j≡0 mod 3 for odd r. All other coefficients are zero. To verify this, multiply by ω²u+ωv. The numerator has coefficient 1+ω^(2(q−1)−j) at u^j v^(q−1−j), since q−1 has all binary digits equal to one. With c_(−1)=c_(q−1)=0 the relation is ω c_j+ω² c_(j−1)=1+ω^(2(q−1)−j). Substitution checks the stated pattern in all three residue classes, including the two boundary conditions. On its support ω^(j+2(q−2−j))=1, so the coefficient matrix of h_(q−2)(p,t) is diagonal with s ones in the new degree-(q−2) monomial basis. The extension from F₂ to F₄ preserves rank.

## Side length q

For n=q one has h_(q−1)(A,B)=(A+B)^(q−1) and the two analogous identities. In the expression for G the (p+t)^(q−1) terms cancel. The remaining polynomial is

    (A+p+t) h_(q−2)(p,t) = (XV+YU) h_(q−2)(p,t).

Now XV+YU=ab′+ba′. Its product with the diagonal polynomial places a symmetric off-diagonal pair in positions j,j+1 for each supported j. Such pairs are disjoint because the support spacing is three. Thus rank(G)=2s and nullity(A_n)=q−2s.

## Side length q+2

For any even n≥4, write x_0,…,x_(n−1) for the bottom row, and choose x_0, x_(n−1), x_1 and y_i=x_i+x_(i+1) for i=1,…,n−3 as new independent coordinates. The strict interior is the entire Pascal triangle generated by bottom row y. The top corner can be written x_0+x_(n−1)+ℓ(y), with ℓ(y)=Σ_(i=1)^(n−3) (1+binom(n−2,i)) y_i mod 2. To see this, expand the top as Σ_j binom(n−1,j)x_j, then write each interior bottom value as x_1 plus the appropriate prefix of y. The coefficient of x_1 vanishes because the sum of the interior coefficients is even. Summing through i in Pascal’s identity gives Σ_(j=0)^i binom(n−1,j)≡binom(n−2,i), and the omitted endpoint contributes one.

The two bottom corner coordinates in G give the invertible block [[0,1],[1,0]]. Their coupling to y is the same row ℓ for both, so eliminating this block leaves the y form unchanged. The independent x_1 coordinate contributes zero. The y form is the sum over the entire smaller Pascal triangle plus the rank-one term ℓℓᵀ from the top corner.

For n=q+2, every coefficient binom(q,i) for i=1,…,q−1 vanishes mod 2, so ℓ is the all-ones coefficient vector in the original basis. The smaller triangle has bottom length q−1 and homogeneous degree q−2. Its form is the diagonal matrix of s ones calculated above. The polynomial representing ℓ is h_(q−2)(X,Y)=(X^(q−1)+Y^(q−1))/(X+Y). Under the same change X=a+b, Y=ωa+ω²b, its coefficient pattern is exactly c_j, by the calculation for p,t with u,v replaced by a,b. The rank-one addition therefore changes the supported block from I_s to I_s+J_s. Since s is odd, the latter has kernel the span of the all-ones vector and rank s−1. Including the two corner coordinates gives rank(G)=s+1 and nullity(A_n)=q+1−s.

## Verification

The exact checker builds the original graph independently of the Pascal form, compares their full nullities at the 15 even sizes from 2 through 30, and checks both closed formulas at r=1,…,10, covering 20 family cases up through side 1,026. It also directly enumerates the matching counts 3, 54 and 4,320 at sizes 2, 4 and 6. Run `node ResearchNotes/check-propp-equilateral-triangle-two-divisibility.cjs` from the repository root.

See [exact valuations in these two families](ProppEquilateralTriangleExactValuations.md), with a single exception to the lower-bound value at side six.
