# Propp's Problem 30 is complete

Let T_n have vertices (x,y) with 0≤y≤x<n, all unit horizontal and vertical edges, and edges of increments (±1,±1) between vertices with even x+y. This is the diagram in Propp's Figure 14 and the coordinate description of A071105. Write M(G) for the number of perfect matchings. For every positive admissible n, the exact exponent v₂(M(T_n)) is n/4 at n≡0 mod 4, and zero at n≡3 mod 4. In both cases 3 divides M(T_n). The remaining positive n have odd vertex count and zero matchings. In his September 2026 preprint, Aidan Dunkelberg proved the n≡3 case, divisibility by 3, and the factor 2^(n/4) when n≡0, leaving exactness in the last case. The proof below supplies that missing case. [Propp Problem 30](https://library.slmath.org/books/Book38/files/propp.pdf#page=31) · [Dunkelberg §2, including equation (1) and Remark 1](https://arxiv.org/html/2609.38493v1#S2) · [OEIS A071105](https://oeis.org/A071105)

## Reflection and binary adjacency

Take n=4m and q=2m. The reflection is (x,y) ↦ (n−1−y,n−1−x), with axis x+y=n−1. Write L for the vertices on the side x+y<n−1 and identify the other side with their reflected copies. The q axis vertices are indexed by k=0,…,q−1, in increasing x starting at x=q. The induced graph on the axis has no edges. The only edges crossing the axis without touching it join a vertex at x+y=n−2 to its reflection. Indeed such an edge must be the diagonal of increment (1,1), and it crosses exactly in this layer.

Use Dunkelberg's equation (1), M(T_n)=2^m M(R), where R is the graph obtained by retaining only the L-side edges at every other axis vertex in the alternating family from the reflection lemma. The other axis vertices retain both sides. It suffices to show the ordinary adjacency of R over F₂ is nonsingular. For any simple graph, expanding its binary adjacency determinant pairs off terms indexed by permutations with a cycle of length at least three. Choose the cycle containing the smallest vertex that lies in such a cycle and reverse it. The surviving terms are exactly the perfect matchings, so the determinant is M(R) modulo two.

Let P be the adjacency inside L, let D be 1 on the diagonal for vertices with x+y=n−2 and 0 elsewhere, and let A,B be the column matrices of incidences from L to the two alternating families on the axis. Assume A is the family restricted to L. In the order L, reflected L, A-family axis, B-family axis, the binary equations for a kernel vector (u,v,a,b) are

    P u + D v + A a + B b = 0
    D u + P v       + B b = 0
    Aᵀ u                   = 0
    Bᵀ(u+v)                = 0.

Setting s=u+v, the summed first two rows and the last row become (P+D)s+Aa=0 and Bᵀs=0. Thus if the square matrix K=[[P+D,A],[Bᵀ,0]] is invertible, then s=a=0. The remaining equations are Kᵀ(v,b)=0 and hence v=b=0. Interchanging the two alternating families transposes K, so it is enough to prove invertibility when A is the family of even axis indices in our ordering. This also covers the original paper's choice of starting end.

## Compress the equations to the last row of L

Write even-sum vertices in L as (u,v)=((x+y)/2,(x−y)/2), with 0≤v≤u<q. Their mutual edges are the unit horizontal and vertical edges in these coordinates. An odd-sum vertex has coordinates (u+1/2,v+1/2), where 0≤v≤u<q−1. These odd-sum vertices have no mutual edges. Let C be the incidence matrix from the even-sum vertices to the odd-sum vertices. A binary function f on the even vertices lies in ker C exactly when

    f(u,v)+f(u,v+1)+f(u+1,v)+f(u+1,v+1)=0,

where f(u,u+1)=0. By summing these equations from v to u, one gets f(u,v)=f(u+1,v)+f(u+1,u+1). Therefore, writing c_j=f(q−1,j) and c_q=0, one has f(u,v)=c_v+c_(u+1). The bottom row c can be chosen arbitrarily. In particular C has full row rank, since the even-minus-odd vertex count is q.

For a vector (s,a) in ker K, split s as (f,h) on the even and odd vertices. The odd rows give Cf=0. Project the even rows onto ker C, which kills Cᵀh. The remaining equations are

    M c + A₀ a = 0,   B₀ᵀ c = 0,

where A₀ and B₀ are the bottom-row axis incidence columns and M is the even-vertex adjacency, with D added, pulled back through f(u,v)=c_v+c_(u+1). As k increases, an axis vertex meets the two bottom-row entries k,k+1, with the second absent at k=q−1. In terms of the coordinate vectors e_k, the A₀ columns are e_(2i)+e_(2i+1) and the B₀ columns are e_(2i+1)+e_(2i+2), for i=0,…,m−1 and e_q=0.

## The bottom-row matrix

The binary matrix M is I plus the adjacency of the path on indices 1,…,q−1 and the star from 0 to indices 2,…,q−1. Here is the calculation. Write a∧b for abᵀ+baᵀ in characteristic two. Let p_u=e_0+…+e_u. Each even-vertex edge contributes the wedge of the two row-coordinate vectors e_v+e_(u+1).

For edges within row u, expand the sum over v<u. It equals the row's sum of e_v∧e_(v+1) plus (e_0+e_u)∧e_(u+1). Over all u, the first contribution gives coefficient q−1−j on e_j∧e_(j+1), hence 1+j modulo two. For edges from row u to u+1, sum over v≤u. It gives p_u∧(e_(u+1)+e_(u+2)) plus (u+1)e_(u+1)∧e_(u+2). Summing the first term over u=0,…,q−2 telescopes to one copy of each adjacent wedge. The second term adds coefficient j to the adjacent wedge with lower index j≥1. Thus all adjacent terms from these two sources cancel the first within-row contribution. The remaining (e_0+e_u)∧e_(u+1), summed over 1≤u≤q−2, gives precisely the path and star. Finally D pulls back to I because f(q−1,v)=c_v.

The constraint B₀ᵀc=0 says c_(2j−1)=c_(2j) for 1≤j<m and c_(q−1)=0. Put t_0=c_0, t_j=c_(2j−1)=c_(2j) for 1≤j<m, and t_m=0. Since the A₀ columns have disjoint supports of size two, applying A₀ᵀ to M c + A₀ a=0 gives A₀ᵀ M c=0. The i-th entry of this product is t_i+t_(i+1). For i=0 the two rows give c_0+c_1+c_2+Σ_(j≥2)c_j, with c_2 zero if out of range, and the paired values simplify this to t_0+t_1. For i≥1 the two star entries cancel, as do the coordinates c_(2i), c_(2i+1), leaving c_(2i−1)+c_(2i+2)=t_i+t_(i+1). Thus t=0 by back substitution. It follows that f=0 and then a=0 because A₀ has independent columns. The unreduced equations now give Cᵀh=0, so full row rank of C gives h=0. This proves that K, and hence the binary adjacency of R, are invertible.

Consequently M(R) is odd and v₂(M(T_(4m)))=m. Together with Dunkelberg's other cases, this resolves Propp Problem 30 in full.

## Checks

The standalone checker counts the matchings exactly at n=3,4,7,8,11,12 and matches all six published values. It checks 28 reflection reductions across both alternating conventions and all side selections at n=4,8,12. It checks adjacency nullity zero for both conventions at each positive multiple of four through n=64. It also compares the computed bottom-row matrix and its bidiagonal projection to the formulas for 32 even dimensions from q=2 to q=64. The all-size conclusion is the proof above. Publication priority has not been established. Run `node ResearchNotes/check-propp-right-triangle-valuation.cjs` from the repository root.
