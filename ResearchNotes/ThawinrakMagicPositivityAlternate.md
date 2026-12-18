# An alternate exact magic-positivity counterexample

[Thawinrak, arXiv:2612.13314v1, Conjecture 6.1](https://arxiv.org/html/2612.13314v1#S6) is false. The earlier counterexamples of [True Turing](https://www.trureturing.org/research/thawinrak-2026-magic-positivity/) and [Yoon-Jong Lee](https://doi.org/10.5281/zenodo.25173028) take priority for the conjecture. This is an alternate explicitly checked example, not a new conjecture resolution.

Use the six neighborhoods `123, 2456, 3456, 4, 5, 6`, where `123` denotes the set {1,2,3}, and every weight is one. In the source's Eq. (10), the simplex for each row is the convex hull of zero and the coordinate unit vectors in that row. The diagonal gives a decomposition of the all-ones vector by taking e_i from row i; the independent choices of zero or e_i also give the unit cube, so the polytope has dimension six.

The following calculation implements the source's Eq. (13). Enumerate the six-tuples of nonnegative integers a with sum at most six, keeping those for which the sum of the entries on each subset of rows is at most the number of coordinates in the union of those rows. There are 276 such tuples. For t from 0 to 6 sum prod_i binom(t+a_i−1,a_i), treating each term at a_i=0 as one. The Ehrhart values are:

```
t     0    1     2      3       4       5        6
L(t)  1  276  4882  33786  145505  470346  1254246
```

For each basis polynomial t^k(1+t)^(6−k), k=0,…,6, direct substitution at t=0,…,6 against the weights
`(-1851,4923,-7855,7680,-4545,1501,-213)/60` gives zero except at k=5, where it gives one. Applied to these Ehrhart evaluations the numerator is −10, so the coefficient of t^5(1+t) is **−1/6**. The earlier True Turing example has a different multiset of left degrees (its largest left degree is three). No claim is made about minimal edge count or dimension, nor about real-rootedness.
