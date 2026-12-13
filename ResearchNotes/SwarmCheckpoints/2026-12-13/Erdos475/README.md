# Erdős #475. Partial reductions and an alternating construction

Private working draft, 13 December 2026. This note does not settle the question for every prime.

## Statement and scope

Write \(p\) for a prime and \(A\subset\mathbb F_p\setminus\{0\}\) for a set of \(n\) distinct residues. Put \(s_j=\sum_{i=1}^j a_i\) for an ordering of \(A\), and put \(s_0=0\). [Problem 475](https://erdosproblems.ai/problems/475) asks for pairwise distinct \(s_1,\ldots,s_n\). Thus \(s_0\) is excluded. A collision means a zero-sum interval starting at an index at least 2. For example, modulo 7 the word \((1,6,2)\) has running sums \((1,0,2)\). It meets the stated condition but fails the stronger one that also includes \(s_0\).

If \(T=\sum A=0\), the final point is zero. For \(n>0\), validity is then equivalent to a simple directed cycle whose displacements are \(A\). Its vertices \(s_0,\ldots,s_{n-1}\) are distinct. All cyclic rotations of its word are valid. When \(T\ne0\), requiring all \(s_0,\ldots,s_n\) distinct is the stronger path condition often associated with Alspach. One can equivalently impose that only the initial and final sums may agree, across both cases of \(T\). The reduction below gives the condition in the problem and does not claim that strengthening.

## Reduction to zero total at the same size

Assume \(p\) odd and \(n\ge2\). If \(T\ne0\), seek \(a\in A\) with \(z=a-T\) outside \(A\cup\{0\}\). Given such a choice,
\[
B=(A\setminus\{a\})\cup\{z\}
\]
is a zero-total set of size \(n\). Rotate a valid cycle for \(B\) to start with \(z\), then replace that initial \(z\) by \(a\). Every nonempty running sum has increased by \(T\), preserving distinctness.

If no such choice exists, each occupied element in the list \(T,2T,\ldots,(p-1)T\) forces its predecessor to be occupied, except at the first position. Consequently \(A=\{T,\ldots,nT\}\), and \(n(n+1)/2=1\pmod p\). Thus \((n-1)(n+2)=0\pmod p\), giving \(n=1\) or \(n=p-2\). The latter set omits one element of \(\mathbb F_p^\times\). Delete that element from the start of a rotated cycle for the full set, constructed below. The remaining word is a simple path. Empty sets, singletons and \(p=2\) are immediate.

## A sufficient condition from two alternating sequences

Let \(p=2m+1\). Take a nonempty zero-total set and multiply by a nonzero scalar, then take signed representatives in \([-m,m]\). Negate them all if necessary so the largest absolute value \(b\) occurs as \(-b\). Reserve \(-b\) and divide the remaining terms into two sequences \(X,Y\), each starting positive if nonempty, alternating in sign and strictly decreasing in absolute value. If this division is possible, use the word
\[
X,\ -b,\ \operatorname{reverse}(Y).
\]

The nonempty prefixes of a strictly decreasing alternating sequence starting positive have sums in \([1,m]\). Every nonempty contiguous sum has the sign of its first term, by pairing successive terms. Thus those prefix sums are distinct. For the displayed word, the vertices other than its last vertex 0 are the nonempty prefix sums of \(X\) and the negatives of the nonempty prefix sums of \(Y\), using the total-zero condition in the field. These two lists lie in disjoint halves of \(\mathbb F_p^\times\). This includes the cases of an empty sequence. Undo the chosen scalar to obtain a valid word of the original set.

Here is an exact test for the division. Scan levels \(m,m-1,\ldots,1\), with a level containing either both signs, one sign or no element. Maintain the excess \(D\) of single positive signs over single negative signs encountered, initially zero. A double level requires \(D=0\) just before it. A single level updates \(D\) and requires \(|D|\le1\). Empty levels have no effect.

To verify the test, imagine that one sequence initially expects a positive sign and the other expects a negative sign. The latter takes the reserved \(-b\) first and then expects a positive sign. Each sequence switches its required sign after each assignment. The number of sequences expecting a positive sign is \(1-D\). A double level needs one of each expectation and leaves that number unchanged. A single level takes one available sequence expecting the appropriate sign. These rules are both necessary and sufficient for this construction.

## Zero-total sets with at most four unpaired elements

Call an element unpaired when its negative is absent. The unpaired subset \(C\) itself has total zero. In odd characteristic it cannot have size 1 or 2.

* If \(C\) is empty, all levels are double or empty. This includes the full set.
* If \(|C|=3\), scale one member to \(1\). The other two have sum \(-1\). Their signed representatives must sum to \(-1\) as integers, because their absolute values are different and at most \(m\). Their sum has absolute value at most \(2m-1=p-2\). They have opposite signs and consecutive magnitudes, both exceeding 1. In descending order they leave \(D=0\), and the singleton of magnitude 1 is last.
* If \(|C|=4\), split its members into two pairs. Neither pair has sum zero. Scale the first sum to \(1\), so the other becomes \(-1\). By the same argument each pair consists of opposite signs with consecutive magnitudes. The two pairs of magnitudes are disjoint. Each therefore restores \(D=0\) without any intervening double level.

The test is unchanged by a global negation. This proves the construction for all these sets without a cutoff on \(p\).

It follows that the original question holds for **all sets with at most two unpaired elements**. The one-element replacement in the reduction can increase the number of unpaired elements by at most two. Also the question holds for **all sets of size at least \(p-5\)**, because any zero-total set of that size has at most four unpaired elements, each requiring a different omission from the full set. These are sufficient families only.

## Limitation

Modulo 11, \(A=\{1,3,4,5,9\}\) passes the problem in the displayed order, with sums \(1,4,8,2,0\). The alternating test fails for every nonzero scalar. In fact \(A\) is the set of nonzero quadratic residues, so there are just two dilates, \(A\) and \(-A\). Magnitudes 5 and 4 have the same sign in either dilate. This rules out using the test alone as a general proof.

## A separate necessary condition on patterns

Let \(Z\) be the zero-one matrix with a row for each zero-sum subset, on the \(n\) labels. If its rank over \(\mathbb F_p\) equals its rank \(r\) over the rationals, choose an \(r\)-row and \(r\)-column minor invertible modulo \(p\). Lift the free coordinates of the actual labels to integers and solve these rows for the pivot coordinates over the rationals. Cramer's rule gives denominators prime to \(p\), so reduction recovers the given labels. All the rows vanish rationally since the selected rows have full rational rank. No nonzero label or difference of two distinct labels can vanish, and no additional subset sum can vanish, since each would then vanish modulo \(p\). Clear denominators and apply [Kravitz, Theorem 1.3](https://arxiv.org/abs/2407.01835) over the integers. Every forbidden interval modulo \(p\) is forbidden in the lift. This proves validity.

Consequently a counterexample requires \(p\) to divide the gcd of all nonzero rational-rank minors of \(Z\). In particular \(p\le (r+1)^{(r+1)/2}/2^r\), by bordering a zero-one minor with a leading row and column of ones, replacing its original block \(B\) by \(\mathbf1-2B\), subtracting the first row from the others, and applying Hadamard's inequality. This is a size-dependent filter and leaves the general case unresolved.

## Verification and context

Run `python3 -B verify.py` in this directory without optimization. The script checks the construction against the literal partial-sum predicate for every subset at primes up to 17 and checks the limitation example. The proofs above do not use numerical extrapolation.

[Pham and Sauermann](https://arxiv.org/abs/2602.15797) with earlier work cover all sufficiently large primes. [Kuang and Wang, October 2026](https://arxiv.org/abs/2610.34424) state a large-set result with an absolute unspecified lower threshold in finite abelian groups. [Their December preprint](https://arxiv.org/abs/2612.02209) states a large-set result for finite groups. These statements do not supply an explicit residual list verified here.
