# Three colors for locally irregular decompositions of subcubic graphs

Private proof draft • 13 December 2026

**Proposed theorem.** Every finite simple connected decomposable graph of maximum degree at most three has a locally irregular edge coloring with at most three colors. The bound is sharp on the complete graph on four vertices. In fact every connected simple subcubic graph that is not a cactus admits such a coloring, with no decomposability assumption.

The manuscript is in `output/pdf/subcubic-local-irregularity.pdf`. Sections 1–8 give the proof. Section 9 explains how to construct a witness in cubic time. The appendices give a self-contained computation and an alternative certificate. The source is `proof.tex`.

The proof has been checked locally, including three Lean developments, but has not been refereed. The Lean developments cover individual lemmas. The proof of the theorem as a whole uses the graph arguments in the manuscript.

## Main argument

Each end of a maximal degree-two thread reports the incident color and its multiplicity. There are nine possibilities. The table in Section 1 gives an exact compatibility test for every thread length. The proof works on the original graph, so its resulting coloring supplies compatible tuples even when the suppressed kernel has parallel edges or loops. It places no restrictions on how many subdivided edges can meet at a junction.

A decomposable subcubic cactus can be recolored by preserving the partition of incidences into equal colors at each vertex. For the remaining graphs, the proof eliminates bridges, leaves and triangles, then deletes independent cubic vertices while keeping the graph connected. The remainder is a cactus. Coloring every deleted star red produces prescribed red incidences on it. An extension lemma handles a cycle of length at least four with a bridge. A single cycle can be converted to this situation by one exchange.

The difficult case is a tree. Failure of a blue-green coloring forces every cut edge to have the same single offered degree from both sides. These degrees give incident multisets {1}, {1,2} and {2,2,3} at tree degrees one, two and three. Exchanging a deleted center with the median of its neighbors only changes labels along specified paths. Sections 6–7 use the parity and geometry of those paths to exclude a branch as median. The remaining tree is a path with two deleted centers. Coloring the two stars differently completes the construction.

## Source and scope check

I checked the author bibliography, publisher records, public author preprints, full-text literature search and recent related papers. I found no prior proof or counterexample for the exact simple subcubic question in the material reviewed. This search cannot establish priority or exclude unpublished work.

* Lužar, Przybyło and Soták prove the four-color upper bound for all decomposable subcubic graphs. The authors’ Theorem 6 follows from Theorems 11 and 12. One can choose a pertinent decomposition avoiding the claw with two of its edges each subdivided once whenever possible. Theorem 12 then gives the four-color result for a strongly pertinent decomposition. Figure 8 explains the limitation of demanding monochromatic pieces for an arbitrary fixed decomposition. [Journal record](https://doi.org/10.1007/s10878-018-0313-7), [author preprint, Section 3](https://arxiv.org/pdf/1611.02341#page=4).
* Lužar, Maceková, Rindošová, Soták, Sroková and Štorgel treat decomposable claw-free subcubic graphs, cycle permutation graphs and generalized Petersen graphs. Their preprint gives the prior four-color result as Theorem 1.2 and the precise three-color target as Conjecture 6.1. [Discrete Applied Mathematics 339 (2023), 136–148](https://doi.org/10.1016/j.dam.2023.06.020), [author preprint, p. 16](https://arxiv.org/pdf/2210.04649#page=16), [Lužar’s bibliography](https://luzar.fis.unm.si/pubs.htm).
* Baudon, Bensmail, Hocquard, Senhaji and Sopena give a five-color bound and a four-color bound under a maximum-average-degree restriction. [Opuscula Mathematica 38 (2018), 795–817](https://doi.org/10.7494/OpMath.2018.38.6.795).
* Sedlar and Škrekovski treat cacti. Their bow-tie has a vertex of degree four and is outside the theorem’s domain. [Local Irregularity Conjecture vs. cacti, Figure 1](https://arxiv.org/pdf/2207.03941).
* The September 2026 general bound of 18 is for arbitrary decomposable graphs. [Lintzmayer, Mota, Sambinelli and dos Santos](https://arxiv.org/abs/2609.09355). Other recent results concern [total colorings](https://arxiv.org/abs/2603.13178), [2-multigraphs](https://doi.org/10.1016/j.amc.2025.129832), [doubling selected edges](https://doi.org/10.1016/j.amc.2025.129763) and [claw-free graphs of maximum degree four](https://doi.org/10.1016/j.dam.2026.03.042). Their statements have different hypotheses or conclusions.

No earlier coloring theorem, classification of nondecomposable graphs, or bounded-order computation is a premise of the proof.

## Reproduce the checks

Run the following from the extracted directory. The Python programs require only the standard library. The recorded runs used Python 3.14.7 and Lean 4.36.0. No Mathlib installation, solver, network service or project checkout is required. The three Lean files are standalone.

```sh
shasum -a 256 -c SHA256SUMS
python3 -B cycle_closure.py
python3 -B independent_check.py
python3 -B local_checks.py
python3 -B certificate_check.py
python3 -B test_construct.py
lean -j1 MarkedCycle.lean
lean -j1 ThreadLifts.lean
lean -j1 TreeMoves.lean
```

Expected results are in `checks.txt`. The Lean files print the axioms of their main theorems. These are drawn only from `propext`, `Classical.choice` and `Quot.sound`. No native evaluation, admitted claim, or custom axiom is used as a proof rule.

| Check | What it verifies |
| --- | --- |
| `cycle_closure.py` | All 25 two-letter products have an offer. Closing the 120 distinct three-letter products under the five possible right extensions gives 2,120 products. Each has two or three offered degrees. |
| `independent_check.py` | Uses both inside path-end degrees and glues by equal color and unequal degrees. This different encoding has 3,754 relations. It also enumerates local port profiles and derives the tree table. |
| `MarkedCycle.lean` | Uses both **outside** boundary states. Checks 114 sufficient relations, 125 three-letter word witnesses, and 570 extension witnesses. Proves the resulting offer assertions for arbitrary words by induction. |
| `certificate_check.py` | Recomputes the 114 matrices and checks the exact data stored in Lean. The proof in Lean checks every inclusion directly and does not depend on the generator. |
| `ThreadLifts.lean` and `local_checks.py` | Prove or cross-check the formula for every thread length, both triangle replacements and the leaf replacement. The direct check includes all 42 feasible ordered exterior pairs for a three-edge path and all 252 pairs with a feasible third pendant port. |
| `TreeMoves.lean` | Verifies the forced numerical multisets and the full transition table for an affected path of any positive length. The hypothesis is that every off-path label is unchanged. |
| `test_construct.py` | Tests the implementation on examples designed around the proof, including repeated exterior vertices and both positions of the second star. A separate degree counter checks each returned witness. These are regression tests only. |

The three cycle counts differ because the first two calculations store exact relations under different boundary conventions and the third keeps sufficient subrelations. All give the same existence statements. The certificate needs no bound on the length of a word.

## Independent mathematical review

1. Check the model. At a junction all port degrees come from one common tuple. A red mark contributes one to the local red degree and sees degree three at its exterior end. Swapping blue and green independently in a rooted piece preserves every mark.
2. Derive the five side types and the two closure conventions before running any checker. In Section 2 a step tests the incoming edge. In Appendix B the final extra relation tests the outgoing edge. The degree test at the root consequently changes from inequality to equality on the second recorded port.
3. Verify descent in Section 3 using the number of cubic vertices followed by the edge count. For a bridge, the noncactus side admits both a missing-color stem and one coming from a pendant edge. For coincident exterior vertices, check that each port retains its original color. The port tests allow more exterior tuples than can arise at a repeated vertex.
4. Check that greedy deletion cannot remove adjacent vertices. A noncycle 2-connected block in the remainder would contain a cubic vertex all of whose edges lie in it, contradicting termination. For each subsequent exchange, every component cut off by the median is reattached exactly once.
5. Verify why a label is fixed by either rooted side. Removing a stem offered with degree one leaves no edge of the removed color at its root. This permits the single-red-edge argument in Lemma 3 and forces equal mark status across a label-one edge between degree-two vertices.
6. Audit the second center in Section 7 on both trees. For an immediate terminal the median becomes that terminal while another terminal still has degree two. For a distant terminal the median and paths are unchanged but one more internal vertex has become a branch. No assumption that the old branch pairing persists is required.
7. Check the last coloring directly. The terminal degrees at both ends of both even tails are two, the middle edge sees one and two, and each deleted star sees degree three at only its center. For the algorithm, the two cases of Section 6 need only a set and its single exchange, so the second use in Section 7 needs at most two successive exchanges.

## Obtain a witness for an individual graph

```sh
printf '%s\n' '{"n":4,"edges":[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]]}' | python3 -B construct.py
```

Input is one simple connected graph with vertices numbered from 0 through `n-1`. The output is a JSON list of edge triples `[u,v,color]`, with colors numbered 0, 1 and 2. A JSON `null` denotes an uncolorable cactus. An invalid input or an inconsistent intermediate result raises an error. The algorithm seeks a witness with at most three colors and does not minimize the number used. The proof is independent of this reference implementation.

## Rebuild the manuscript

The source is self-contained apart from the included vector illustration and standard TeX packages, including New PX. With a suitable TeX Live installation, run the following commands twice as shown. ReportLab is needed only to regenerate the supplied illustration with `draw_exchange.py`.

```sh
mkdir -p build
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build proof.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build proof.tex
```
