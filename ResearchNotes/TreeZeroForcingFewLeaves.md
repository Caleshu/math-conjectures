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

## A second sufficient condition: diameter at most four

**Theorem.** Every tree of diameter at most four has a log-concave zero-forcing polynomial.

Root at a center, so all branches have height at most one below their branch roots. Let \(a\) count single-leaf branches, \(b\) count two-vertex branches, and \(h\) count rooted star branches having \(m_1,\ldots,m_h\ge2\) leaves. The singleton tree is immediate; otherwise put
\[
e=a+b+\sum_i(m_i-1),\qquad D=(x+2)^b\prod_i(x+m_i),\qquad K=\prod_i m_i .
\]
Use \(A_i,N_i,C_i\) also for the cardinality-generating polynomials of the indicated states in child subtree \(i\). By the local rules, allowing either initial root color with at most one \(C\) child counts
\[
(1+x)\left(\prod_i A_i+\sum_i C_i\prod_{j\ne i}A_j\right).
\]
To enforce ordinary success subtract the terms for an initially white root with no child in state \(S\), namely \(\prod_iN_i+\sum_i C_i\prod_{j\ne i}N_j\). The local rules give \((A,N,C)=(x,0,1)\) for a leaf, \((x(x+2),x,1)\) for a two-vertex branch, and \((x^{m-1}(1+x)(x+m),mx^{m-1}(1+x),0)\) for an \(m\)-leaf branch star. Substitution gives
\[
 Z_T=x^{e-1}(1+x)^h(G-E),\qquad
 G=(1+x)\left((x+a)D+\frac{bD}{x+2}\right),
\]
where \(E=0\) if \(a\ge2\), \(E=K\) if \(a=1\), and \(E=K(x+b)\) if \(a=0\). A term with a factor \(b\) is omitted when \(b=0\).

To show \(G\) log-concave, it suffices by convolution to check \(F=(x+a)(x+2)^b+b(x+2)^{b-1}\); all remaining factors are linear with positive coefficients. When \(b=0\) this is immediate. Otherwise write \(p=x(x+2)^b,\ s=(x+2)^b,\ q=(x+2)^{b-1}\), so \(F=p+as+bq\). Each summand is log-concave. At \(1\le j\le b-1\), for both pairs \((p,s)\) and \((s,q)\), one mixed product \(u_{j+1}v_{j-1}\) equals \(u_jv_j\) and the other \(u_{j-1}v_{j+1}\) is at most \(u_jv_j\), by binomial coefficient ratios. For \((p,q)\), putting \(r=b-j\), the ratio of the sum of the two mixed products to \(p_jq_j\) is
\[
 \frac{r+1}{r}+\frac{(r-1)(j-1)}{(j+1)(r+2)}\le 2 .
\]
Thus all mixed terms in \(F_j^2-F_{j-1}F_{j+1}\) are nonnegative there. At \(j=b\) the three coefficients, in increasing order of index, are \(2b(b-1)+2ab+b,\ 2b+a,\ 1\), so the difference is \(2b^2+2ab+a^2+b>0\). The other indices are endpoints or outside the support. Hence \(G\) is log-concave.

If \(a\ge2\) there is no correction. If \(a=1\) only the constant term decreases, and if \(a=b=0\) only the lowest nonzero term \(Kx\) is removed; both preserve log-concavity. For \(a=0,\ b\ge1\), write \(g_j=[x^j]G\). The correction decreases both \(g_0\) and \(g_1\); the only internal inequality that may worsen is the one at \(j=1\). Direct expansion gives
\[
g_0=b2^{b-1}K,\qquad
g_1=2^{b-1}K\left(2+\frac{b(b+1)}2+b\sum_i\frac1{m_i}\right).
\]
This implies \(2K/g_1\le bK/g_0\le1\). Thus
\[
 (g_1-K)^2\ \ge\ g_1^2(1-2K/g_1)\
 \ge\ g_1^2(1-bK/g_0)\
 \ge\ (g_0-bK)g_2 .
\]
All coefficients remain nonnegative without internal zeros (also immediate from the counting expression). The convolution with \((1+x)^h\) preserves log-concavity, as does the shift by \(x^{e-1}\).

For an independent sanity check, the formula agreed with brute force on 215 nontrivial rooted branch profiles of order at most eleven in a finite parameter grid, and log-concavity passed all 1,745 profiles on that grid. Neither check is needed for the proof.

This is a scoped written result, not a resolution for all trees and not a Lean formalization. It was developed with an Astra proof run and checked separately.
