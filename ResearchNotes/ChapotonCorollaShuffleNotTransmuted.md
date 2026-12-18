# The Hochschild core-label order is not a transmuted partner of the corolla

**Result.** The proposed partnership in [Chapoton, *On posets and polytopes attached to arbors*, §9, immediately after Conjecture 9.2](https://arxiv.org/pdf/2503.04247#page=35) fails in every dimension $n\ge3$: neither the zeta-polynomial equality nor the $M$-triangle transmutation holds. This does not contradict the distinct [facet conjecture 9.2](ChapotonHochschildFourFacets.md), which is true. All comparisons here use the posets and conventions named in the arXiv text.

Let $P_n$ be the coordinatewise corolla poset, and let $S_n$ be the core-label order of the Hochschild lattice. By [Mühle, *Hochschild lattices and shuffle lattices*, Theorem 1.3](https://arxiv.org/pdf/2008.13247#page=2), $S_n$ is isomorphic to Greene’s shuffle lattice $\operatorname{Shuf}(n-1,1)$.

For the corolla generating-series identities used below, see [Feihu Liu and Jinlong Tang, *Proofs of four generating function conjectures for arbor polytopes*](https://arxiv.org/html/2605.08968v1), Theorems 2.2, 2.6, and 3.1.

## Zeta polynomials disagree

The zeta polynomial at 3 counts weak comparable pairs. By [Mühle’s Theorem 5.9, quoting Greene](https://arxiv.org/pdf/2008.13247#page=16),
$$Z_{S_n}(q)=\frac{q^{n-1}}{2}\big((n+1)q-n+1\big).$$
In particular $Z_{S_n}(3)=3^{n-1}(n+2)$.

For $P_n$, the two elements of a pair are nondecreasing in every coordinate. If $\ell$ leaves end at 1, their starting values can independently be 0 or 1. The two root values are weakly ordered in $\{0,\ldots,n-\ell\}$. Hence
$$Z_{P_n}(3)=\sum_{\ell=0}^{n-1}\binom{n-1}{\ell}2^\ell
\binom{n-\ell+2}{2}.$$
To evaluate, set $m=n-1$, $k=m-\ell$ and use $\binom{k+3}{2}=3+3k+\tfrac12 k(k-1)$. The binomial sums of $1,k,k(k-1)$ with weights $\binom{m}{k}2^{m-k}$ are $3^m,m3^{m-1},m(m-1)3^{m-2}$, respectively. Thus for $n\ge3$,
$$Z_{P_n}(3)-Z_{S_n}(3)=\binom{n-1}{2}3^{n-3}>0.$$
Already at $n=3$, each poset has 12 elements, but $P_3$ has 46 weak pairs and $S_3$ has 45.

There is a shifted identity: Greene’s zeta formula equals $\operatorname{Ehr}_{Q_n}(q-1)$ for the [corolla polytope $Q_n$](ChapotonCorollaGeneratingSeries.md#ehrhart-series). That does not equate the two posets’ zeta polynomials.

## The transmuted M-triangle also disagrees

Chapoton’s equation (25) sends $M_{P_n}$ to
$$\overline{M}_{P_n}(X,Y)=M_{P_n}\left(\frac{1-Y}{1-XY},1-XY\right).$$
At $(X,Y)=(0,2)$ this gives $M_{P_n}(-1,1)$. The coordinate boxes of the corolla give a direct evaluation: for an upper point with $\ell$ occupied leaves, the summed leaf contribution at $(-1,1)$ is $(-2)^\ell$; the root contribution telescopes to $(-1)^{n-\ell}$ when combining the equality and one-step terms over its upper values from 0 through $n-\ell$. This gives
$$\overline M_{P_n}(0,2)
=\sum_{\ell=0}^{n-1}\binom{n-1}{\ell}(-2)^\ell(-1)^{n-\ell}
=(-1)^n3^{n-1}.$$
In contrast, [Mühle’s Theorem 6.4](https://arxiv.org/pdf/2008.13247#page=21), at $(0,2)$, gives $M_{S_n}(0,2)=(-1)^n(2n-1)$ for $n\ge2$. The two values differ for all $n\ge3$ since $3^{n-1}>2n-1$. For dimension 3 the evaluations are $-9$ and $-5$.

*Verification:* written derivation and independent exact enumeration in dimension three, directly comparing coordinate tuples and shuffle words and computing the Möbius function by interval sums. AI-assisted; no referee endorsement or priority claim.
