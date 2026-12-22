# Graffiti.pc Conjecture 382d

**Result.** A 21-vertex graph has 2-domination number 11 against a proposed upper bound of 10.5.

[Conjecture 382d](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) bounds the 2-domination number by diam(G)(α+|X|)/2 where X is the set of vertices maximizing the independence number of their open neighborhoods.

Take k≥5 disjoint copies of K₄, designate one port in each, make the ports a clique, and attach one leaf to the first port. The diameter is three, with equality between nonports of distinct copies. The independence number is k+1, attained by taking the leaf and one nonport in each copy.

The neighborhood of the first port induces three disjoint cliques: the other ports, its own nonports, and the leaf. Its local independence number is three. Other ports have local independence two; each nonport and the leaf have local independence one. Consequently |X|=1.

The leaf must belong to any 2-dominating set; so must at least two vertices of each copy, since an unchosen nonport has no neighbors outside its copy. The leaf together with a port and nonport from each copy is a 2-dominating set. The minimum is exactly 2k+1, exceeding 3(k+2)/2 for k≥5. With k=5, the order is 21 and the two sides are 11 and 10.5.

This note makes no priority claim and has not been formalized in Lean.

**Prior work and scope:** Earlier counterexamples predate this work; this construction is an independent verification, not a new disproof. The earlier reported witness has 10 vertices. [Written on the Wall II, current catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/). Exact citations to individual earlier submissions remain to be verified.
