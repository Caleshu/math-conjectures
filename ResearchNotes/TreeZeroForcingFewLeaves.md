# Zero-forcing unimodality for trees with sufficiently few leaves

Let \(Z_T(x)=\sum_k z_kx^k\) count zero-forcing sets of the tree \(T\) by cardinality, under the ordinary rule that a blue vertex with exactly one white neighbor can turn that neighbor blue. [Newton and Brimkov, Question 1](https://arxiv.org/html/2611.11352v1#S3) asks whether this polynomial is unimodal for all trees.

**Theorem.** A tree with \(n\) vertices and \(L\ge2\) leaves has unimodal \(Z_T\) whenever \(n\ge L(L-1)\). In particular, sufficiently long edge subdivisions of any fixed nontrivial tree have unimodal zero-forcing polynomials. This does not settle the question for all trees.

## Small certificates

For a rooted tree, say a starting set has property \(U\) if the tree can be forced when its root is supplied blue for free. Among \(U\) sets, distinguish three states:

- \(C\): the tree cannot be forced without the supplied root color;
- \(S\): without the supplied color, the tree can be forced while leaving the root's force unused;
- \(N\): without the supplied color, the tree can be forced, but the root must force a child.

Use \(A\) for the union of \(S\) and \(N\), the ordinary successful sets. For a root with children, the exact local rules are:

1. The root subtree is \(U\) iff all child subtrees are \(U\) and at most one child is \(C\).
2. Under condition 1, it is \(A\) iff the root starts blue or some child is \(S\).
3. Under condition 2 it is \(S\) iff no child is \(C\).

Indeed, a child can influence anything outside its subtree only by forcing its parent; before doing so it must be blue and all its children blue, so its subtree can finish without using the edge to the parent and it is of type \(S\). A child requiring external color must be forced at its root by the parent; two such children block each other, and a single one can be helped once all other children are blue. These observations give both necessity and sufficiency of the rules. For a one-vertex subtree, the root by itself is \(S\) and the empty set is \(C\).

We claim that for a rooted subtree with \(\ell\) descendant leaves (childless vertices), every \(U\) set contains a \(U\) subset of size at most \(2\ell-2\); every \(N\) set contains an \(A\) subset of size at most \(2\ell-1\); and every \(S\) set contains an \(S\) subset of size at most \(2\ell\). The base case is immediate. For \(U\), retain a \(U\) subset in the unique \(C\) child, if one exists, or in any designated child otherwise. Retain \(A\) subsets in all the other child subtrees and drop the root. Only the designated child may require help, and \(\sum_i 2\ell_i-2=2\ell-2\), where the subtraction occurs just once.

For \(N\), there is exactly one \(C\) child. Follow the construction just given, but retain the root if initially blue; otherwise retain an \(S\) subset in one child that can force the root. The latter replacement uses at most \(2\ell_i\) vertices in that child, the same budget as for its \(A\) subset. The \(A\) certificate costs at most \(2\ell-1\). For \(S\), every child is \(A\). If some child is \(S\), preserve its \(S\) certificate, keep \(A\) subsets in all other children and drop the root. Otherwise all \(d\ge1\) children are \(N\), so preserve the initially blue root and their \(A\) subsets, costing at most \(1+2\ell-d\le2\ell\). This proves the claims inductively.

Root the original tree at a graph leaf, so there are \(L-1\) descendant leaves. The ordinary successful sets are \(S\) or \(N\), so every inclusion-minimal successful set has size at most \(2L-2\).

## An increasing-family criterion

Let \(\mathcal F\) be an increasing family of subsets of an \(n\)-element set with level sizes \(a_j\). If every inclusion-minimal member has size at most \(d\), choose a uniform member \(B\) of level \(k\) with \(a_k>0\). Let \(t=t(B)\) count its indispensable elements (those whose individual deletion fails). Every successful subset of \(B\) contains every indispensable element, so \(0\le t\le d\). Set \(\mu=\mathbb E t\), \(v=\operatorname{Var}t\), \(M=k-\mu\), and \(h=n-k+1\). Counting successful single and ordered double deletions gives
\[
  \frac{a_{k-1}}{a_k}=\frac M h,\qquad
  \frac{a_{k-2}}{a_k}\le\frac{M^2-M+v}{h(h+1)} .
\]
For the second inequality a successful ordered pair must consist of individually dispensable elements; the converse is not assumed.

If \(a_{k-2}>a_{k-1}\le a_k\), then \(M\le h\) and \(v>M(h+2-M)\). For \(k>d\) we have \(M\ge1\), so \((M-1)(h-M)\ge0\) implies \(M(h+2-M)\ge M+h=n+1-\mu\). Since \(v\le\mu(d-\mu)\), this forces
\[
  n+1<\mu(d+1-\mu)\le (d+1)^2/4.
\]
Any nonunimodal sequence of levels of an increasing family has such a valley, possibly with a flat bottom. Also, \(a_j/\binom nj\) is nondecreasing by counting one-element extensions, so the initial decline cannot occur before the binomial levels begin declining; a valley index satisfies \(k\ge\lfloor n/2\rfloor+2\). In particular \(n\ge2d-2\) ensures \(k>d\).

Zero-forcing sets form an increasing family. Take \(d=2L-2\). If \(n\ge L(L-1)\), then \(n\ge2d-2\) because \((L-2)(L-3)\ge0\). But \(n+1\ge L(L-1)+1>(d+1)^2/4=L(L-1)+1/4\), excluding the necessary valley inequality.

This is a scoped written result, not a resolution for all trees and not a Lean formalization. It was developed with an Astra proof run and checked separately.
