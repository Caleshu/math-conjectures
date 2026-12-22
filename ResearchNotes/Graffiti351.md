# Graffiti.pc Conjecture 351

**Result.** A 44-vertex tree has total domination number 20 against the claimed lower bound 21.

[Conjecture 351](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asserts that the total domination number of any tree of order greater than two is at least the sum of the component counts of the induced subgraphs on (i) supports and leaves and (ii) the closed neighborhood of all degree-two vertices. A support is a neighbor of a leaf. A total dominating set must give every vertex, even a member of the set, a neighbor in the set.

Start with a vertex w and attach its neighbor z with two private leaves. For each i=1,2 attach a path w–sᵢ–dᵢ–yᵢ, add one private leaf to sᵢ, and attach two disjoint gadgets to yᵢ. Each gadget consists of edges yᵢ–a, a–h, h–b, h–c, one private leaf at each of a,b, and two private leaves at c. All unnamed vertices are distinct. This is a tree of order 1+3+2·4+4·8=44.

The supports are z, both sᵢ, and a,b,c in each gadget: 15 pairwise nonadjacent vertices. Each supports only its own leaves in the support-and-leaf subgraph, giving 15 components. The degree-two vertices are d₁,d₂ and the four gadget vertices b. Their closed neighborhoods are disjoint triples {sᵢ,dᵢ,yᵢ} and {h,b,leaf(b)}; no edge connects any two triples. This makes six further components.

Take the 15 supports, w, and all four gadget vertices h. The set totally dominates: w and the central supports dominate one another, h and its adjacent supports dominate one another, each leaf sees its support, dᵢ sees sᵢ, and yᵢ sees an a. Conversely, the leaves force all 15 supports, the four b vertices each require an additional neighbor from its own pair {h,leaf(b)}, and s₁ needs one further vertex from {w,d₁,leaf(s₁)}, disjoint from the four pairs. Thus the optimum is exactly 20, below 15+6=21.

This note makes no priority claim and has not been formalized in Lean.

**Prior work and scope:** An earlier counterexample predates this work; this is a smaller witness than the one reported in the catalogue. [Written on the Wall II, current catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/). Exact citations to individual earlier submissions remain to be verified.
