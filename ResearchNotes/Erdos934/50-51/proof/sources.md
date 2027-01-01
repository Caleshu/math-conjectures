# Source check and scope

The research check was made on 27 December 2026. Links point to the items
inspected. The recommendations and calculations in this package are the
responsibility of the present AI-assisted analysis.

1. P. Erdős, [Problems and results in combinatorial analysis and graph
   theory](https://users.renyi.hu/~p_erdos/1988-27.pdf#page=1), Discrete
   Mathematics **72** (1988), 81–92, [DOI](https://doi.org/10.1016/0012-365X(88)90196-3).
   The scan of printed page 81 shows the more general edge-distance question
   in the paragraph following the strong edge-coloring question. The sentence
   asks for the least integer and uses the words “of h_r(n) edges”. This is
   the reason to examine exact sizes separately. No historical intention
   about the distinction is assumed.
2. S. Cambie, W. Cames van Batenburg, R. de Joannis de Verclos and R. J.
   Kang, [Maximising line subgraphs of diameter at most t](https://doi.org/10.1137/21M1437354),
   SIAM J. Discrete Math. **36** (2022), 939–950. In the
   [arXiv version](https://arxiv.org/pdf/2103.11898#page=1), the introduction
   identifies the threshold with one more than the maximum. The argument of
   [Proposition 13](https://arxiv.org/pdf/2103.11898#page=7) is the background
   for bounding a graph by weighted neighborhood layers.
3. H. Kumar, B. Mohar and S. Pragada,
   [An improved bound for the strong clique index of graphs](https://arxiv.org/pdf/2607.02698#page=9),
   Lemma 3.1, gives the distance property of the 70-edge Odd graph.
   [Bitter Lemma](https://github.com/bitterlemma/erdos-934) explicitly uses
   the at-least quantifier and presents the threshold verification material.
   The separate formal development and certificates were not rerun here.
4. The earlier [project notes pinned at commit 24871da](https://github.com/Caleshu/math-conjectures/tree/24871da453b402f57bfcee363a518a2442222a6c/ResearchNotes/Erdos934)
   supply the 52–70 spectrum and the starting point for several algorithms.
   The previous 52–53 ZIP used as a reference has SHA-256
   96df42af9b8bf69cc7cc484b51950fa8a4688924b42fd617f51e1a48d8c3e0fb,
   matching that README. Neither those classifications nor their proofs
   are prerequisites for the first gap or the 50-edge census.
5. B. McKay's [graph6 specification](https://users.cecs.anu.edu.au/~bdm/data/formats.txt)
   describes the graph exchange format. For the present orders, a single
   character carries n, with the upper triangle then read column by column.
6. The [problem index](https://erdosproblems.ai/wiki/problems/extremal_graph_theory/E0934)
   and the [edge-distance literature overview](https://itsdavis.com/solved-conjectures/results/erdos-934-line-diameter/sources/)
   were used to check related statements. The original paper is the source
   for the historical wording. The problem website itself blocked automated
   reading in this session.

Searches included combinations of the problem number, the degree and diameter
parameters, the terms “exactly”, “at least”, “first gap”, “attainable sizes”,
and 50 and 51 edges, including arXiv literature searches. I found no matching
50–51 classification or precise obstructions concerning the three hosts.
This is a limited literature check. The package makes no priority claim.
