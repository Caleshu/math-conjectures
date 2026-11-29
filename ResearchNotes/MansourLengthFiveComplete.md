# Full length-five 1-Wilf classification

The last candidate pair, 12123 and 12323, is 1-Wilf equivalent. Both count series are $x t^4 C(t)^5$, with $t=x/(1-x)$ and $C(t)=1+t C(t)^2$. The existing lab note derives this series for 12323. Below is a proof for 12123 by successive insertion of the new largest label. Combining the result with the existing finite distinguishing check and four all-length equivalences gives the full length-five classification. The five nonsingleton classes are {11121, 11211, 12111}, {12123, 12323}, {12232, 12322}, {12334, 12345}, and {12342, 12343}. The other 41 patterns are singletons, for 46 classes out of 52 patterns. Literature priority is unverified.

Sources: Mansour's Research Direction 6.6, pp. 302–304, https://www.oreilly.com/library/view/combinatorics-of-set/9781439863343/chapter-71.html. The lab's 12323 derivation, other classes, and finite certificate are at https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/MansourLengthFiveExactlyOnce.md. The related avoidance result for sparse partitions is Theorem 1.1 of Mansour et al., https://doi.org/10.1016/j.disc.2012.06.021. The proof below obtains the avoidance series it needs directly.

## The insertion statistics

A crossing means an order-preserving subsequence of type 1212. Let $w$ be a nonempty restricted growth function (RGF). The eligible gaps of $w$ lie immediately after each position from the first appearance of the largest label onward, including the terminal gap. To form an RGF with a new largest label, insert a nonempty collection of it in those gaps. This decomposition is unique by deleting the entire new block. A gap is tested by counting crossings in the prefix before it. The count is nondecreasing along the gaps. Write $d$ for the number of eligible gaps with no crossing and $e$ for the number of eligible gaps with exactly one crossing.

When the new largest label is inserted, any new occurrence of 12123 ends at one of those copies. An inserted copy contributes as many occurrences as there were crossings in its original gap. Consequently, on inserting into a 12123-avoiding word, avoidance is preserved exactly by using zero-crossing gaps. To create exactly one 12123, use exactly one letter at one of the $e$ one-crossing gaps and any selection of copies at the zero-crossing gaps, including the empty selection. If the old word already has exactly one 12123, insert only at zero-crossing gaps. Every avoider has $d\ge1$, since a crossing before its first maximum could be extended to 12123 by that maximum.

Set $q=1/(1-x)$, $t=q-1=xq$, and $s(u)=x/(1-xu)$. All generating functions count word length by $x$. Use $u^{d-1}$ when $d\ge1$. Number the zero-crossing gaps $1,\ldots,d$. Suppose an insertion using only these gaps starts at gap $i$, in a run of length $r\ge1$. If there is a second nonempty gap $j>i$, the first new-label copy there completes a crossing. Any intervening old letter has an earlier occurrence, since all old labels are already present before or at gap $i$. The new zero-gap count is thus $d'=r+j-i$. When there is no such second gap, the first old crossing is unchanged, and $d'=r+d-i$. If we also insert one copy in a one-crossing gap to create the unique 12123, these formulas for $d'$ still hold when at least one zero gap is used, because the extra copy is after the old first crossing. When there is no zero-gap insertion, $d'=0$.

Define $K$ as the operator for nonempty insertion using only zero gaps. Summing the first-run length yields $s(u)$. In the single-gap case, for every $h=d-i$ from 0 through $d-1$ there is one monomial $s(u)u^h$. In the multi-gap case $h=j-i\ge1$. The second occupied gap contributes $t$ and the remaining $d-j$ gaps contribute $q^{d-j}$. For fixed $h\ge1$ their combined coefficient, including the single-gap case, is
$
1+t\sum_{j=h+1}^{d}q^{d-j}=q^{d-h}.
$
Thus, for any series $A(u)$ with $u^{d-1}$ recording $d$, the operator on the two types of insertion combined is
$
(KA)(u)=s(u)\left[A(1)+\frac{qu}{q-u}\big(A(q)-A(u)\big)\right].
\tag{1}
$
Differences divided by $q-u$ here and below are polynomial operations coefficient by coefficient in $x$.

## Avoiders and the kernel for $K$

Let $Z(u)$ count nonempty 12123-avoiders by $d$. The words on one label are the base $s(u)$, and $Z=s+KZ$. For a more general equation $A=B+KA$, substitution $u=1$ into (1) gives
$
2A(1)=B(1)+qA(q).
\tag{2}
$
Put $c=C(t)$, $U=qc$, and $\rho=xc$. The kernel after multiplication by $(q-u)(1-xu)$ is $q-u+xu^2$, and it vanishes at $u=U$. Using $1-xU=1/c$, the kernel equation gives
$
A(q)=B(U)+s(U) A(1),\qquad s(U)=\rho.
$
Together with (2), this gives
$
(2-q\rho)A(1)=B(1)+q B(U).
\tag{3}
$
These substitutions are valid as formal power series, since at each length all catalytic weights are polynomials and all the substituted series have finite constant terms. For $B=s$, (3) yields $Z(1)=tc$, since $2-q\rho=1+1/c$. Also
$
Z(u)=\frac{x(1+tc)}{1-\rho u}.
\tag{4}
$
Indeed, the numerator of $Z(u)$ over $q-u+xu^2$ is linear in $u$, vanishes at $U$, and $Z(0)=x(1+Z(1))$. The reciprocal of the other kernel root is $xU/q=\rho$.

## Marking eligible second occurrences in an avoider

An avoider contributes to $F(u,v)$ once for each adjacent zero-gap pair $i,i+1$ whose intervening letter is its own second occurrence in the word. The weight is $x^{|w|}u^{i-1}v^{d-i}$. These are precisely the old letters that can generate a new unique crossing when putting one copy of the new maximum at gap $i$ and one at gap $i+1$, before any further copies of that maximum.

The new maximum's second position contributes a new mark exactly when the first run of the new maximum has length at least two. This mark is at $i'=1$, so its $v$ weight is $v^{d'-1}$. Requiring a first run of length at least two instead of at least one shifts the length and $d'$ by one and multiplies its series by $xv$. The one-label base satisfies the same rule. Thus the entire new-mark source is $xvZ(v)$.

For an inherited mark, the new first occupied gap must be $a\le i$, and its first run has length $r\ge1$. This makes the new left exponent $r+i-a-1$, while the new right exponent is $R=d-i$ if the second occupied gap is absent, and $h=j-i$ if it is $j>i$. The left and right choices are independent. The left operator $S$ and right operator $L$ are
$
(SD)(u)=s(u)\frac{D(1)-uD(u)}{1-u},
\qquad L(v^R)=v^R+t\sum_{h=1}^R q^{R-h}v^h\quad(R\ge1).
\tag{5}
$
The sum on the right allows a second occupied gap $j=i+h$, weights its nonempty run by $t$, and lets any later zero gaps carry independent copies. For the mark to survive, the second occupied gap cannot be $i$ or earlier, because its first new maximum closes the zero-gap region. Therefore $F=xvZ(v)+S_uL_vF$.

By (4), $D(v)=xvZ(v)$ is geometric in positive powers of $v$. It is an eigenfunction of $L$ with eigenvalue
$
\lambda=1+\frac{t}{1-q\rho}=1+tc.
$
To verify this, in the coefficient of $v^h$ sum the geometric contributions from $R\ge h$. Since $S$ raises the $x$-order and the marked recurrence has a unique formal solution, $F(u,v)=J(u)D(v)$, where $J=1+\lambda SJ$. The kernel of this scalar equation is $1-(1+x-x\lambda)u+xu^2$, which vanishes at $u=c$. This follows by using $c-1=tc^2$ and $x(1+t)=t$. Evaluating the equation after clearing its denominators, and using the kernel identity $(1-c)(1-xc)=-x\lambda c$, gives $J(1)=c$. Hence $F(1,v)=c x v Z(v)$.

## Counting gaps with exactly one crossing

Let $E(u)$ weight each avoider by its number $e$ of one-crossing gaps and record $d$ as before. An insertion at only one zero gap creates no new crossings whatsoever, so it preserves $e$, with operator $S$ of (5). If two or more zero gaps are used, the earliest crossing uses the new maximum. At its completion there is exactly one crossing precisely when the initial run has length one, the next occupied gap is $i+1$, and the old letter between $i$ and $i+1$ is a marked second occurrence. Otherwise multiple crossings complete at this first crossing position, and there are no one-crossing gaps. In the marked case $d'=2$. The sole crossing lasts until the next inserted maximum, the first old crossing, or the end, whichever comes first. The next inserted maximum always completes another crossing. For $R=d-i$, after the first new maximum at gap $i+1$ the generating multiplier for the number of one-crossing gaps is $q+q^2+\cdots+q^R$. The first such gap always exists and all $R$ remaining old gaps can have extra insertions. The second exists only if the leftmost such gap is empty, and so on. The first two inserted letters themselves contribute $x^2$.

Writing $G$ for the source at $d'=2$, it follows that
$
E=SE+uG,\qquad
G=x^2\frac{q}{q-1}\big(F(1,q)-F(1,1)\big)
=x\big(F(1,q)-F(1,1)\big).
$
Evaluating $L(v^R)$ at $v=1$ gives $q^R$. Thus $F(1,q)=\lambda F(1,1)$, and
$
G=x(\lambda-1)c x Z(1)=x^2 t^2 c^3.
\tag{6}
$
Let $V=C(x)$. The scalar kernel in $E=SE+uG$ is $1-u+xu^2$, which vanishes at $u=V$. Substituting at the root gives $E(1)=V^2G$; explicitly the full equation gives
$
\frac{E(u)}{G}=u+\frac{x(V^2-u^2)}{1-u+xu^2}.
$
This identity is shorthand for multiplication by $G$ on the right. At $u=U$ the denominator is $1-q=-t$, and hence
$
E(1)+qE(U)=G\,U(q+U).
\tag{7}
$

## Exactly one 12123

Let $O(u)$ count the words with exactly one 12123 and $d\ge1$. Inserting a new maximum into a word already having exactly one occurrence contributes $KO$. A new unique occurrence in a formerly avoiding word comes from one letter in one of its $e$ gaps, with optional extra copies in zero gaps. The positive-$d'$ contribution is $xKE$ by the unchanged $d'$ formulas above. The $d'=0$ contribution is $xE(1)$, and no new block can be added to a word with $d=0$ and one occurrence while preserving that count. Thus $P=O+xE$ satisfies $P=KP+xE$, and $P(1)$ is the full exactly-once series. Equations (3), (6), and (7) give
$
P(1)=\frac{xG U(q+U)}{2-q\rho}
=xG q^2c^2=x t^4c^5.
$
Here $U=qc$ and $2-q\rho=(1+c)/c$. This completes the all-length proof.

An independent implementation of the finite recurrences in these sections reproduces the known 12123 counts, then agrees with the 12323 formula through length 20, giving 33,728,718,755 at length 20. A separate literal five-index enumeration gives 436 words of length eight with exactly two 12123 occurrences and 435 with exactly two 12323 occurrences. The two-count difference does not affect the one-count classification.

The [insertion recurrence checker](./check-mansour-12123-insertion.cjs) also passes for every length through 30, with common count 195,027,920,491,033,033 at length 30. The [literal index scanner](./check-mansour-final-pair.c) checks both counts through length 13 and returns 696,130 for each at length 13.
