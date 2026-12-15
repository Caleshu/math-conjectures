# Graffiti.pc #354 fails for trees with two centers

[Graffiti.pc #354](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether $\gamma_t(T)\ge |C|k/2$ for a tree of order greater than two, where $C$ is the set of centers and $k$ is the number of components of $T[N(D_2)]$. Here $D_2$ consists of the degree-two vertices and $N(D_2)$ is the union of their **open** neighborhoods, not their closed neighborhood.

**Construction.** For any $r\ge3$, join two hubs $a,b$ and add one leaf adjacent to $b$. Attach $r-1$ branch vertices to $a$ and one to $b$. To each branch vertex $t$, attach two disjoint copies of a length-four arm $t-s-y-z-u$, plus a leaf $\ell$ adjacent to each $y$. The tree has $11r+3$ vertices. All arms end at equal depth from their hubs, so the diameter is 11, realized by endpoints on opposite hubs, and the centers are $a,b$.

The degree-two vertices are exactly the $s,z$ positions. Their open neighborhood consists of the $r$ branch vertices and the $2r$ positions of each of $y,u$. They are pairwise nonadjacent, so $k=5r$.

The leaves $u$ and $\ell$ force the $4r$ vertices at positions $z,y$ into every total dominating set. The leaf at $b$ forces $b$, which is not adjacent to any already forced arm vertex and therefore requires one additional vertex. Taking both hubs and all the forced arm vertices does totally dominate the tree. Thus $\gamma_t(T)=4r+2<5r=|C|k/2$. The case $r=3$ has 36 vertices, with domination number 14 against a proposed lower bound of 15. The difference $r-2$ grows without bound.

Claude Opus found the 36-vertex construction in Andrew Caleshu's research project on December 15, 2026; the project independently reviewed the proof and extended it to the family above. No claim of priority is made.
