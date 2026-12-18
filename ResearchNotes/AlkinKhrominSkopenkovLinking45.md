# Alkin–Khromin–Skopenkov spatial linking conjecture (4.5)

**Result.** Every embedding of a sufficiently large complete graph contains three disjoint triangles whose pairwise linking numbers are all even. The final section improves the bound to R₄(9;8) and gives an arbitrary number of disjoint triangles with the same parity condition.

[Alkin–Khromin–Skopenkov Conjecture 4.5](https://arxiv.org/html/2608.15860v1#S4) asks whether every graph admits a spatial embedding in which the three pairwise linking numbers of any three disjoint triangles have gcd 1. In fact, let N=R₆(9;1024), the Ramsey number for six-element subsets with 1024 colors. In any embedding of K_N some three disjoint triangles have all pairwise linking numbers even, so their gcd is not 1 (it is zero if all three vanish).

Order the vertices. Index the ten partitions of an increasing six-set into complementary triples by their binary words: write 0 for the triple containing its least vertex and 1 for the other. Color each six-set by the vector of the ten corresponding linking parities. A homogeneous ordered nine-set exists by Ramsey’s theorem. Write b(w) for its bit at word w. Conway–Gordon–Sachs gives Σ_w b(w)=1 mod 2 on every six-set.

Assume the nine-set has no three disjoint triangles with all three pairwise linkings even. The following words assign its vertices to A,B,C. Restrict each merger to any two letters and replace the letter first appearing by 0 and the other by 1. All three restrictions give the indicated binary word; therefore that word’s bit must be one.

| Binary word | Merger |
|---|---|
| 000111 | AAABBBCCC |
| 001101 | AABBCCABC |
| 001110 | AABBCCCBA |
| 010011 | ABCAABBCC |
| 010101 | ABCABCABC |
| 010110 | ABCABCCBA |
| 011001 | ABCCBAABC |
| 011010 | ABCCBACBA |
| 011100 | ABCCCBBAA |

The odd sum of the ten bits forces the remaining bit b(001011)=0. Now take seven vertices in order and let T={1,2,4}, X={3,5,6,7}. The four triangular cycles on X sum to zero as a mod-2 chain, since each edge occurs twice. Linking modulo two with T is a homomorphism on homology in the complement of T, so the sum of their four linkings with T is zero. In the order that a vertex 3,5,6,7 is omitted from X, the merged patterns are 000111,001011,001011,001011. Their sum is 1 mod 2, a contradiction. Orientation choices do not affect the argument.

## Stronger bound by coloring four-sets

For every integer r≥2, let N=R₄(3r;8), the eight-color Ramsey number for four-element subsets. Every tame embedding of K_N contains r disjoint triangles with all pairwise linking numbers even, and also r disjoint triangles with all pairwise linking numbers odd. The two families need not be disjoint from each other. In particular, the even triple in the conjecture follows with the bound R₄(9;8).

The odd-family existence was previously proved by [Jan Kyncl](https://mathoverflow.net/questions/465865/do-triple-linked-graphs-exist) for a complete tripartite host. We use his moment-curve lemma. [Earlier even-linking results for longer cycles](https://msp.org/agt/2005/5-4/agt-v5-n4-p06-s.pdf), notably Theorem 3.2, do not require the cycles to be triangles. Conversely, the even conclusion here does not require the triangle link to be nonsplit or the even linking numbers to be nonzero.

Place the vertices of a straight-edge reference embedding on the three-dimensional moment curve in their given order. By Kyncl's lemma, its only odd partition into complementary triangles on any six vertices is the alternating word 010101. To compare the reference to a given embedding, first align the vertices by ambient isotopy and work with piecewise-linear representatives. Homotope the edges relative to the fixed vertices in general position. Only isolated transverse interior crossings between disjoint edges matter: each toggles the mod-two linking number of precisely those disjoint triangle pairs that contain the two edges in different triangles. Self-crossings and crossings of adjacent edges do not affect the linking parity of a pair of disjoint triangles.

Color each increasing four-set by the three mod-two crossing-change counts for its disjoint edge pairs 12|34, 13|24 and 14|23. Take a homogeneous ordered 3r-set. For two disjoint triangles, a four-set contributes only when it meets each triangle twice. For their binary merger word, the two-plus-two subsequences 0011 and 1100 use the first edge pairing, 0101 and 1010 the second, and 0110 and 1001 the third. The exact counts (choose two positions of each color) are:

| Merger word | 12·34 | 13·24 | 14·23 |
|---|---:|---:|---:|
| 000111 | 9 | 0 | 0 |
| 001011 | 5 | 4 | 0 |
| 001101 | 3 | 4 | 2 |
| 001110 | 3 | 0 | 6 |
| 010011 | 3 | 4 | 2 |
| 010101 | 1 | 6 | 2 |
| 010110 | 1 | 4 | 4 |
| 011001 | 1 | 4 | 4 |
| 011010 | 1 | 4 | 4 |
| 011100 | 3 | 0 | 6 |

In each row the counts have parity (1,0,0). Thus the reference linking parity of every pair is shifted by the same bit b, the first bit of the homogeneous color. Partitioning the ordered 3r vertices into consecutive triples yields r triangles with every pair of type 000111, hence all linking parities b. Using triples with indices {i,r+i,2r+i} instead, for i=1,…,r, gives type 010101 for every pair, hence all parities 1−b. One family is all even and the other all odd. If mutually disjoint families are desired, take N=R₄(6r;8) and use separate blocks of 3r vertices.

This note makes no priority claim and has not been formalized in Lean.
