# No universal finite cutoff for fixed-overlap pattern packings

[Blitvić–Kammoun–Steingrímsson, §7 item 8](https://arxiv.org/html/2610.29846v1#S7) ask whether matching the first five packing counts forces equality of every term. The answer is no, and the first disagreement can occur arbitrarily late even if each pair has the same pattern length and overlap and shift three. This does not rule out a cutoff depending on the pattern length. It does not concern the separate maximum-packing conjecture.

For integers n,h with 1≤h≤n−2, define a permutation P(n,h) of length 3n on n ordered triples of positions (Aᵢ,Bᵢ,Cᵢ). Its values are the ranks in the following total order: each type is an increasing chain; every A precedes all B and C; and Bₖ precedes Cᵢ exactly when k≤i+h. Shifting all subscripts by one preserves every comparison. Thus the prefix and suffix of length 3n−3 are isomorphic and that overlap is admissible.

For j prescribed windows with shift three, put r=j−1 and N=n+r. The poset on N triples is the union of the comparisons from every consecutive n-row window. Its linear extensions count the words in question, without ruling out other copies.

**Comparisons within the upper chain.** The B and C types are each forced increasing because consecutive rows share a window. The full comparison Bₖ<Cᵢ if and only if k≤i+h is forced: when k≤i+h, compare Cᵢ directly with B at row min(N,i+h) and use the B chain; otherwise compare directly with B at row i+h+1. All required direct comparisons have row-index difference at most n−1. Thus the B and C elements form one forced chain.

**Interleaving with the A chain.** In the window beginning at row s, the largest A is A_(s+n−1), and the smallest B or C is Bₛ. All lower-to-upper comparisons in that window are equivalent to A_(s+n−1)<Bₛ. In particular the first n A elements must start the linear extension. For t=1,…,r, let xₜ count the upper-chain elements before A_(n+t). Then x is nonnegative and weakly increasing. Its bound, the number of upper-chain elements strictly before B_(t+1), is t+max(0,t−h): exactly t B elements and max(0,t−h) C elements. Conversely these conditions specify exactly one interleaving of the two chains.

For r≤h the bounds are xₜ≤t, giving Catalan number Cat_(r+1). In the lattice-path bijection xₜ is the vertical coordinate just before the (t+1)st east step, and the path stays weakly below the diagonal.

For a concrete counterexample take n=7 and h=4,5. The patterns are

- 1,8,13, 2,9,15, 3,10,17, 4,11,18, 5,12,19, 6,14,20, 7,16,21;
- 1,8,14, 2,9,16, 3,10,17, 4,11,18, 5,12,19, 6,13,20, 7,15,21.

Both have overlap 18 and counts 1,2,5,14,42 for one through five windows. At the sixth, the h=5 pattern still counts Cat₆=132. The h=4 pattern has the same constraints except that x₅=6 is also allowed, adding Cat₅=42 and yielding 174.

More generally, for L≥2 set n=L+2 and compare h=L−1 and h=L. For one through L windows both counts equal the corresponding Catalan numbers. At L+1 windows, the former admits exactly Cat_L extra interleavings, by raising the last bound from L to L+1. Hence no universal finite number of initial terms suffices.

Independently checked the two concrete count vectors by taking the comparisons directly from the stated pattern windows and using an exact three-chain prefix dynamic program, without imposing the derived interleaving bounds. This grant-funded Astra attempt cost about $0.18 at standard rates; the argument was independently checked before publication. No literature-priority or Lean claim.
