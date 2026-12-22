# Graffiti.pc Conjecture 382c

**Result.** A 35-vertex graph has 2-domination number 17 against a proposed upper bound of 16.5.

[Conjecture 382c](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) bounds the 2-domination number by (α·ecc_avg(A)+|B|)/2, where A is the minimum-degree vertex set and B is the periphery. In a 2-dominating set every unchosen vertex has at least two chosen neighbors.

Start with a triangle x,h₁,h₂. Add k≥6 disjoint copies of K₄, each with exactly one port connected to both h₁ and h₂. Add two more disjoint arm copies of K₄: the port of the first is connected solely to h₁ and the port of the second solely to h₂. These are all the edges. Only x has degree two, and its eccentricity is three. The only pairs at distance five are nonports of opposite arm copies, since any path between the arms must go through both hubs. All others have distance at most four. Thus |B|=6.

The core and the k+2 copies form a clique partition, and choosing x and one nonport in each copy attains α=k+3. Every 2-dominating set selects at least two vertices in each copy: with at most one selected, an unchosen nonport has at most one chosen neighbor. It also selects at least one core vertex to meet the condition at x. Equality is attained by selecting x, every port, and one nonport from each copy. Both hubs see x and a selected port, and the remaining unchosen vertices lie in the copies. The minimum is 2k+5, exceeding (3(k+3)+6)/2 for k≥6. For k=6 the graph has 35 vertices and the two sides are 17 and 16.5.

This note makes no priority claim and has not been formalized in Lean.

**Prior work and scope:** Earlier counterexamples predate this work; this construction is an independent verification, not a new disproof. The earlier reported witness has 11 vertices. [Written on the Wall II, current catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/). Exact citations to individual earlier submissions remain to be verified.
