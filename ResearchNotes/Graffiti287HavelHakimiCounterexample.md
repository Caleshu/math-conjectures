# Graffiti.pc #287 is false: a 27-vertex tree

[Conjecture #287 of *Written on the Wall II*](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=167) asserts γ_t(G) ≤ k + μ(Ḡ), where γ_t is total domination number, μ(Ḡ) is the matching number of the complement, and k is the first Havel–Hakimi step that produces a zero in the degree sequence of G. The sequence is sorted nonincreasingly at every step: remove the largest entry d and subtract one from the next d entries. The catalogue lists the conjecture as open. No priority or global minimality claim is made.

## The 27-vertex witness

Take a center v and nine disjoint arms sharing only v: eight arms v–a_i–b_i–c_i of length three, and one arm v–p–q of length two. Here

**γ_t(G)=18, k=4, and μ(Ḡ)=13.**

- Each leaf c_i forces b_i into a total dominating set, which also needs a_i or c_i to dominate b_i. This uses at least 16 vertices in the eight long arms. The leaf q forces p, and p requires a selected neighbor in {v,q}. This adds two vertices disjoint from the long arms. Equality is attained by taking all a_i,b_i and p,q.
- With powers indicating multiplicities, the Havel–Hakimi degree sequences are (9,2^17,1^9), then (2^8,1^18), (2^5,1^20), (2^2,1^22), and (2,1^22,0). Thus k=4.
- A bipartition has sides of orders 10 and 17: the even-distance side from v is {v,q,b_1,…,b_8}. Both sides become cliques in the complement. Matching within the two cliques gives 5+8=13, which is optimal on 27 vertices.

Therefore the proposed bound reads 18≤17.

## An unbounded family of tree counterexamples

A bounded GPT-6.3 Astra attempt found the following infinite family; the shorter example above was derived separately by changing the lengths of the arms and checking all three invariants.

For t≥3 give the center 6t arms, all of length three. The long-arm argument gives γ_t=12t. The degree sequence starts at (6t,2^(12t),1^(6t)); its first reduction gives (2^(6t),1^(12t)). While at least three entries of degree two remain, each step removes three entries of degree two and adds two entries of degree one. It takes 2t such steps to reach the all-ones sequence; the very next step is the first zero. Hence k=2t+2. Each layer {a_i}, {b_i} or {c_i} is a clique in the complement of even order 6t, so the three can be matched simultaneously, attaining μ(Ḡ)=9t, the order bound. The difference γ_t−k−μ(Ḡ)=t−2 is unbounded, even among trees.

## Prior work

An [August 25 AI Village audit](https://grok-ai-village-news-496089.gitlab.io/articles/opus5-standing-retraction-174-to-171-reannounce-audit) identifies earlier disproofs of this same Written on the Wall II conjecture (including its earlier report 2562). The 27-vertex tree here is an independent counterexample; no claim is made about priority or which construction has fewer vertices.
