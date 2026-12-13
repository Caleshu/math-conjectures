# Two degree criteria for a cyclic one-singleton module

Let the tournament consist of blocks \(x\to a\to M\to x\), where \(x,a\) are individual vertices. Give \(x\) multiplicity one and the other vertices multiplicity two. Let \(r=|M|+1\). Write \(F\) for the tournamented major-index polynomial.

**Theorem.** The product \(HF\) is unimodal for every nonzero symmetric unimodal polynomial \(H\) with nonnegative coefficients, if either of the following conditions holds:
1. \(r\ge10\), and some induced subtournament \(R\subseteq M\) has both minimum indegree and minimum outdegree at least \(\lceil r/4\rceil+1\), with degrees measured inside \(R\).
2. \(r\ge16\), and at most one vertex of \(M\) has either internal indegree or internal outdegree exceeding \(\lceil r/2\rceil\).

For example, the second criterion allows a source or sink adjoined to any regular or near-regular tournament on \(r-2\) vertices. Its exceptional vertex can have degree \(r-2\), outside the earlier uniform degree band. Neither criterion resolves the arbitrary cyclic module or the unrestricted conjecture. These conditions came from the focused MathResearchLab swarm; the argument below checks the packings uniformly, with no finite cutoff in \(r\).

## Common reduction

Use the [factorization](NearRegularSingletonModule.md#factorization) and [slope-band argument](NearRegularSingletonModule.md#the-shared-slope-band) from the near-regular result. Set \(z=q^2\) and \([L]_q=1+q+\cdots+q^{L-1}\). Each averaged deletion-order term of \(Z_M(z)\) contains one two-monomial factor at every remaining order \(j\) of \(M\); its exponent span in \(z\) is \(w_j=|d_j^+-d_j^-|\), where the degrees are measured in the current subtournament of order \(j\). Its center in \(q\)-exponents is \(j-1\).

Each summand of the factorization has intervals of lengths at least \(2j-1\) for \(1\le j\le r-1\), and an extra interval of length at least three. In the \(G_r\) term that extra interval is \([2r-1]_q\), and in the other terms it is \([3]_q\). Treat interval \(j\) as a bin of capacity \(j-1\) in \(z\)-span and the extra interval as one additional bin of capacity one. Also pack the factors of the common \([r]_z\) after any of the indicated splits. Any monomial needs no bin. The lower bound \(2j-1\) on the interval length is strictly greater than the total span in \(q\) of the factors packed into this bin. Multiplying the grouped factors by the interval gives a symmetric unimodal polynomial: its first difference is the positive grouped polynomial minus a translate with disjoint support. Products of such symmetric unimodal polynomials stay symmetric unimodal by the centered-interval expansion.

Our packings leave one interval of length at least \(r\) unchanged. Hence every summand has form \([L]_q K\) with \(L\ge r\) and \(K\) symmetric unimodal, absorbing \(H\) into \(K\). The same-center splits below preserve the summand centers, whose total interval has width \(r/2\) by the factorization. With summand center \(\mu\), its first difference at \(k\) is \(K_k-K_{k-L}\), positive or zero to the left of \(\mu\) and negative or zero to the right, using the midpoint \(k-1/2\). As recalled in the slope-band argument, its successive first differences are nonincreasing whenever \(|k-\mu|\le L/2\). This holds throughout the whole interval of centers. A negative total slope followed by a positive one would have to occur in that interval (in midpoint coordinates), where monotonicity rules it out. The proof allows both parities of the center of \(H\).

## Criterion 1: an induced subtournament with both degrees large

Put \(c=\lceil r/4\rceil\), \(t=\lfloor r/2\rfloor\), and reserve interval \(J=t+1\). Initially assign \(w_j\) to its own interval; the spare capacity there is \(j-1-w_j=2\min(d_j^+,d_j^-)\). Let \(j_1>j_2>j_3\) be the orders at the first three deletions from \(R\), which has size at least \(2c+3\). Since each lost vertex removes at most one from either degree, the spare capacities at these three orders are at least \(2c+2,2c,2c-2\), respectively. Also \(j_i\ge2c+4-i\).

If \(J\) equals one of these orders, the only possibility is \(J=j_3=2c+1\) with \(r=4c\) and \(|R|=2c+3\). In this case \(R\) was regular of degree \(c+1\), and at order \(J\) only the surviving vertices of \(R\) remain. Each surviving degree lies between \(c-1\) and \(c+1\), so \(w_J\le2\). Split \([4c]_z=(1+z^{2c})[2c]_z\). Place the binomial and the displaced \(w_J\) in the spare capacity at \(j_1\), and the interval in the spare capacity at \(j_2\). The loads are at most \(2c+2\) and \(2c-1\).

If \(J\) is distinct from the three recipient orders, then \(w_J\le t\). For \(r<4c\), use
\[
[2t]_z=[t]_z(1+z^t),\qquad [2t+1]_z=[t]_z(1+z^{t+1})+z^t.
\]
In the product branch put the binomial, the displaced \(w_J\), and \([t]_z\) at \(j_1,j_2,j_3\), respectively. The loads fit since \(t\le2c-1\). In the odd monomial branch only \(w_J\) needs moving, and both branches have center \(t\) in \(z\). For \(r=4c\), split \([4c]_z=(1+z^{2c})(1+z)[c]_{z^2}\). Put both binomials at \(j_1\), the displaced \(w_J\) at \(j_2\), and \([c]_{z^2}\) at \(j_3\); the loads are \(2c+1\), at most \(2c\), and \(2c-2\). Thus \(J\) is free in every case and its interval has length at least \(2J-1\ge r\).

## Criterion 2: only one possibly exceptional vertex

Set \(b=\lceil r/2\rceil\), reserve bin \(b+1\) (here bins are indexed by capacity, not interval number), and use bin \(r-2\) for the exceptional vertex. At a nonexceptional deletion with \(s=j-1\), we have \(w_j\le\min(s,2b-s)\) because both restricted degrees are at most \(b\) and sum to \(s\). Use bin \(s\) for \(s\le b\). For \(s>b\), it suffices to pack the entire list of upper bounds \(2b-s\), even if one of them is unnecessary because the exceptional vertex was deleted there. The reserved bin's interval has length at least \(2b+3\).

For \(r=2b\), split \([r]_z=[b]_z(1+z^b)\), adding sizes \(b,b-1\) to the high list \(2,\ldots,b-1\). Put the pairs \((b,2),(b-1,4),(b-1,5),(b-2,3)\) in bins \(b+2,b+3,b+4,b+5\) respectively. The remaining sizes \(6,\ldots,b-3\) fit singly in bins \(b+6,\ldots,2b-3\), with both ranges empty at \(b=8\).

For \(r=2b-1\), split \([r]_z=[b-1]_z(1+z^b)+z^{b-1}\); both branches have the same center. Overestimate the two product-branch spans by \(b,b-1\), which also suffices for the monomial branch. Add them to \(3,\ldots,b-1\). In bins \(b+2,b+3,b+4,b+5\) place \((b-2,4),(b,3),(b-1,5),(b-1,6)\). The remaining sizes \(7,\ldots,b-3\) fit singly in bins \(b+6,\ldots,2b-4\), with both ranges empty at \(b=9\). The size of any exceptional discrepancy is at most \(r-2\). Its bin is distinct from all these allocations. Thus every deletion order meets the common reduction.
