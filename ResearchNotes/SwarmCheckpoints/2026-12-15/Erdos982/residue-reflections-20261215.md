# Reflection counts in a residue field

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private finite proof, 15 December 2026. This strengthens the arithmetic bounds in midpoint-labels-20261215.md. It concerns [Erdős 982](https://www.erdosproblems.com/982) and the stronger Fishburn sum bound. No rational approximation is used.

**Simplification of the real-label step.** Real midpoint labels from the earlier note already imply a separating partition. Select a satisfied linear equation for each tie and solve the rational homogeneous system for a nonconstant rational solution. Clear denominators, subtract one entry, and divide by the gcd. Tied target labels have the same parity, so there is a nontrivial partition with no mixed distances. The earlier median calculation retains the additional information about the particular original labels. The new point here is to work directly in an odd residue field, where an arithmetic progression need not lift.

## 1. Statement

Let \(S\) be \(n\ge2\) plane points with no three collinear, and set \(T(S,S)=\sum_{p\in S}D_S(p)\) for the sum of the numbers of distinct positive distances. Suppose every subset of size at least two can be given nonconstant labels in a field of fixed prime characteristic \(p\) such that
\[
 |u-x|=|u-y|\ \Longrightarrow\
 c_x=c_y\quad\text{or}\quad c_x+c_y=2c_u . \tag{1}
\]
Only the points of the subset need to be considered when labelling it.

* If \(p>n\), then \(T(S,S)\ge n^2/2\).
* If \(p\ge5\) and \(2p\ge n\), then \(T(S,S)\ge\binom n2\).

For \(p>n\) the possible case \(p=3\) is immediate at \(n=2\). The field may be an extension of its prime field. Compose the labels with a linear form on their finite-dimensional span over \(\mathbb F_p\) that is nonzero on some difference, to reduce to labels in \(\mathbb F_p\). This preserves the implications, even if some labels merge.

We prove stronger single-step estimates below, including a direct descent when one label carries at least half the points. They apply to any nonconstant labelling satisfying (1) for \(p\ge5\).

## 2. Two counts and the large label case

Let \(S_i\) be the points of label \(i\) with \(a_i=|S_i|\), using zero weights on missing labels. As before \(T(X,Y)\) denotes the corresponding sum for pins in \(X\) and targets in \(Y\). Each pair can be equidistant from at most two pins by noncollinearity. A class of \(k\) targets loses only \(k-1\le\binom k2\) values in merging. Hence
\[
 T(S,Y)\ge |Y|(n-|Y|).
\]
Each distance class at a pin of label \(i\) either stays within one label or joins two different labels \(j,2i-j\), both different from \(i\). Denote the total number doing the latter by \(K\). Then
\[
 T(S,S)=\sum_i T(S,S_i)-K. \tag{2}
\]

Choose any nonempty label, translated to 0. Write \(A=S_0,\ a=a_0,\ B=S\setminus A,\ b=|B|\). At pins in \(A\), mergers are at most \(\sum_{i\ne0}a_i a_{-i}\), since they require pairs of opposite labels and each unordered target pair has at most two pins. At a pin of label \(i\ne0\), a merged class contains a target of label outside \(\{0,i,-i\}\). Indeed the only obstruction would be merging labels \(0,-i\), requiring \(3i=0\). Charge one such target to each merger at that pin. Therefore
\[
 K\le \sum_{i\ne0}a_i a_{-i}
       +\sum_{i\ne0}a_i(b-a_i-a_{-i})
     = b^2-\sum_{i\ne0} a_i^2.
\]
Substitution in (2) yields the useful inequality
\[
 T(S,S)\ge T(S,A)+ab. \tag{3}
\]

Suppose \(a\ge b\). Put \(U=T(A,A)\). At outside pins at most \(U\) equal target pairs from \(A\) are available, since the internal pins already use at least \(a(a-1)-U\) pairs and the total quota is \(a(a-1)\). Thus Cauchy–Schwarz gives
\[
 T(S,A)\ge U+\frac{(ab)^2}{ab+2U}.
\]
The second term at \(U=a^2/2\) is \(ab^2/(a+b)\ge b^2/2\), and the full right hand side is increasing for \(U\ge a^2/2\). Consequently
\[
 T(S,S)\ge n^2/2-\max(0,a^2/2-U). \tag{4}
\]
Both asserted sum bounds pass from \(A\) to \(S\). This also shows that in a minimal failure of either sum bound no nonconstant labelling (1) can have a label of weight at least \(n/2\).

## 3. A weighted reflection inequality for proper support

For the moment let \((a_i)_{i\in\mathbb F_p}\) be nonnegative integer weights, not all zero, with **proper** support. Write
\[
 E(a)=\sum_i a_i\sum_j(a_j-a_{2i-j})_+,\qquad Q(a)=\sum_i a_i^2.
\]
Here \(x_+=\max(x,0)\). At a pin of label \(i\) the number of mergers is at most half of \(n-a_i-\sum_j(a_j-a_{2i-j})_+\) by pairing labels under reflection. By (2) this gives, for the geometric application,
\[
 T(S,S)\ge n^2/2+(E(a)-Q(a))/2. \tag{5}
\]
Inequality (5) also holds with full support.

Translate a largest weight \(a\) to 0 and put \(b=\sum_{i\ne0}a_i\). We prove
\[
 \begin{cases}
 E(a)-Q(a)\ge0,& a\le b,\\
 E(a)-Q(a)\ge-(a-b)a,& a>b .
 \end{cases} \tag{6}
\]
The second line will be used for the residual weights of a full support labelling.

For a set \(F\) of residues put \(m_i(F)=|F\setminus(2i-F)|\). Every nonempty proper \(F\) has at most one perfect reflection centre, meaning \(m_i(F)=0\). Otherwise composition would give a nonzero translation preserving \(F\), impossible in the prime cyclic group. Also \(m_i(F)\) has the parity of \(|F|-\mathbf1_{\{i\in F\}}\), by the paired elements under reflection.

Let \(c\) be the largest weight outside 0, allowing 0, and \(u=a-c\). Form the nested sets \(F_k=\{i:a_i\ge k\}\), \(1\le k\le a\). The last \(u\) are the singleton \(\{0\}\). The identities
\[
 E(a)=\sum_{k,l}\sum_{i\in F_l}m_i(F_k),
 \qquad Q(a)=\sum_{k,l}|F_l\cap F_k|
\]
follow by counting integer layers. For \(F\) of size at least two let \(t(F)=\mathbf1_{\{m_0(F)=0\}}\).

**Layer comparison.** For two of the nonsingleton sets \(D\subseteq F\), \(d=|D|,\ f=|F|\), including equality, we have
\[
 \sum_{i\in F}m_i(D)+\sum_{i\in D}m_i(F)-2d
 \ \ge\ (f-2)t(D)+(d-2)t(F). \tag{7}
\]
Indeed each sum separately is at least \(d\). On the \(d\) elements of \(D\), for either reflected set an even size forces at least one miss per centre there, and an odd size gives at least \(2(d-1)\) misses in total. If \(t(D)=1\), then \(d\) is odd, every nonzero element of \(D\) misses at least two, and every element of \(F\setminus D\) misses at least one. This improves the first sum to \(2(d-1)+f-d=d+f-2\). If \(t(F)=1\), every nonzero element of \(D\) misses at least two on \(F\), improving the second sum to \(2(d-1)\). Both improvements hold simultaneously.

Write \(W=\sum_{k\le c}m_0(F_k)\), \(J=\sum_{k\le c}t(F_k)\). Summing (7), with the diagonal halved as usual for unordered pairs, gives a total contribution at least \((b-c)J\) from the nonsingleton block to \(E-Q\), since \(\sum_{k\le c}(|F_k|-2)=b-c\). Each singleton layer paired both ways with \(F_k\) contributes \(|F_k|-3+m_0(F_k)\). The singleton block loses \(u^2\). Thus
\[
 E-Q\ge -u^2+u(b-2c+W)+(b-c)J. \tag{8}
\]
Here \(J\ge\max(0,c-W)\). When \(a\le b\), \(b-c\ge u\), and the right hand side is at least \(u(b-a)\ge0\). When \(a>b\), use \(J\ge c-W\) to obtain \((b-a)(a-W)\ge-(a-b)a\). This proves (6).

Equations (4)–(6) already prove the first statement by induction on subsets. No lifting to characteristic zero was needed.

## 4. Full support with a singleton

In the full support case assume the largest weight is strictly below \(n/2\), by (4). If there is a singleton class, subtract 1 from each weight to get a proper-support vector \(r_i=a_i-1\). Write \(N=\sum_i r_i=n-p\). For the nonempty layers \(G_k=\{i:r_i\ge k\}\) put \(s_k=|G_k|\). Subtracting the uniform weight preserves all positive differences in \(E\), so
\[
 E(a)-Q(a)+n=E(r)-Q(r)+\sum_k s_k(p-s_k-1). \tag{9}
\]
Indeed \(\sum_i m_i(G_k)=s_k(p-s_k)\), since for each \(j\) the point \(2i-j\) runs through the group exactly once. Also \(Q(a)=Q(r)+2N+p\).

All terms of the last sum in (9) are nonnegative. If \(r\) is zero or has no strict majority, (6) suffices. Otherwise let \(h\) be its largest weight and \(v=N-h<h\). The assumption on \(a\) gives \(h-v<p-2\), so \(h-v\le p-3\). Then
\[
 \sum_k s_k(p-s_k-1)\ge\sum_k(p-s_k-1)
  =(p-2)h-v\ge(p-3)h\ge(h-v)h .
\]
By the second line of (6) this compensates the possible loss in (9). In every case (5) proves the Fishburn sum bound.

## 5. All weights at most two

At internal pins of any label \(j\), the targets in that label stay separate from all other labels. On any external distance class at most two labels can occur. Consequently, writing \(U_j=T(S_j,S_j)\),
\[
 T(S,S)\ge\sum_j U_j+\tfrac12\sum_j T(S\setminus S_j,S_j)
 \ \ge\ \tfrac12(n^2-Q(a))+\tfrac12\sum_j U_j .
\]
The second step uses the pair quota as in §2, giving \(T(S\setminus S_j,S_j)\ge a_j(n-a_j)-U_j\). When \(a_j\le2\) for all \(j\), \(U_j=a_j(a_j-1)\), proving \(T(S,S)\ge\binom n2\).

For \(n\le2p\) a full support vector either has a singleton or consists of all twos. This completes the induction for the second assertion. \(\square\)

## 6. Consequences

The same proof shows that any inclusion-minimal failure of \(T\ge\binom n2\) admitting (1) nontrivially over \(\mathbb F_p\), \(p\ge5\), must use **every** residue at least twice, some at least three times, and none at least half the points. Thus its order exceeds \(2p\). This applies separately to every nonconstant linear image of labels from an extension field.

If squared distances up to one common factor have the form
\[
  (x_i-x_j)^2+d(y_i-y_j)^2
\]
over a field with a discrete valuation of residue characteristic \(p\ge5\) and \(v(d)\) odd, the labels exist on every subset. The smaller valuation of the two pure terms is always unique by parity. At the global minimum on the subset it comes from the same coordinate for every minimising pair. Translate that coordinate by a sample value and divide by a difference attaining its least valuation. The resulting residues are nonconstant. Dividing squared distances by the square of the same difference and also by \(d\) when using the second coordinate gives reduced squared differences of the labels. Equality entails (1).

In particular, for **rational normalised squared distances** take two vertices to \((0,0),(1,0)\) by similarity. Let \(H\ne0\) be the height of a third. Then \(d=H^2\) is rational, all first coordinates are rational and all heights are rational multiples of \(H\), by subtraction and polarization of squared distances. If a prime \(p\ge5\) has odd exponent in \(d\), the Fishburn sum bound holds when \(n\le2p\) and the stronger \(n^2/2\) bound when \(n<p\). These are intrinsic criteria, since changing the reference triangle scales \(d\) by a rational square. They are separate from the dyadic sufficient conditions in partitions-20261215.md.

Even if no arithmetic model is known, this yields a combinatorial test for the exact tie system on a set. For every prime \(p\ge5\) with \(2p\ge n\), any inclusion-minimal failure of Fishburn has only constant solutions of the simultaneous equations
\[
 (c_x-c_y)(c_x+c_y-2c_u)=0
\]
over \(\mathbb F_p\), one equation per tied pair. This concerns a minimal failure of the sum bound, which need not itself violate the maximum bound.

The argument does not address arbitrary real coordinates, or the remaining full-support distributions of smaller odd residue characteristics. It also does not assert the stronger \(n^2/2\) bound in the presence of a full set of labels. Regular odd polygons show why those cases need care.
