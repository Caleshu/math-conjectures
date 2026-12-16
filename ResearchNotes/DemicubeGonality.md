# Exact gonality of the five-, six-, and seven-dimensional demicubes

The 5-, 6-, and 7-dimensional demicube graphs have divisorial gonality **14, 28, and 56**, respectively. These exact values also hold for the corresponding metric graphs for **every** choice of positive edge lengths. The first two proofs require no computation; the third uses a small exhaustive check over 32 candidates. No priority claim is made.

Here the demicube graph has the even-weight binary words of length n as vertices, adjacent at Hamming distance two. These are not the ordinary hypercube graphs.

## General ingredients

Write N=2^(n−1) for the number of vertices and d=n(n−1)/2 for the degree. Translating by an even word and permuting coordinates act transitively on vertices and edges. The binary characters on the even-weight subgroup diagonalize adjacency. A character indexed by a set of size j has eigenvalue d−2j(n−j), because exactly j(n−j) of the two-bit flips change its sign. A set and its complement give the same character; the constant character is the only one with eigenvalue d. Thus the Laplacian gap is 2(n−1). A vertex set of size s has boundary at least 2(n−1)s(N−s)/N by applying this gap to its centered indicator. Also its boundary is at least ds−s(s−1) by the complete-graph bound on internal edges.

An independent set is a binary code of minimum distance four. For m words, summing distances of unordered pairs gives at least 4·m(m−1)/2 and at most n·m²/4, because a coordinate splits the words into groups of sizes a and m−a and contributes a(m−a). Hence m≤8/(8−n) for n<8. This bound rounded down is attained for each of the three dimensions: for n=5 use the zero word and any weight-four word; for n=6 use 000000, 001111, 110011, 111100; for n=7 use the eight words obtained by evaluating the linear functionals on the seven nonzero vectors in the binary three-dimensional vector space. Any nonzero such functional takes value one at exactly four of the seven vectors.

By [Echavarria et al., Lemmas 2.15–2.16](https://arxiv.org/pdf/2103.15253#page=9), for the simple canonical model the scramble number is a lower bound for metric gonality, and N minus the independence number is an upper bound. The same bounds hold discretely by [Harp et al.](https://arxiv.org/abs/2006.01020) and the vertex-cover chip placement: put one chip outside the independent set, and fire the complement of an unchipped target once.

## Dimensions five and six

Take the edges as eggs. The hitting number is the minimum vertex cover, 14 and 28 respectively. For an egg cut, the smaller side has size s≥2. In dimension five the elementary boundary estimate at s=2 is 18, and the spectral estimate is at least 8·3·13/16 for s≥3. In dimension six the elementary estimate gives at least 28 at s=2 and s=3, and the spectral estimate is at least 10·4·28/32 for s≥4. Here and below the spectral estimate is increasing up to N/2. Therefore both egg-cut numbers are at least the corresponding hitting numbers, proving the claims.

## Dimension seven

Use all connected three-vertex sets as eggs. A set that contains no egg induces maximum degree at most one. At most eight independent vertices are possible by the distance bound above. If an egg-free set of size nine contains an edge, translate and permute coordinates to make that edge 0000000–0000011. Every other vertex must be at distance at least four from both endpoints: touching either would produce a connected triple. This leaves 32 candidate words.

The [standalone checker](PolytopeGonality/check_seven_demicube.cjs) exhausts choices of seven of these words in increasing order, rejecting a choice as soon as it creates a vertex of induced degree at least two. It returns no extension (24,024 recursive calls). Since an independent set of size eight exists, the maximum size of an egg-free set is eight, and the hitting number is 56.

In an egg cut the smaller side has size s≥3. At 3≤s≤5 the elementary bound 21s−s(s−1) is at least 57. At s≥6 the spectral estimate is at least 12·6·58/64 >56. This completes the scramble bound and gives gonality 56 both discretely and for every positive metric length assignment.
