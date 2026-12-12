# Three and four copies of each letter

**Theorem.** For any finite tournament \(T\) on \(r\) letters, the tournamented major-index generating polynomial with exactly \(a\) copies of each letter is symmetric and unimodal when \(a=3\) or \(a=4\). This is an all-orders result for these two profiles. It does not settle the conjecture for arbitrary multiplicities.

The statistic sums the binary major indices obtained by restricting the word to each pair of letters, with each pair ordered by the tournament. See [Bressoud–Goulden, §3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15). The opposite-orientation pairing used below also appears in [Cinna Davis's equal-multiplicity note](https://github.com/1337isnot1337/solved-conjectures/blob/bfc20a1c818b1006dc65426ec6e9e1e0dbd86c4a/research/bressoud-goulden/common-multiplicity.md), which gives the cases \(a=2\) and \(a\ge10\). The [unrestricted question](https://github.com/1337isnot1337/solved-conjectures/issues/1263) remains open.
[Cinna Davis's earlier public proof](https://github.com/1337isnot1337/solved-conjectures/blob/0f6b4011112334b0585ec94b3427da9fb4ca5376/research/bressoud-goulden/repeated-common.md) also covers three and four copies as part of the all-equal-count theorem.

## The paired deletion formula

Let \(B_T(z)\) enumerate permutations of the vertices by backward-edge count. For a fixed order of last occurrences, the reference transitive orientation gives the Gaussian factors from the last-occurrence formula in §3. In a binary subword ending in its later letter, reversing the reference orientation adds the count of the earlier letter: with \(y_k\) the indicator of the later letter and binary length \(M\), the change is \(\sum_{k<M}k(y_{k+1}-y_k)=My_M-\sum_k y_k\). Thus for common multiplicity \(a\) the Gaussian product is independent of the order, and the enumerator is
\[
B_T(q^a)\prod_{j=2}^r G_j(q),\qquad G_j(q)={aj-1\brack a-1}_q.
\]
For \(B_T\), average the recurrences obtained by specifying the first and the last vertex, then recursively expand in deletion orders. Deleting a vertex when \(j\) vertices remain supplies the factor
\[
G_j(q)(q^{a d^+}+q^{a d^-})/2.
\]
Each factor has center \(a^2(j-1)/2\), so every product has the same center. Up to a monomial and a scalar it is \(G_j(q)(1+q^s)\), where \(s=a|d^+-d^-|\le a(j-1)\). Products of nonnegative symmetric unimodal polynomials are symmetric unimodal: decompose each polynomial into a nonnegative sum of nested intervals with the same center and convolve. Sums with a common center preserve the property as well.

## Three copies: retain the two-vertex factor

Write \(b=3(j-1)\); let \(L\) and \(E\) be the odd and even numbers among \(b+1,b+2\). With \([u]_q=1+q+\cdots+q^{u-1}\),
\[
G_j(q)=[L]_q[E/2]_{q^2}.
\]
The factor \(D_j=[L]_q(1+q^s)\) is symmetric unimodal, since the two shifted intervals overlap (\(s\le b<L\)). The other factors combine as \(Q(q^2)\) for a symmetric unimodal \(Q\). At the two-vertex stage \(D_2=[5]_q(1+q^3)\) has odd degree, so its nested intervals have even lengths. For each such interval, \([2u]_q Q(q^2)=(1+q)[u]_{q^2}Q(q^2)\) repeats each coefficient of the symmetric unimodal product \([u]_z Q(z)\) twice. After the interval shifts, all these products have a common center. Hence \(D_2Q(q^2)\) is symmetric unimodal, and so is each full deletion product. For \(r=1\) the polynomial is \(1\).

## Four copies: check each shifted Gaussian directly

Set \(b=4(j-1)\), \(s=4|d^+-d^-|\), \(G={b+3\brack3}_q\), and \(K=(3b+s)/2\), an even integer. By symmetry it suffices to check the first differences of \(G(1+q^s)\) through \(K\). Let \(p(t)\) count pairs of nonnegative integers with \(2u+3v=t\), and define \(f(t)=\max(0,\lfloor(t+1)/2\rfloor)\); put \(p(t)=0\) for negative \(t\). For \(0\le k\le2b\), expanding the Gaussian numerator gives
\[
[q^k](1-q)G=p(k)-f(k-b).
\]
Indeed the three single subtractions combine as \((1+q+q^2)/((1-q^2)(1-q^3))=1/((1-q)(1-q^2))\), and the first double subtraction has degree \(2b+3\). Counting \(v\) by parity gives \(p(t)=\lfloor t/6\rfloor+1\) for even \(t\ge0\), and \(p(t)=\lfloor(t+3)/6\rfloor\) for odd \(t\ge0\). In particular \(p(t)\ge(t-1)/6\).

For \(0\le k\le3b/2\) the first difference of \(G\) is nonnegative: below \(b\) there is no subtraction, and above it the displayed formula gives a lower bound \((3b-2k-4)/6\ge-2/3\), which suffices by integrality. The same holds at \(k-s\) in this range. For \(3b/2<k\le K\) both \(k\) and \(k-s\) lie in \([0,2b]\). If \(k-s<b\), the first difference of \(G(1+q^s)\) is bounded below by \((3b-k-s-5)/6\ge-5/6\), since \(K+s\le3b\). If \(k-s\ge b\), bounding both subtractions by their floor arguments gives \((2(K-k)-4)/3\), greater than \(-1\) for \(k<K\). At \(k=K\), both \(K\) and \(K-s\) are even, so each floor saves \(1/2\), improving the lower bound to \(-1/3\). Every first difference through the center is therefore nonnegative. The paired deletion formula completes the proof.

As a separate finite check, direct enumeration of the binary major-index sums on both three-vertex tournament types gave unimodal symmetric coefficient vectors (1,680 words per type at three copies; 34,650 at four). The proofs above do not depend on these tests.
