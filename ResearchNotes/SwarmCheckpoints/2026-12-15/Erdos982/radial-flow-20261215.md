# A cross-group sum inequality from directions about a centre

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026 for [Erdős problem 982](https://www.erdosproblems.com/982). No assumption about circular layers, symmetry, or large order is needed in the geometric lemma. The applications are conditional restrictions on a counterexample.

## 1. The angle condition

Take a set \(P\) of distinct plane points, no three collinear, and a point \(O\) which may or may not be a member. For \(x\ne O\) put \(r_x=|x-O|\), \(u_x=(x-O)/r_x\), and \(c_{xy}=u_x\cdot u_y\). A radial line will mean the entire line \(Ox\), with opposite rays identified.

Partition \(P\setminus\{O\}\) into nonempty groups \(G\). Write \(G^+=G\cup(\{O\}\cap P)\). A chord is internal if its endpoints belong to one \(G^+\), and external otherwise. These internal chord sets are disjoint even if \(O\in P\).

Assume the following for ties \(px=py\) of lengths, with \(x\ne y\). The notation \(px\) in such comparisons denotes \(|p-x|\).
1. The two legs are both internal in the same \(G^+\) or both external.
2. At an external tie, \(c_{px}^2=c_{py}^2\).
3. At an external tie with targets in the same group on the same radial line, that line is perpendicular to \(Op\).

Write \(T(P)\) for the sum over points of the number of distinct positive distances to other points and \(E(P)=\binom{|P|}2\).

**Theorem.** Under the three conditions,
\[
                T(P)-E(P)\ \ge\
                    \sum_G (T(G^+)-E(G^+)).                        \tag{1}
\]

Indeed consider just the external distance classes. At a pin \(p\) their targets at one distance occupy at most two radial lines, interchanged under reflection about \(Op\), by condition 2. A line holds at most two targets. If a class has size \(m\ge3\), it contains \(m-2\) full pairs on individual radial lines, one pair for \(m=3\) and two for \(m=4\). In each such pair \(x,y\) the targets are in different groups. Otherwise by condition 3 the common line would be perpendicular to \(Op\), so the entire class would have to be on that one line.

For each such pair, at pin \(x\) the target \(y\) is an **external singleton**. By condition 2 any equal external partner must be on the very line \(Ox\), since \(|c_{xy}|=1\), and this would give three collinear points. The same holds at pin \(y\). Each pair of this kind occurs at most twice among all classes, by the perpendicular bisector and no three collinear pins. Thus the total of \(m-2\) on classes of size at least three is no larger than the number of external singletons. Since every external chord is counted at both ends, the pin count from these classes is at least the number of external chords. This proves (1).

The proof also works if actual distance classes are arbitrarily refined, subject to the three conditions on the retained ties. In that case the left side uses the refined counts and on the right one can keep the actual counts. In particular an inclusion-minimal sum failure, of deficit \(\delta=E(P)-T(P)>0\), has no such partition with at least two groups even after any \(\delta-1\) individual tie equations have been removed. For each forbidden target pair within a class one may make one endpoint a singleton, at total cost at most \(\delta-1\) extra counts, leaving only retained ties in the refined classes.

## 2. Affine motions along radial lines

Suppose there are real numbers \(g_x\) such that the motion
\[
                    x(t)=O+(1+t g_x)(x-O)
\]
preserves every tie identically in \(t\), keeping \(O\) fixed if present. Equivalently, in addition to the original equalities, both the first and second coefficients of each squared-distance difference vanish. A first-order motion alone does not suffice. Partition by equal values of \(g_x\) off the centre. Then (1) holds.

To see this, homogenize each factor to \(L_x=s+t g_x\). At \(O\) as pin, a tie requires equal radii and equal \(g\). At \(p\ne O\) put \(L_p=0\) by taking \(s=-g_p,\ t=1\). A target with the same \(g\), or the centre as target, then has zero length at this pin, and all external targets have nonzero length. This proves condition 1. For an external class write each squared distance as
\[
       (r_x L_x-c_{px}r_p L_p)^2+
                  (1-c_{px}^2)r_p^2L_p^2.                          \tag{2}
\]
In independent variables \(L_p,t\), the linear form being squared has nonzero coefficient of \(t\). Equality for targets \(x,y\) first forces these coefficients equal up to sign, and then by the mixed term the entire forms equal up to that sign. Subtract their squares to obtain condition 2. If the targets on one radial line have equal \(g_x=g_y\), the variables \(L_x,L_p\) are independent. Comparing their pure and mixed terms gives \(r_x=r_y\) and \(c_{px}=c_{py}\). The points are distinct, so they are opposite and their common cosine is zero. This is condition 3.

Consequently an inclusion-minimal sum failure has **only uniform scaling rates** for every such motion about every centre. This also holds with any \(\delta-1\) equations deleted as in §1.

### A maximum version at the least possible order

Suppose \(P\) is a strictly convex counterexample of *least order* to the maximum conjecture. Its order \(n\) is even, since deleting any vertex of an odd failure preserves failure at the same threshold. A nonuniform motion of the displayed type is impossible in each of the following cases, without assuming minimality for the sum.

* \(O\notin P\) and there is a group \(G\) meeting every pair of different rates on one radial line. This includes the case of no such pairs. At any pin of \(G\) every external class has size at most two by §1. On \(G\) of size \(g\), some pin sees at least \(\lfloor g/2\rfloor\) internal distances by minimality, using the direct count for \(g=1,2\). It receives at least \(\lceil(n-g)/2\rceil\) further distances. This covers \(O\) on an open edge, since then only the edge through \(O\) can have endpoints on opposite rays and a second pair on the same ray would put its nearer member inside a segment in the polygon.
* \(O\) strictly outside the convex hull of \(P\). Take the group \(G\) of largest rate. On a radial line containing two targets outside \(G\), they are on the same ray. If they tie at \(p\in G\), subtract the two squares in (2) with equal cosines. Either \(r_x L_x=r_y L_y\), impossible at \(s=1,t=0\), or \(r_x L_x+r_y L_y=2 c_{px}r_p L_p\). At \(s=-g_p,t=1\) the left side is strictly negative, a contradiction. Thus again all external classes at these pins have size at most two, enough as in the first case.
* \(O\in P\). No radial line contains two noncentral points, so all external classes have size at most two. If any group \(G\) has even size \(g\), pin just in \(G\) to find \(\lfloor g/2\rfloor\) distances, then count at least \(\lceil(n-g-1)/2\rceil\) more outside \(G^+\). If all group sizes are odd, see the proof by two pins and projective directions in radial-anchor-20261215.md.

In particular only an **interior** centre with several radial pairs split between rates is left by the least-order argument.

## 3. Parallel motion lines

For comparison suppose the velocities all point along one fixed unit vector, with signed speeds \(g_x\). Equality of quadratic coefficients on a tie gives \((g_x-g_p)^2=(g_y-g_p)^2\). Thus \(g_x=g_y\) or \(g_x+g_y=2g_p\). If the assignment is nonconstant, select one satisfied linear equation per tie and take a nonconstant rational solution, possible by ordinary row reduction. Clear denominators, subtract a common entry and divide out the gcd. The two target labels have the same parity on every tie, and there are at least two parity classes. This contradicts connectivity of the tied-target graph for a minimal sum failure (partitions-20261215.md or relation-spans-20261215.md, §2).

## 4. Scope

The radial theorem separates different rates in an exact affine motion. It leaves general infinitesimal motions, motions along unrelated lines, and isolated algebraic solutions unresolved. For the use of the angle condition with no motion postulated, read radial-forms-20261215.md.
