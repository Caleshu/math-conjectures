# Five copies of each letter

**Theorem.** For every tournament \(T\) and every alphabet size, the Bressoud–Goulden tournamented major-index enumerator is symmetric and unimodal if each letter has multiplicity five. This proves the five-copy case at every size. The [unrestricted major-index question](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open.

Use the [paired deletion formula](EqualMultiplicityThreeFour.md#the-paired-deletion-formula), based on [Bressoud–Goulden, §3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15) and the opposite-orientation pairing in [Cinna Davis's note](https://github.com/1337isnot1337/solved-conjectures/blob/bfc20a1c818b1006dc65426ec6e9e1e0dbd86c4a/research/bressoud-goulden/common-multiplicity.md). The latter gives common multiplicities two and at least ten. This proof adds five to the [earlier three- and four-copy cases](EqualMultiplicityThreeFour.md).
[Cinna Davis's earlier public proof](https://github.com/1337isnot1337/solved-conjectures/blob/0f6b4011112334b0585ec94b3427da9fb4ca5376/research/bressoud-goulden/repeated-common.md) also covers five copies as part of the all-equal-count theorem.

## A height-four Gaussian lemma

For \(b\ge0\), write \(G_b={b+4\brack4}_q\). If \(0\le s\le b\), the product \(H=(1+q^s)G_b\) is symmetric, with center \(2b+s/2\). For odd \(s\) it is unimodal. For even \(s\), its even and odd coefficient subsequences are each unimodal and symmetric about the same center (in the original exponent coordinate). The latter conclusion cannot in general be strengthened to ordinary unimodality: for \(b=s=10\) the first difference at degree 25 is \(-2\).

Here is a coefficient proof. Extend all coefficients by zero. Let \(Q(n)=[q^n]\bigl((1-q)(1-q^2)(1-q^3)\bigr)^{-1}\), and write \(g_k=[q^k]G_b\). Set \(R(z)=g_{2b-z}-g_{2b-z-1}\) for \(0\le z\le b\). If \(\epsilon=z\bmod2\), then
\[
R(z)=Q\bigl(b-(z+3\epsilon)/2\bigr)-Q(b-z-1).
\]
Indeed, in \((1-q)G_b\) the constant term and single subtractions of the Gaussian numerator are the only terms contributing up to \(2b\). The unsubtracted term counts solutions of \(2A+3C+4E=2b-z\); put \(C=2C'+\epsilon\). The four subtractions combine using \((1+q+q^2+q^3)/(1-q^4)=1/(1-q)\).

For \(n\ge-1\), \(Q(n)\) is the nearest integer to \((n+3)^2/12\). The six initial values are \(1,1,2,3,4,5\) at \(0,\ldots,5\), with \(Q(-1)=0\); the generating function gives \(Q(n+6)-Q(n)=n+6\) for \(n\ge0\). The rounding error is between \(-1/3\) and \(1/4\) by the residues of squares modulo 12. If \(v=w+2\ell>w\ge0\) and \(v+w\le b\), substituting the quadratics into \(R(v)-R(w)\) gives
\[
\frac{\ell}{12}\bigl(2b-3(v+w)/2+2+3\epsilon\bigr)>\frac16,
\qquad \epsilon=w\bmod2.
\]
All four \(Q\) arguments are at least \(-1\). Their errors can reduce this difference by at most \(7/6\). The integer \(R(v)-R(w)\) is therefore nonnegative.

For odd \(s\), first differences of \(H\) are nonnegative through \(2b\) by ordinary Gaussian unimodality. At degree \(2b+t\), \(1\le t\le\lfloor s/2\rfloor\), the difference is \(R(s-t)-R(t-1)\). These offsets have equal parity, are strictly ordered, and sum to \(s-1\). For even \(s\), take two-step differences instead. They are nonnegative through \(2b\). At \(t=1\), if this is within the lower half, the unshifted Gaussian contributes zero by symmetry and the shifted Gaussian contributes nonnegatively. For \(2\le t\le s/2\), the difference is
\[
R(s-t)-R(t-2)+R(s-t+1)-R(t-1).
\]
Both pairs satisfy the offset inequality. Symmetry completes the proof.

## Applying the lemma

At deletion stage \(j\), take \(b=5(j-1)\) and \(s=5|d^+-d^-|\le b\). For even \(s\), the lemma expresses the factor, including its monomial, as a nonnegative sum of centered step-two intervals. Products of centered step-two interval sums have the same property. At stage \(j=2\), the shift is five, so the factor is ordinary unimodal of odd degree, with an ordinary centered-interval decomposition in which every interval has even length. The identity \([2u]_q=(1+q)[u]_{q^2}\) turns each product of such an interval and the step-two interval sums into an ordinary centered interval sum. The other odd-shift factors are already symmetric unimodal. The deletion products therefore are unimodal with a common center, so their sum is unimodal. For one letter the enumerator is \(1\).

The same proof allows every width \(b\) to be increased by a fixed nonnegative integer \(B\). This gives a family with one exceptional count. Let \(O\) denote the ordinary five-copy letters, \(x\) the letter with count \(a\), and \(t_i=d^+_{T[O]}(i)-d^-_{T[O]}(i)\). Put \(\eta_i=1\) for \(i\to x\), and \(\eta_i=-1\) otherwise. Group the last-occurrence formula by the set \(P\subseteq O\) preceding \(x\), with \(S=O\setminus P\) and \(p=|P|\). Each group is a monomial shift of the product of the paired polynomial on \(P\), the Gaussian \({5p+a-1\brack a-1}_q\), and the paired polynomial on \(S\) with width offset \(5p+a\). The monomial exponent is \(5e(S,P)+5e(x,P)+a e(S,x)\), where \(e\) counts directed edges between the indicated sets. Its doubled center, after collecting the cross edges, is
\[
25\binom{|O|}{2}+5a|O|+a\sum_{i\in O}\eta_i-\sum_{i\in P}(5t_i+(5+a)\eta_i).
\]
Thus if \(5t_i+(5+a)\eta_i=0\) for all \(i\), the groups share a center and the full polynomial is unimodal. For example, take two regular tournaments \(A,B\) of the same odd order \(h\ge3\), orient their cross edges and the edges to \(x\) as \(x\to A\to B\to x\), and use \(a=5(h-1)\). The ordinary imbalances \(h\) on \(A\) and \(-h\) on \(B\) give the required condition. This does not handle a general unequal profile.

An independent exact coefficient check tested every shift through width 110, covering 1,030,316 first- or two-step differences. The proof does not rely on this check.
