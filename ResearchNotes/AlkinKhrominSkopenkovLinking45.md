# Alkin–Khromin–Skopenkov spatial linking conjecture (4.5)

**Result.** Every embedding of a sufficiently large complete graph contains three disjoint triangles whose pairwise linking numbers are all even.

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

This note makes no priority claim and has not been formalized in Lean.
