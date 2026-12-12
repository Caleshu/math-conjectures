# One singleton with a near-regular cyclic module

**Theorem.** Let the tournament consist of a cyclic order of three blocks $x\to a\to M\to x$, where $x,a$ are individual vertices. Give $x$ multiplicity one and every other vertex multiplicity two. If the internal outdegrees of $M$ differ by at most one, the major-index polynomial $F$ remains unimodal after multiplication by **any** nonnegative symmetric unimodal polynomial, with either integer or half-integer center.

For at most nine total vertices this follows from the [small-core certificate](NineVertexSingletonComponents.md). This note proves every larger order analytically. The whole tournament need not be regular: $x$ has only one out-neighbor. This is distinct from the [transitive-block theorem](TransitiveSingletonBlocks.md), and the [general conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open.

## Factorization

Let $r=|M|+1$, $m=r-1$, $z=q^2$, and $[j]_t=1+t+\dots+t^{j-1}$, with $[0]_t=0$. Omit subscript $q$. Put $W_h^{(s)}=\prod_{j=1}^h[2j-1]\prod_{j=h+1}^s[2j]$, $G_s=W_s^{(s)}$, and let $Z_M(z)$ enumerate permutations of $M$ by backward arcs. The exact formula is
$$
 F=Z_M(z)[r]_z\left(q^2[2r-2]G_r+[3]\sum_{h=0}^{r-1}q^{r-1+h}W_h^{(r-1)}\right).
$$

In the [last-occurrence formula of Bressoud and Goulden](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), let $h$ doubled vertices precede $x$ and let $a$ be at position $j$ in their full ordinary order. The Gaussian product is $W_h^{(r)}$. The arcs between $a$ and $M$ contribute exponent $2(j-1)$, and arcs incident with $x$ contribute $r-h+2$ if $j\le h$, $r-h-1$ otherwise. Thus the quotient by $Z_M(z)$ is $\sum_{h=0}^r W_h^{(r)}(q^{r-h+2}[h]_z+q^{r+h-1}[r-h]_z)$. Multiplication by $[2]$ expands the two geometric sums to
$$
 q^2[2r-3]\sum_{h=0}^r q^{r-h}W_h^{(r)}+q^{r-1}[3]\sum_{h=0}^r q^h W_h^{(r)}.
$$
The first sum is $[2r+1]G_r$, by induction using its recurrence $S_r=q[2r]S_{r-1}+G_r$. Combine the $h=r$ contribution of the second sum using $[2r-3][2r+1]+q^{2r-3}[3]=[2r-2][2r]$; all remaining $W_h^{(r)}$ factor as $[2r]W_h^{(r-1)}$. Cancel $[2]$. No degree assumption is needed for this identity. The [checker](check-near-regular-singleton-module.cjs) compares it against the independent subset recurrence on 96 modules; it is not used for the infinite argument.

## Reserve a long interval in each summand

Assume $r\ge9$. Removing the first or last vertex of a permutation gives the averaged deletion recurrence
$$
 Z_U(z)=\tfrac12\sum_{v\in U}(z^{d_U(v)}+z^{|U|-1-d_U(v)})Z_{U-v}(z).
$$
Keep each pair of monomials together. For a deletion with $u=|U|-1$, its factor at $z=q^2$ has center $u$ and half its support diameter at most $b_u=\min(u,2D-u)$, where $D=\lceil(m-1)/2\rceil$. Indeed both in- and outdegrees in a restriction are at most $D$. Each chain of factors therefore has common center $\binom m2$.

An interval $[L]$ times a nonnegative symmetric polynomial of support diameter at most $L$ is symmetric unimodal: its first difference is the unshifted polynomial minus its translate by $L$, and the supports meet at most at an endpoint. Thus an interval of length at least $2j-1$ can absorb a group of deletion factors if their bounds $b_u$ sum to at most $j-1$. Use positions $j\le r-2$ in each $W_h^{(r-1)}$ or $G_r$, reserving $j=1+\lceil(r-1)/2\rceil$. That reserved interval has length at least $r$.

- If $r=2k+1$, the positive bounds are $1,1,2,2,\dots,k-1,k-1,k$. Capacities are $1,\dots,2k-2$ except $k$. For $k=4$ put $4+2$ in 6, $3+2$ in 5, $3$ in 3, and $1+1$ in 2. To pass to $k+1$, move the contents of $k+1$ to $2k$. Put the two new items $k,k+1$ into capacities $k,2k-1$, respectively.
- If $r=2k$, the positive bounds are the same as for $r=2k-1$. Its available capacities change by removing $k$ and adding $k-1$ and $2k-3$; move the contents of $k$ to $2k-3$. This works for all $k\ge5$.

In the $G_r$ term, the last interval of length $2r-1$ absorbs $[r]_z$, whose support diameter is $2r-2$. In a $W_h^{(r-1)}$ term the last width $J$ is $2r-3$ or $2r-2$; the product $[3][J][r]_z$ is symmetric unimodal. For $J=2r-2$ the preceding support argument suffices. For $J=2r-3$ the first difference is $(1-q^J)[3][r]_z$, and up through the center $2r-2$ the only subtracted terms are at degrees $2r-3,2r-2$, giving differences $0,1$. All other factors are symmetric unimodal and convolution preserves that property for such factors.

## The shared slope band

The expansion now consists of positive multiples of $[L]V$ with $L\ge r$ and $V$ symmetric unimodal, including shifts. Centers before external multiplication are $r^2+1/2$ for the first term and $r^2+(h-r+1)/2$ for the remaining terms. They follow from $\deg W_h^{(s)}=s^2-h$ and the common deletion-chain center. After multiplication by a symmetric unimodal factor centered at $t$, absorb that factor into $V$ and shift the center of each term by $t$. The centers still span a closed interval $[A,B]$ of width $r/2$.

For a summand of center $\mu$, with $v_i=[q^i]V$ extended by zero, its slope at $k$ is $v_k-v_{k-L}$. This slope is nonnegative for midpoint $k-1/2\le\mu$ and nonpositive for $k-1/2\ge\mu$. Its next slope minus the current one is $(v_{k+1}-v_k)-(v_{k+1-L}-v_{k-L})$, nonpositive whenever $|k-\mu|\le L/2$: the two first differences occur on the declining and rising sides of $V$, respectively. This holds for every integer $k\in[A,B]$ and every summand. Outside the band in midpoint coordinates the summed slopes have the correct signs. If a negative slope at $i$ were followed by a positive one at $j>i$, then $i-1/2>A$ and $j-1/2<B$; every integer from $i$ to $j-1$ lies in $[A,B]$, contradicting nonincrease there. This proves the theorem without a fixed-mode assumption.

## Extension to the wider degree band

**Wider degree-band theorem.** Keep the setup $x\to a\to M\to x$, $x$ singly and every other letter doubled, from the preceding theorem. Write $m=|M|$ and $D=\max_{v\in M}\max(d_M^+(v),d_M^-(v))$. If $m\ge8$ and $4D\le3m-4$, its polynomial remains unimodal after multiplication by any nonnegative symmetric unimodal polynomial, with no center-parity restriction. Smaller $m$ are already covered without a degree restriction by the [through-nine-core result](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/BressoudGoulden/NineVertexSingletonComponents.md).

This replaces the previous near-regular hypothesis by an interval of allowed scores, roughly between $m/4$ and $3m/4$. For $m=8$ it includes internal scores 3 through 5. For example, take the regular circulant on residues mod 9, orienting from $i$ to $i+d$ for $d=1,2,3,4$, delete vertex 8, and reverse $0\to1$. The scores of 0 and 1 become 3 and 5 while the other scores stay at 3 or 4. This is not near-regular.

**Proof.** In the existing factorization and slope-band argument, only the packing of the deletion half-widths used near-regularity. For every induced subgraph on $u+1$ vertices of $M$, both restricted degrees are still at most $D$. The paired deletion factor therefore has half-width bounded by $b_u=\min(u,2D-u)$. At the interval positions before the last reserved high factors, capacities are $1,\dots,m-1$ with $K=\lceil m/2\rceil$ unavailable, because its interval is reserved for the shared slope band. The items for $u=1,\dots,D$ have sizes $1,\dots,D$; place each in its identically numbered low capacity except size $K$ if it occurs. Put $t=m-1-D$. The $t$ remaining items ($u=D+1,\dots,m-1$) have sizes $D-1,\dots,D-t$. Here $t\ge2$; also $D-t\ge0$ since $D\ge\lceil(m-1)/2\rceil$ in a tournament. The two smallest of the remaining items have sum
\[
(D-t)+(D-t+1)=4D-2m+3\le m-1.
\]
Put them together in capacity $m-1$, which is not reserved. The other $t-2$ items, together with the displaced size $K$ if $K\le D$, all have size $\le D$. The available high capacities $D+1,\dots,m-2$, with $K$ omitted if it occurs, are just enough for one per item. This packs every factor. The smoothing intervals, centers, and slope proof of the published note then go through verbatim in their mathematical statements. The [packing checker](check-cyclic-module-three-quarter.cjs) checked all 44,994 feasible $(m,D)$ pairs with $8\le m\le600$. It is a sanity check, not a finite cutoff or an independent proof of the factorization.

The result does not resolve all cyclic modules or the full Bressoud–Goulden conjecture. Its new content is the infinite wider degree family and stability under symmetric unimodal exterior factors. The general $r\ge50$ result already proves bare unimodality at those orders, but does not give this universal multiplication property.
