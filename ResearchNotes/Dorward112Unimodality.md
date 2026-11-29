# Dorward’s Conjecture 4.1: unimodality for exactly one occurrence of 112

**Result.** For all lengths $n$, the coefficients of $LS_{n,1}(112)$ are unimodal. This proves [Robert Dorward, *Combinatorial statistics on restricted growth functions containing a pattern exactly k times*, Conjecture 4.1](https://arxiv.org/pdf/2003.05073#page=15) exactly as stated. It does not establish the additional Sperner assertion in Conjecture 4.2. No priority claim is made.

## Identify the generating function

Write $[r]_q=1+q+\cdots+q^{r-1}$ and let $m=n-2$. Dorward's Theorem 3.3 gives, for $n\ge3$,
$$
LS_{n,1}(112)=q[m]_q\prod_{i=2}^{m}(1+q^i).
$$
For $n<3$ there are no words with an occurrence. For $m=1$ the formula is simply $q$.

For $m\ge2$, let $X=\mathrm{IG}(m-1,2m)$ be the smooth complex projective variety of isotropic $(m-1)$-dimensional subspaces of a complex symplectic vector space of dimension $2m$. For a variety $Y$ here, put $P_Y(q)=\sum_j\dim H^{2j}(Y;\mathbb{Q})q^j$.

Consider the flag variety of pairs $A\subset L$, where $A$ is isotropic of dimension $m-1$ and $L$ is Lagrangian. Its projection to the Lagrangian Grassmannian $\mathrm{LG}(m,2m)$ is the projective bundle of hyperplanes in the tautological $m$-plane, so its fiber is $\mathbb P^{m-1}$. Its projection to $X$ is the projective bundle of lines in the rank-two symplectic quotient $A^\perp/A$. Every line in that quotient is isotropic, so the fiber is $\mathbb P^1$. The projective bundle formula gives
$$
(1+q)P_X(q)=[m]_q P_{\mathrm{LG}(m,2m)}(q).
$$
The Schubert cells of the Lagrangian Grassmannian are indexed by strict partitions with parts in $\{1,\ldots,m\}$; their complex codimensions are the sums of those parts. Therefore its even Poincaré polynomial is $\prod_{i=1}^{m}(1+q^i)$ (the codimension polynomial equals the dimension polynomial by symmetry). Canceling $1+q$ yields
$$
P_X(q)=[m]_q\prod_{i=2}^{m}(1+q^i).
$$

Equivalently, number the simple reflections of the type-$C_m$ Weyl group so that $s_0$ changes the first sign and $s_i$ swaps positions $i$ and $i+1$. The parabolic for $X$ omits $s_1$. The remaining parabolic is $C_1\times A_{m-2}$. The Schubert length polynomial is the quotient of the Weyl length polynomials, $\prod_{i=1}^{m}[2i]_q/([2]_q\prod_{i=2}^{m-1}[i]_q)$, giving the same expression. An independent direct signed-permutation length enumeration agreed for $m=2$ through $14$. The computations are not used in the proof.

## Unimodality

If $D=\dim_\mathbb C X$, hard Lefschetz gives an isomorphism $L^{D-2j}:H^{2j}(X;\mathbb Q)\to H^{2D-2j}(X;\mathbb Q)$ for $j\le D/2$, where $L$ is multiplication by an ample class. Thus $L:H^{2j}\to H^{2j+2}$ is injective for $j<D/2$, and Poincaré duality gives symmetry. Hence $P_X(q)$ is unimodal. Multiplying by $q$ only inserts an initial zero and preserves unimodality. This proves the conjecture.

The polynomial identity identifies rank sizes, not an isomorphism between Dorward's poset and the Schubert Bruhat poset. In particular the proof does not imply the Sperner assertion for Dorward's order.

- [Dorward, Theorem 3.3 and Conjecture 4.1](https://arxiv.org/abs/2003.05073)
- [Kresch and Tamvakis, *Quantum cohomology of the Lagrangian Grassmannian*](https://arxiv.org/abs/math/0306337)
- [Buch, Kresch and Tamvakis, *Quantum cohomology of isotropic Grassmannians*](https://cims.nyu.edu/~tschinke/princeton/papers/.miami/submitted/tamvakis.pdf)

**Follow-up, not a proof of Conjecture 4.2:** [Exact finite Sperner checks through m=18 and the comparison of orders](DorwardSpernerFinite.md).
