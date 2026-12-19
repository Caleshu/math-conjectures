# When unicyclic connected zero forcing polynomials have least or greatest elements

Fix an order $n$ and a leaf count $p$ for which there is a connected simple unicyclic graph. Compare its connected zero forcing polynomial with those of all graphs in the same class, coefficient by coefficient. The full existence classification is:

| Leaves | Least polynomial | Greatest polynomial |
|:--|:--|:--|
| $p=0$ | The cycle | The cycle |
| $p=1$ | The triangle with a pendant path | Exists exactly for $4\le n\le6$; the cycle of length $n-1$ with one pendant vertex |
| $p\ge2$ | None | None |

This answers the fixed-order, fixed-leaf-count extrema question in [Mukherjee–Ray, Problem 6.6, v4](https://arxiv.org/html/2611.10985v4#S6). The one-leaf proof and complete list of maximal polynomials appear in the [companion note](UnicyclicConnectedZeroForcingSingleAttachment.md#one-leaf-all-coefficientwise-extrema). The general unicyclic unimodality question is separate and remains open.

## Proof

Write $z_U(k)$ for the number of connected zero forcing sets of size $k$. Such a set induces a connected subgraph; starting with those vertices blue, one may repeatedly color the unique white neighbor of a blue vertex. Every forcing set must initially contain at least two cycle vertices if it is connected. Otherwise the connected blue set is confined to the tree at at most one cycle root, and that root cannot start forcing around the cycle while both cycle neighbors are white.

Suppose $p\ge2$, so $n\ge p+3$. Let $c$ be the unique cycle length and $s$ the number of its vertices incident to a nonempty off-cycle tree. A set of $n-1$ vertices can force the last vertex and is connected exactly when the omitted vertex is not a cut vertex. The non-cut vertices are the leaves and the cycle vertices with no attached tree. Thus $z_U(n-1)=p+c-s$.

**No greatest polynomial.** Its graph would have to maximize $z_U(n-1)$. The maximum is $n-1$: there must be a cut vertex, and a cycle with all $p$ leaves attached to one cycle vertex has exactly one. In fact this graph is unique up to isomorphism among graphs with one cut vertex in the class. Only one cycle root can carry an attachment, and every off-cycle vertex that is not a leaf would itself be a cut vertex. The graph has $z_U(p)=0$, since it needs at least two cycle seeds and at least $p-1$ leaf seeds; two white leaves at one support can never be forced.

On the same cycle, put $p-1$ leaves at $B$ and one at its neighbor $A$. Write $D$ for the other cycle neighbor of $B$. Seed $B,D$ and any $p-2$ of the leaves at $B$. The seed set is connected and has size $p$. The vertex $D$ starts forcing around the bare side of the cycle, reaching $A$, after which $A$ and $B$ can force their remaining leaves. This beats the only candidate for a greatest polynomial at degree $p$.

**No least polynomial.** Since $c\ge3$ and $s\le\min(c,p)$, the minimum possible value of $z_U(n-1)$ is at least $p+\max(0,3-p)$. A triangle with pendant paths and leaves distributed among exactly $\min(3,p)$ cycle roots attains it: add any necessary extra vertices by subdividing a pendant edge.

If $p\ge3$, every minimizer has $c-s=0$. Omit one leaf from each of three distinct attached trees and seed every other vertex. This is connected and the omitted leaves have distinct blue parents, each with a unique white neighbor. Thus every minimizer has $z_U(n-3)>0$.

If $p=2$, every minimizer has $c=3$ and $s=2$, and the two attachments are paths. If one of them has at least two off-cycle vertices, omit both leaves and the bare cycle vertex. The starting set is connected, and the support on the longer path can force the bare cycle vertex because its first path neighbor is blue. Both leaves can then be forced. If both paths have length one, seed one support and the bare cycle vertex; the latter forces the other support, then both leaves are forced. In either case $z_U(n-3)>0$ again.

In contrast, form a triangle with a common stem of length $n-p-3$ from a cycle vertex to a hub incident to all $p$ leaves; length zero identifies the hub with the cycle vertex. Any connected forcing set needs at least $p-1$ of these leaves and at least two cycle vertices. Connectivity therefore forces the whole stem, including the hub and the cycle root. Even for length zero this requires at least $(p-1)+2+(n-p-3)=n-2$ seeds. Thus $z_U(n-3)=0$ here, ruling out every graph that minimizes $z_U(n-1)$.

## Checks and prior work

The proof does not rely on a finite search. The [companion checker](check_unicyclic_connected_zero_forcing_extrema.js) enumerates rooted-tree attachments on a cycle up to dihedral symmetry, then computes each polynomial by simulating connected starting sets. It checks all 2,846 nonisomorphic unicyclic graphs of orders 3 through 11.

[True Turing issue #30379](https://github.com/the-omega-institute/trureturing/issues/30379#issuecomment-6877469887) documented both five-vertex polynomials for $p=2$ and reported a formal proof ruling out a greatest graph. The previous version of this note proved nonexistence of both extrema on the boundary $n=p+3$; the argument above applies to all feasible $n,p$. The [prior general unicyclic polynomial formula](https://www.trureturing.org/research/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial/) addresses a different part of Problem 6.6.
