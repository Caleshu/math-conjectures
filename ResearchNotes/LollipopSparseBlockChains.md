# Straightening a chain of sparse blocks on a lollipop handle

## Claim

Keep the [published one-block theorem](LollipopSparseBlockStraightening.md) and notation, except that the suffix can be any connected graph S with b new vertices meeting the rest of the graph only at y. Keep k≥80, maximum missing core degree at most k/4, d≤2s, and ℓ=a+s−1+b≤k. Require that the number of edges outside the core is at most 3k. There is no requirement that S minus y be connected. Replacing D with the same path as before and reattaching all of S at the new far end strictly increases the hitting time index.

Consequently, attach to the root of a dense k-vertex core (k≥80, at most k/4 missing neighbors per vertex) a chain of blocks glued consecutively at single cut vertices, with no other overlaps or cross edges. Each block is either an edge or a simple 2-connected graph on s≥3 vertices with at most 2s edges. A terminal rooted tree can also be attached. If there are ℓ≤k vertices outside the core, repeatedly straighten the first nonedge block, leaving the remaining suffix graph intact in each step. Each step strictly increases the index. The result has only trees outside the core, so if k/2≤ℓ≤k the [dense-core pendant-forest theorem](LollipopDenseCorePendantForest.md) applies. This excludes **arbitrarily many sparse blocks on one chain**, not arbitrary block trees or multiple attachments to the core.

## Proof of the change to the one-block lemma

Let e=|E(C)|+a, m=e+d+|E(S)|, d=|E(D)|, h=d-(s-1), and U be the core and prefix including x. The old estimates e≥k²/3 and m≤5e/4 still hold since m−e≤3k. The bound 6k on core directed times holds via the same commute inequality: 2m(5/k)≤5(k−1)+30≤6k. Outward crossing of a prefix bridge still wins by more than 6k: the outward starting shore contains the core and the inward starting shore has at most 3k edges. All comparisons on U and within or adjoining D continue unchanged. For example, the per-v lower bound between v∈U excluding x and the other block vertices is (s−1)(e−6k); the aggregate core-pair loss is at most 5h(k−1).

Here are the only changes for S. Write p=|E(S)|≤3k, let w∈S excluding y, and put R_w=R_S(y,w), T_w=H_G(y,w). Eliminate the whole upstream graph from the first-step equations in S. For a target other than y this adds forcing 2(m−p) at y. For target y the hitting times in S do not change. Thus
- H_G(w,y)=H_S(w,y)≤2p R_w by the commute identity.
- T_w=H_S(y,w)+2(m−p)R_w≥H_G(w,y), since m−p≥e≥p.
- For the modified graph, the forward time from the new suffix root to w is T_w−2h R_w. Also 0≤R_w≤dist_S(y,w)≤b.

For pairs from D to w, apply both directions through y in the old graph, using T_w as an upper bound for the suffix part in either direction. The argument in the published note gives the same summed lower bound B−2hsR_w in place of B−2hsj, with B=(s−1)s(e−m/2). Since R_w≤k, this remains positive for k≥80. For pairs between v∈U excluding x and w, the lower bound in the published note uses −2hR_w in place of −2hj and is still at least e.

For an unordered pair i,j both in S excluding y, the loss of the directed time H(i,j) is exactly 2h times the entry at i,y of the Green matrix grounded at j in S. This entry is at most the diagonal at i by symmetry and the voltage maximum principle, so it is at most R_S(i,j). The same applies to the opposite direction. Consequently the loss of all the within-suffix pair scores is at most 2h sum R_S(i,j), over those pairs. This sum is no more than the sum of all pairwise distances in a spanning tree of S, which is at most ((b+1)^3−(b+1))/6. For the last inequality, delete one leaf and induct: in a tree on N vertices the sorted distances of the other vertices from any root are bounded respectively by 1,…,N−1. In particular the within-suffix loss is at most hb(b+1)(b+2)/3.

The at least (|U|−1)be gain between U excluding x and the suffix covers this loss. Indeed h(b+1)(b+2)≤(k−1)k²≤3(|U|−1)e: if b≤k−3, use h≤s+1≤k+1 and (k+1)(k−2)(k−1)<(k−1)k²; if b=k−2 then a=0,s=3,h≤4 and 4(k−1)k≤(k−1)k². When b=0 there is no suffix loss. Including the core losses gives the same strictly positive final bound (|U|−1)(s−1)(e−6k)−5h(k−1). The rest of the published proof is unchanged.

For the chain corollary, each original edge block contributes one edge per new vertex and each s-vertex nonedge block contributes at most 2s≤3(s−1) edges; the tail tree also contributes one per new vertex. The total outside edge count is at most 3ℓ≤3k and decreases under replacement. The first remaining nonedge block is preceded by a pure path. Distinct entry and exit vertices can be used in a genuine chain; the single-step lemma also permits y=x because it only uses the single-vertex attachment.

## Verification and context

A separate direct numerical audit covered 24 direct Laplacian checks with k=80 or 90 and cyclic and branched (also empty) suffixes, including the directional root comparison and the within-suffix pair bound. Numerical checks are not the proof. No Lean verification or priority claim.

[AFTD's independent structural result](https://rainwangphy.github.io/aftd-platform/blog/2026-12-05-op-2435/#5-discussion) says a near-maximizer has a long geodesic with only O(√n) nonbridge positions and a dense core near one end. It does not force exact chain adjacency or the sparse-block hypotheses. [Lluis Eriksson's corrected AIRR preprint, Theorem 3.4](https://airr.science/papers/ARR-2026-05T59Z1S1H880ATK/versions/v2/) also reports asymptotic three-layer near-clique concentration and many actual bridges, but not exact finite lollipop optimality. Its displayed Lean scope concerns arithmetic checks rather than necessarily the entire graph-theoretic stability chain. Neither preprint gives the missing exact structural reduction.
