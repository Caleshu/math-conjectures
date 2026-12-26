# Erdős #934: uniqueness and an edge-count gap at maximum degree four

Let $G$ be a finite simple graph of maximum degree at most four whose line graph has diameter at most three (equivalently, for every pair of edges there are endpoints within distance two).

**Verified scoped results.**

- If $G$ has at least 61 edges, removing isolated vertices gives the 70-edge Odd graph $KG(7,3)$. In particular the sizes 61–69 are impossible and the extremal graph is unique. See [independent mathematical proof](Gap-audit.tex) and [finite supplementary checks](independent_checks.py).
- If $G$ has any nonisolated vertex of degree at most three, it has at most 57 edges. In particular 59 edges are impossible, since a 4-regular graph has an even number of edges. See [low-degree proof](Low-degree.tex) and [checks](low_degree_checks.py).
- The previously published propeller graph $Pr_{10}(1,4,3,2)$ qualifies and has 60 edges. See the [six-row certificate](propeller-certificate.md) and [checker](propeller-checker.js). The deletion bounds in that note only concern subgraphs of these two particular examples, not new constructions.

The proof excluding 58 and classifying 60 is under separate audit and is **not asserted here**. The general [Erdős problem](https://www.erdosproblems.com/934) remains open. The numerical value $h_3(4)=71$ is already a consequence of [Cambie et al.](https://arxiv.org/abs/2103.11898) and [Kumar–Mohar–Pragada](https://arxiv.org/abs/2607.02698); [Bitter Lemma](https://github.com/bitterlemma/erdos-934) also certified it. The known propeller is credited to [Potočnik and Wilson](https://arxiv.org/html/1608.04158#S13.SS1).

Run the Python and JS files independently; the mathematical proof is in the LaTeX sources. AI-assisted research, independently checked but not peer-reviewed or Lean-formalized. No priority claim.
