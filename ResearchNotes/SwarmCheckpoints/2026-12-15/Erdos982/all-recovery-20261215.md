# Exact recovery of a whole hypothetical counterexample

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026, extending tie-recovery-20261215.md. See all-jacobian-20261215.md for notation. This is an all-order reduction of [Erdős 982](https://www.erdosproblems.com/982), without proof of the unrestricted threshold.

## 1. Statement

Suppose \(P\) has \(n\ge3\) distinct points in the real plane, no three collinear, with every pin seeing fewer than \(\lfloor n/2\rfloor\) distinct positive distances. Fix any two points at \((0,0),(1,0)\) by a similarity. Use the full list of equal-leg triples of the original set. Let \(h\) denote the nullity of its Jacobian before fixing the two points.

**Theorem.**
* Some at most \(144\sqrt n\) further points determine every coordinate by rational operations using that list. One may use at most \(2(1+\log_2 n)\) simultaneous rounds of reconstruction.
* Over the field generated over \(\mathbb Q\) by some \(h-4\) of the normalized scalar coordinates, the entire normalized coordinate field has degree at most
\[
                  \min\{2^{2n-h},\,2^{19000\sqrt n}\}.               \tag{1}
\]
In particular for \(n\ge24\) the number of scalar generators used in the base field is at most \(54+9\log(n/6)\), by the second bound of all-jacobian-20261215.md. These scalar generators need not be algebraically independent.

The reconstruction has two features. First, on a large portion of any set of as yet unknown vertices the equations can be kept among that portion and the known vertices. Second, after substitution the degrees of the equations grow, but nearly all independent equations on earlier variables can be taken from earlier rounds. This prevents an extra factor \(\log n\) in the exponent in (1).

## 2. Retaining enough directions within a stage

At some stage let \(F\) be the known points, starting with the two prescribed ones. There are \(k=n-|F|>0\) others. We will select a set \(B\) of at least \(k/2\) of these, to work with equations supported on \(F\cup B\). Always use the **original** weights \(2/m_r\) on equal-leg rows, even after deleting points.

If \(k\ge64\), initialize \(B=P\setminus F\). While some \(i\in B\) has weight less than \(k/12\) off some line of directions in the rows currently supported in \(F\cup B\), discard it from this stage, recording the line. Use the blocks in §1 of all-jacobian-20261215.md for these directions. Discarded points will be available at later stages.

If \(r\) points are discarded, count all original rows pinned at these points. The weight is at least \(rn/2\). For the \(j\)-th discarded point, among the rows still present at its removal, those in its recorded direction have disjoint pairs of targets and weight at most \((n-j)/2\). All off-line rows present there have weight less than \(k/12\). Any row pinned at one of the discarded points and missing when that point was removed must have lost a target earlier. Assign such a row to the first of its discarded targets. At this first removal the row was present. Its weight either belongs to the off-line allowance at this target, or belongs to rows with one specified pin on the line through the target in the recorded direction. There can be only one such pin, by noncollinearity, and the total at one pin involving a single target is less than 2. Hence
\[
       \frac{rn}2\le \sum_{j=1}^r\frac{n-j}{2}
                           +r\left(\frac{k}{12}+2\right).
\]
Thus \(r\le k/3+7\le k/2\). In the retained set the local off-line weight is at least \(k/12\) at every point of \(B\).

With \(F\) fixed, the Jacobian of the equations on \(F\cup B\) restricted to \(B\) has nullity at most
\[
                     9|B|\frac{4}{k/12}\ \le\ 432                   \tag{2}
\]
by (6)–(7) of all-jacobian-20261215.md. If \(k<64\), take all the remaining points for \(B\). The trivial \(2k\) bound suffices in (2). In this way the stages \(B_1,\ldots,B_L\) exhaust the points other than the two prescribed ones, with \(k_i\le n2^{-(i-1)}\) before stage \(i\), and \(L\le 1+\log_2 n\).

## 3. Two rounds at one stage

For \(k\le1600\) take all of \(B\) as additional known points, costing at most \(40\sqrt k\). Otherwise the following two rules suffice to recover \(B\) from \(F\) and at most \(42\sqrt k\) additional points in \(B\).
1. Two nonparallel bases with known endpoints determine an unknown pin, by intersection of their perpendicular bisectors.
2. Three different known pins at each of which an unknown target ties with a known target determine that unknown target by linear equations for its two coordinates and its squared norm. The coefficient determinant is nonzero by noncollinearity of the three pins.

Fix \(u\in B\) and consider rows supported in \(F\cup B\). If \(u\) is a target with at least \(k/48\) distinct pins, choose one partner per such pin and form their pairs (pin, partner). There is a matching of at least \(k/144\) pairs. In fact direct edges from pin to partner. The outdegree is at most one, and the indegree at most two by the perpendicular bisector of \(u\) and that partner. Each component has maximum total degree three and at most one cycle, allowing a two-edge cycle. Colour the cycle first with at most three edge colours, then extend outwards to the trees. A tree alone can be coloured from any root. The largest colour class gives the matching. Any three fully known pairs give rule 2.

Otherwise the total weight at \(u\) as a target is less than \(k/24\). Thus the rows at \(u\) as pin have weight at least \(k/24\) outside any line of directions. Split them by direction into two disjoint collections, each of weight at least \(k/48\), with no common direction. If one direction has weight at least \(k/48\), use it and its complement. Otherwise accumulate directions just to the threshold. The complement of the last direction added weighs at least \(k/24\), and the earlier directions added weigh less than \(k/48\). Thus more than \(k/48\) remains.

Each collection contains a matching of at least \(k/96\) target pairs. Within an original class of size \(m\), index its targets by residues modulo \(m\). Edges of one index sum are a matching, so a largest sum class contains at least the edge count divided by \(m\), half the weight. Unite the choices over classes. One known pair from each collection gives rule 1.

Independently sample the points of \(B\) with probability \(\rho=40/\sqrt k\). For any of these matchings the known-pair indicators are independent with probabilities at least \(\rho^2\), since \(F\) is already known. In the case of rule 2 the binomial comparison has mean at least \(1600/144>11\). The probability of fewer than three hits is at most
\[
                      e^{-11}(1+11+11^2/2)<1/500.
\]
For a binomial variable with success probability \(z\) and mean \(\mu\ge6\), each probability for \(j=0,1,2\) is at most \(e^{-\mu}\mu^j/j!\). This follows from \(\log(1-z)\le-z-z^2/2\) and \(j(1+z/2)\le3\le\mu/2\). The bound on their sum decreases in \(\mu\). In rule 1 the failure probability is at most \(2e^{-1600/96}<1/500\) by the two matching bounds.

Thus the expected number unknown after the first round is at most \(k/500\). By Markov's inequality the probability that \(k/192\) or more are unknown is at most \(192/500\). The sample has mean and variance at most \(40\sqrt k\), so the probability it exceeds \(42\sqrt k\) is at most \(10/\sqrt k\) by Chebyshev. The sum of the two failure probabilities is less than 1. Take a sample avoiding both. Each unknown point can block at most one edge of any fixed matching. In the second round this leaves more than \(k/144-k/192=k/576>2\) pairs in the first case, and more than \(k/96-k/192>0\) in each matching in the second. All of \(B\) is recovered.

Over the stages the total additional sample size is at most \(42\sqrt n/(1-2^{-1/2})<144\sqrt n\).

## 4. The field degree

Treat just the additional sample coordinates as variables. In stage \(i\) there are \(a_i\le84\sqrt n\,2^{-(i-1)/2}\) such scalar variables. In each simultaneous round suppose all input coordinates have pairs of numerators and a common denominator for each point, of degrees at most \(D\). The two bisector equations in rule 1 can be cleared by squared denominators of their two known endpoints, giving degree \(4D\) and hence determinant degrees at most \(8D\). For rule 2 use, at pin \(p\) and known partner \(j\),
\[
                     q-2p\cdot u=|j|^2-2p\cdot j .
\]
After multiplying by the denominator of \(p\) and the squared denominator of \(j\), each coefficient has degree at most \(3D\), giving determinant degrees at most \(9D\). All denominators are nonzero at the actual points. Thus after stage \(i\) the degree bound is \(81^i\). Substitute in all the original tie equations supported in the first \(i\) stages and the two fixed points. Clearing the squares of the three point denominators gives degrees at most \(6\cdot81^i\).

The Jacobian kernel for each prefix of the stages on the sample variables has the same dimension as the kernel on that prefix of original points with the two prescribed points fixed. Indeed all reconstruction equations are among the prefix equations or their direct linear consequences. In rule 2 the additional variable \(q\) equals \(|u|^2\) at the solution, and its infinitesimal change is \(2u\cdot\dot u\) in the original equations. The nonsingular linear systems force the variations of each reconstructed point from the input variations. Conversely the derivative of the rational map on any variation satisfying all substituted equations gives an original motion by the chain rule. Clearing denominators does not change the kernels there. By (2) and successive restriction to earlier stages the prefix nullity is at most \(432i\). For the whole system it is exactly \(h-4\).

Freeze \(h-4\) individual sample coordinates so the remaining columns have full rank, by taking the complement of a maximal independent column set. Take independent rows greedily by their earliest prefix, keeping a row when it increases the rank in the remaining columns. Let \(N_i\) be the number taken at stage \(i\), with \(N_{>i}=\sum_{j>i} N_j\). For a prefix the deletion of columns cannot increase its kernel dimension. Its rows are zero in later columns. Therefore
\[
             N_{>i}\le\sum_{j>i}a_j+432i
\]
and
\[
 \begin{split}
                 \sum_i N_i&\le 288\sqrt n,\\
                 \sum_i iN_i&\le \sum_i i a_i+216L(L-1)
                   \le980\sqrt n+216L(L-1).
 \end{split}
\]
Here \(84/(1-2^{-1/2})^2<980\). Also \((1+\log_2 n)^2\le7\sqrt n\), as seen by maximizing the ratio for real \(n\ge1\). The product of the chosen degrees thus has binary logarithm at most
\[
               \sum_i (3+7i)N_i\le
                    (864+7(980+216\cdot7))\sqrt n <19000\sqrt n.
\]

The chosen equations are square with invertible derivative on the remaining variables. The solution coordinates are algebraic over the field generated by the frozen ones. Otherwise a nonzero derivation over this field, obtained from a transcendence basis and extended by separability, contradicts the invertible derivative. The number of embeddings is bounded by the product of the degrees by the affine Bézout bound for simple isolated roots. All other coordinates are rational in the samples. Equivalently the same frozen coordinates kill the kernel in the original pinned system, so one can instead choose \(2n-h\) independent original quadratics. This proves both parts of (1) over the same base field.

## 5. Limitations

The reconstruction uses the actual incidence pattern. It does not give a fast enumeration of these patterns. Neither the rank bound nor the degree bound forces a dyadic place of the kind used for rational coordinates. The check in check_all_recovery.py tests individual counts, constants and algebraic steps. No tested finite list replaces any of the arguments.
