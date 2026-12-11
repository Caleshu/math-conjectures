# Major-index distribution for a directed triangle

Let the letters be cyclically oriented A→B→C→A with positive counts a,b,c, N=a+b+c and D=ab+bc+ca. Write [n]=(1−q^n)/(1−q) and use Gaussian factorials and binomials. The tournamented major-index enumerator has the exact formula
```
F(a,b,c) = [N−1]! / ([a]![b]![c]!) · (q^b[a] + q^c[b] + q^a[c]).
```
The second factor is symmetric of degree N−1 in the reciprocal-polynomial sense (zero endpoints allowed), since its product with 1−q is Σ_{s∈{a,b,c}}(q^s−q^{N−s}), with multiplicities. Since the first factor is the q-multinomial divided by [N], F is symmetric of degree D for **every** directed triangle and every multiplicity triple. The formula is also invariant under permuting the counts. These properties are not a proof of unimodality.

Proof: Condition on the latest-last-occurrence order in [Bressoud–Goulden, §3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15). Group the two orders with A latest. Their unshifted factors share [N−1]!/([a−1]![b−1]![c−1]!), leaving
```
q^(b+c)/([b+c][c]) + q^b/([b+c][b]) = q^b/([b][c])
```
by [c]+q^c[b]=[b+c]. The other two groups follow by rotating. For symmetry, replacing q by q⁻¹ changes the displayed second factor by a factor of q^{−(N−1)}, and the reciprocal symmetry of the q factorials gives exactly q^{−D} for the full expression.

Two all-size unimodality families:
1. Equal counts m: F=3q^m [3m−1 choose m−1]_q [2m choose m]_q. Follow from the simplified expression or the six terminal orders; (1+q^m)[2m−1 choose m−1]_q=[2m choose m]_q.
2. Counts (a,1,1) in any order:
```
F = q(1+q)[a+1 choose a−1]_q + q[2a] + q^a(1+q).
```
For A the repeated letter, pairing the terminal orders by latest letter in the original sum gives q(1+q)[a+1 choose a−1]_q, q(1+q^a)[a]=q[2a], and q^a(1+q), respectively. Each symmetric unimodal summand has center (2a+1)/2. In both cases we use Gaussian binomial unimodality and the fact that a product of symmetric unimodal polynomials is symmetric unimodal, by decomposition into intervals centered at the respective midpoints.

Direct word enumeration independently confirmed the equal-count product for m=1 to 4 and the one-repeated formula for a=1 to 40. The six-term recurrence was screened exactly for 1≤c≤b≤a≤20 (1,540 triples): all symmetric, none nonunimodal. The unrestricted triangle unimodality proof remains open in these notes. Publication and prior-art search are pending; this is separate from the full tournament equidistribution theorem and the balanced inversion cumulants.

## Three more all-size positive families (2026-12-09)

Write the same cyclic-triangle polynomial as qmult(N;a,b,c) times (q^a+q^b+q^c−q^{N−a}−q^{N−b}−q^{N−c})/(1−q^N). Suppose a≤b≤c.

* If c=a+b, the numerator becomes (q^a+q^b)(1−q^c); since N=2c this leaves (q^a+q^b)[2c−1 choose c−1]_q [c choose a]_q. If b−a is 0 or 1 the first factor is symmetric and unimodal on its support. This proves families (m,m,2m) and (m,m+1,2m+1) for all m≥1.
* If a+c=2b, the numerator is (q^a+q^b+q^c)(1−q^b). Factoring through N=3b yields (q^a+q^b+q^c)[3b−1 choose b−1]_q [2b choose a]_q. If the common difference is 1 (or 0, already known), the first factor is symmetric unimodal. This proves family (m,m+1,m+2) for all m≥1.

An independent BigInt convolution of the three latest-letter contributions matched the asserted products for m=1,…,14 in each of the three newly listed families (42 exact cases). These are elementary special cases, not general triangle unimodality. [O’Hara's Gaussian polynomial result](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/ohara.pdf).

### Two unrestricted-gap subfamilies

The same two factorizations give all triples (1,b,b+1) and (1,b,2b−1), for every integer b≥1, without the previous bound on the gap. In the first family, [c choose 1]=[b+1]. The two shifted copies q[b+1] and q^b[b+1] have equal length b+1 and overlapping supports; their sum is symmetric unimodal. In the second family, [2b choose 1]=[2b]; the sum of three intervals of length 2b with start points 1,b,2b−1 is symmetric unimodal. All starts occur before the earliest interval ends, because 2b−1≤2b. Then multiply by the remaining symmetric unimodal Gaussian factor. These are exact all-b results, not a general proof for directed triangles.


### All triples (1,2,c) (2026-12-09)

This proves a third unbounded-gap subfamily, independent of any claim about arbitrary triples. For c≥2 set Q=[c+2 choose 2]_q. The three-term formula simplifies to F=Q(q)(q[c+1]+q²+q^c), with reciprocal degree 3c+2. Extend Q_j by zero outside [0,2c] and let h(j)=Q_j−Q_{j−1}. The partition pairs 0≤i≤j≤c give h(k)=1 for even 0≤k≤c and h(k)=0 for odd 0≤k≤c. By symmetry h(k)=−h(2c+1−k).

For 1≤n≤floor((3c+2)/2), the difference F_n−F_{n−1} is Q_{n−1}−Q_{n−c−2}+h(n−2)+h(n−c). The first difference of the interval product is always nonnegative here: indices n−1 and n−c−2 sum to at most 2c−1 and the former is larger, so Gaussian symmetry and unimodality give the claim, including exterior indices. Also n−c≤c. Thus if n−2≤c all terms are nonnegative. Otherwise put p=n−c and r=2c+3−n. Then 3≤p<r≤c and symmetry rewrites the whole difference as sum_{t=p−1}^{r−2} h(t)−h(r)+h(p). If h(r)=0 this is nonnegative; if h(r)=1, the sum contains h(r−2)=1. This proves unimodality; c=1 is the already covered one-repeated family.

Independent bivariate-subword major-index enumeration matched F for all c from 2 through 30 (139,113 words total). Partition-pair convolution confirmed symmetry and unimodality for all c from 2 through 100 (99 cases). This was not a check of the ordinary adjacent-letter major index. This note is not a publication or evidence of novelty.

### Reduction for every triple with a singleton

For 1≤b≤c the closed formula simplifies to F(1,b,c)=[b+c choose b]_q (q[b+c−1]+q^b+q^c). Indeed, q[c]+q^c[b]=q[b+c−1]+q^c. In particular (1,b,b) is unimodal for every b: the first term in the multiplier is an interval and the extra 2q^b is a centered spike. For c=b+1 the centered extra pair is an interval too, giving another proof of that family.

More generally set d=bc, Q=[b+c choose b]_q, h(j)=Q_j−Q_{j−1}, with exterior coefficients zero. For n≤floor((d+b+c)/2), the difference is Q_{n−1}−Q_{n−b−c}+h(n−b)+h(n−c). The first difference and the final term are nonnegative by Gaussian unimodality and symmetry. The sole regime still needing an inequality has n−b>d/2. With p=n−c and r=d+1−n+b, the remaining inequality is h(r)≤h(p)+Σ_{t=p−b+1}^{r−b}h(t), using antisymmetry of h to reflect about (d+1)/2. For b=2 this is handled by the parity cancellation above. This is an exact reduction for arbitrary b, not a proof of the remaining cases.


### Every triple with a singleton (2026-12-10)

The remaining first-difference inequality above holds for all 1 ≤ b ≤ c, so F(1,b,c) is unimodal for every positive b,c. The proof works with the original pair-subword major index. It does not assume unimodality for arbitrary tournaments, or even for triangles whose three counts exceed one.

Write d=bc, Q=[b+c choose b]_q, and h(k)=[q^k](1−q)Q; use zero exterior coefficients. The reciprocal degree of F is D=d+b+c. For n ≤ floor(D/2) the coefficient difference is Q_(n−1)−Q_(n−b−c)+h(n−b)+h(n−c). The interval difference is nonnegative because its larger index and smaller index sum to at most d−1, and Q is symmetric unimodal. Also n−c ≤ d/2. Thus it remains only to treat n−b > d/2.

Put p=n−c and r=d+1−n+b. Reflection gives h(n−b)=−h(r) and Q_(n−1)=Q_(d+1−n)=Q_(r−b). The difference is therefore h(p)−h(r)+Σ_(t=p−b+1 to r−b) h(t). Here p<r and r≤ceil(d/2), so the sum includes h(r−b) and every summand is nonnegative. It suffices to show h(r)≤h(r−b).

This is a one-row deletion identity. With G=[b+c−1 choose b−1]_q of degree e=(b−1)c, let g(k)=[q^k](1−q)G. The identity (1−q^b)Q=(1−q^(b+c))G gives h(r)−h(r−b)=g(r)−g(r−b−c). Since n≤(d+b+c)/2, r≥e/2+1+b/2>e/2; since r≤ceil(d/2), r−b−c≤e/2. By symmetric unimodality of G, the first g is nonpositive and the second is nonnegative. This closes the inequality, and reflection closes the other half of F. In particular, the earlier parity case for b=2 is no longer needed.

Exact independent checks: counted the pair-subword statistic on 56,857 words across all 36 sorted pairs b+c≤12, with every enumerated coefficient matching the product formula. A separate BigInt Gaussian-product check verified symmetry and unimodality on all 3,240 pairs 1≤b≤c≤80, and the deletion inequality at all 41,860 indices in its nontrivial regime. This is an all-size proof for the singleton class, not a priority claim. The remaining directed triangles have a,b,c≥2; simply multiplying by an extra shifted Gaussian is not a proof.


### Every triple with smallest multiplicity two (2026-12-10)

For 2 ≤ b ≤ c put L=b+c, Q=[L choose b]_q and d=bc. The three-term formula gives F(2,b,c)=QM, where
`M=[L+1](q^b+q^c)+q²[L+1][L−2]/[2]`.
Indeed q²[c]+q^c[b]=q²[L−2]+q^c[2]. Both summands in M are symmetric about L. We use the following elementary observation: a sum of same-length interval polynomials whose starts all occur before the first interval ends has no decreases before it stops increasing. If that sum is symmetric, it is unimodal about its center.

If L is even, divide [L−2] by [2] to obtain an even-step interval with starts 0,2,…,L−4. After convolution with [L+1] these starts all occur before the first interval ends. The q^b and q^c terms also give overlapping intervals of length L+1. Thus M is symmetric unimodal and so is QM.

If L is odd, d is even. Put m=d/2. For i≤L, the only negative coefficient of (1−q)M is −1 at i=L. This follows from
`(1−q)M=(1−q^(L+1))(q^b+q^c)+q²(1−q^(L−2))(1+q²+⋯+q^(L−1))`.
There is a positive coefficient at i=L−1 from the last factor and another at i=c from the first term (with multiplicities added if they coincide). Pair coefficients at i and 2L+1−i by antisymmetry. At n=L+k≤L+m, each positive pair i=L−j contributes a nonnegative multiple of Q_(k+j)−Q_(k−j−1) by Gaussian symmetry and unimodality. The negative pair at i=L contributes −h(k), where h(k)=Q_k−Q_(k−1). For k<m, the positive pair at i=L−1 contributes Q_(k+1)−Q_(k−2)≥h(k), including exterior zeros. At k=m, the pair at i=c, i.e. j=b, contributes h(m−b) by reflection. The same row-deletion identity as in the singleton proof yields h(m)−h(m−b)=g(m)−g(m−L)≤0: the smaller Gaussian has degree (b−1)c, with m strictly past its midpoint and m−L no later than its midpoint. This cancels the only negative pair at the center as well. Reflection completes the proof for odd L.

Exact checks: direct word enumeration matched every coefficient for 20 cases with 2≤b≤c and b+c≤11 (144,074 words). Independent BigInt products give symmetric unimodal polynomials for all 1,770 pairs 2≤b≤c≤60, including 870 odd L. Together with the singleton result, the general directed-triangle problem now only needs triples whose multiplicities are all at least three (some such families already proved above).

### Every triple with smallest multiplicity three (2026-12-10)

Let 3 ≤ b ≤ c, L=b+c, Q=[L choose b]_q, and X=[L+2 choose 2]_q. The triangle formula gives F=QM with M=A+B, A=X(q^b+q^c) and B=q³ X[L−3]/[3]. Indeed q³[c]+q^c[b]=q³[L−3]+q^c[3]. The denominator [3] divides the product because one of L+1,L+2,L−3 is divisible by three and [2] is coprime to [3]. Both terms are reciprocal about 3L/2.

Write P(s) for the number of solutions to 2u+3v=s in nonnegative integers, extended by zero for s<0. For s≥0 it is floor(s/6)+1 except when s≡1 mod 6, when it is floor(s/6). For i≤floor(3L/2), the first difference of B is P(i−3) if i<L. For i=L+t it is P(L+t−3)−P(t)−P(t−4)−P(t−5). These formulas follow by multiplying the numerator (1−q^(L+1))(1−q^(L+2))(1−q^(L−3))q³ against 1/((1−q²)(1−q³)); products of two subtracted powers cannot enter the given range. The last three terms sum to floor(t/2) for t≥1, since (1+q⁴+q⁵)/((1−q²)(1−q³))=1+q²/((1−q)(1−q²)); at t=0 their sum is 1. Thus B is unimodal: P(s)≥floor(t/2) when s≥3t−3 and t≥1 (check the six residues, or start at s=6u−3 for even t=2u and s=6u for odd t=2u+1), while P(L−3)≥1.

The Gaussian X has first differences 1 at even indices through L and 0 at odd indices there, extended by zero below its support. If i≤L+b, both shifted differences in A are nonnegative. Otherwise set u=i−L−b≥1. By reflection its first difference is h_X(2b+u)−h_X(L+1−u), and the two indices are on the increasing half of X. For L odd their parities agree, so the difference is zero. For L even the difference is −1 for u odd and +1 for u even. Now put L=2C₀, i=L+t, and j=C₀−t=3L/2−i. For odd t, P(L+t−3)−floor(t/2)≥1 (its argument is even and at least 3t−3). For even t this difference is at least one for j≥3, again by the explicit residue rule. Consequently M can have a negative difference before its middle only when b,c are both odd, at i=3L/2−j with j∈{0,1,2} and t even; each such difference is −1. This proves every other parity case outright.

For odd b,c, write C=3L/2 and bc=2m+1. Pair coefficients of (1−q)M at i=C−j and 2C+1−i. At n=C+k with k≤m, a pair of unit weight contributes D_j(k)=Q_(k+j)−Q_(k−j−1), always nonnegative. Cancel each negative weight −1 as follows, writing e=m−k:
- If j≤e, use the positive pair at j+1. Its tentative first difference in A is +1: the previous value of u is even, and if it is zero use h_X(L)=1. B is nonnegative there. Also D_(j+1)(k)≥D_j(k), since Q still weakly increases up to m+1 (the two central coefficients agree).
- If j>e, use the positive pair at j+b. It has t replaced by t−b≥1, which is odd, so B's first difference there is at least one. A is nonnegative there: either it is before its two terms can decrease, or its new u is even. By reflection D_j(k)=Σ h_Q(r) over m−e−j ≤ r ≤ m+1+e−j, and D_(j+b)(k) is the same sum shifted down by b. If c≥9 then every such r is at least m−3>(b−1)c/2 and at most m. In the row-deletion identity h_Q(r)−h_Q(r−b)=g(r)−g(r−L), the smaller Gaussian of degree (b−1)c therefore gives a nonpositive first term and a nonnegative second. This proves domination. In the first branch the paired sums involve only indices below the middle or at its flat central pair.
- The chosen positive pairs are distinct: the first branch uses j+1 and the second j+b. The only possible mixed-branch collision would require the first branch's j to exceed the second branch's j, whereas the first j≤e and the second j>e. All unused positive pairs contribute nonnegatively. This completes the proof for c≥9.

The remaining odd pairs (b,c) are (3,3),(3,5),(3,7),(5,5),(5,7),(7,7). The exact minimum first differences of F from degree 3 through floor((bc+3L)/2) are respectively 3,2,2,1,1,1. For reproduction, compute Q and X by q-Pascal; form Y=QX, then obtain F coefficients by the recurrence
`F_n=F_(n−3)+Y_(n−b)−Y_(n−b−3)+Y_(n−c)−Y_(n−c−3)+Y_(n−3)−Y_(n−L)`,
with exterior indices zero. The final coefficients on the increasing half are 168, 680, 1981, 4088, 16493, 87947 respectively. The earlier exterior differences are zero; symmetry gives the decreasing half.

Independent checks: exact products verified all 861 pairs 3≤b≤c≤43 and the pair domination in 1,188 near-center applications. Direct enumeration matched all coefficients for the 587,670 words across 12 pairs with b+c≤11. The unrestricted directed-triangle and unrestricted tournament questions are still open in this notebook. No priority claim.

### Every triple with smallest multiplicity four; and unbounded smallest-count families from Reiner–Stanton (2026-12-10)

For any 1≤a≤b≤c write L=b+c, Q=[L choose b]_q and X=[L+a−1 choose a−1]_q. The same identity gives F=Q(A+B), A=X(q^b+q^c), B=q^a X[L−a]/[a], with center aL/2 for each multiplier term. **B/q^a is the reversal of the Reiner–Stanton Gaussian difference:** put N=L+a−1 and D=a(L−1). Then B/q^a=[N choose a]_q−q^(L−a)[N choose a−1]_q=q^D([N choose a]_(1/q)−[N choose a−1]_(1/q)). The degree bound 2a≤N+1 is satisfied. [Reiner–Stanton, Theorem 1](https://www-users.cse.umn.edu/~stant001/PAPERS/vicunim.pdf#page=2) proves B unimodal whenever L+a is even. Consequently for **even total count**, F is unimodal when c=b or c=b+1 (the two spikes form a centered interval), and also when c=b+2 and b is odd: Q then has odd degree, all centered intervals in its unimodal decomposition have even length ≥2, and multiplying each by the two spikes at distance two gives overlapping or adjacent equally long intervals. Multiplying by X completes that summand. These new families have no bound on a; this is an application of an existing Gaussian difference theorem, not priority for that theorem.

For **a=4**, all pairs b,c≥4 are covered by the following parity argument. Let h be the first difference of X, now the Gaussian of degree 3L. As in the (3,b,c) proof, let P(s) count 2u+3v=s with zero exterior values. Up to the middle of X,
`h(s)=P(s)−P(s−L−1)−P(s−L−2)−P(s−L−3)`.
For s≥L+1 the subtraction is floor((s−L−1)/2)+1 (from the generating function of the sum of three consecutive P-values). The formula also holds at the flat middle difference if 3L is odd. For s≥L+1, h(s+2)≤h(s) and h(s+3)≤h(s) on this range: increasing s by 2 or 3 increases P by at most one but increases the floor term by at least one.

On the increasing half of A, n≤2L, the only issue is n−b>3L/2; n−c≤3L/2. Put p=n−c, r=3L+1−n+b, so the first difference is h(p)−h(r), r−p=4L+1−2n is positive and odd, and p+r=2L+2b+1. If p≤L, then r≥L+2b+1 and the bounds h(p)=P(p)≥(p−1)/6 and h(r)≤(L+2)/2−r/3 give h(p)≥h(r), since p+2r≥3L+4b+2. If p≥L+1 and r−p≥3, the steps 2 and 3 give h(p)≥h(r). Hence A has at most one possible dip, at n=2L, where r=p+1 and p=L+b. If L is odd, the floor term increases by one at a step from odd p to even r; if p is even, P(p+1)−P(p)≤0. Thus for L odd there is no dip. If L is even, a dip is possible only when p is odd (if p is even the floor increases by one), with size at most 1. When it occurs, the previous difference at n=2L−1 is at least 1: compare h(p−1) to h(p+2), for which the floor increases by two and P by at most one.

For even L, B is unimodal by Reiner–Stanton. In the exceptional dip case b,c are both odd, so bc=2m+1. Pair first differences of M=A+B at i=2L−j and its reflected location 2L+1+j. At n=2L+k with k≤m, a unit pair contributes D_j=Q_(k+j)−Q_(k−j−1)≥0. The positive pair at j=1 dominates the possible negative at j=0, since Q still weakly increases up to m+1.

For odd L (necessarily ≥9), A is unimodal as above and d=bc=2m is even. The only negative difference of B on the left is −1 at j=1; j=2 has a positive difference, and j≥5 with t=L−j≥4 has difference at least 1. Here is a finite residue certificate for these assertions. If n<L its difference is nonnegative. For n=L+t≤2L, the difference is
`T(t,j)=P4(2t+j−4)−P4(t)−P4(t−5)−P4(t−6)−P4(t−7), j=L−t`,
where P4 counts solutions with parts 2,3,4. The product of the two smallest shifted numerator powers starts beyond the required range, so only single subtractions appear. For t≥7, fixed j in 0,…,6, and t+j odd, each expression is a polynomial of degree at most 2 in u=(t−t₀)/12, where 7≤t₀≤18 is the residue representative. This follows from the numerator (1+q²+⋯+q¹⁰)(1+q³+q⁶+q⁹)(1+q⁴+q⁸) over (1−q¹²)^3; its degree 27 is at most two full periods plus 3, so the coefficient formula with binomial(u+2−shift,2) is valid already at nonnegative residue arguments (shift≤2). Evaluating T at u=0,1,2 by the three-part recurrence gives:
```
j                 0   1   2   3   4   5   6
min intercept     1  -1   3   1   4   2   6
slope each class  2   0   4   2   6   4   8
second diff       0   0   0   0   0   0   0
```
For j=1 all six intercepts equal −1. For t≥7 and j≥5, reduce j by steps of 2 to 5 or 6 (P4 is nondecreasing on step 2 by adding a part 2). For t=0,…,6 the smallest permissible j with t+j≥9 odd is 9,8,7,6,5,4,3 respectively, giving T=0,3,1,3,1,3,0. If requiring j≥5, the last two become j=6,5 and T=5,1. The same step-2 monotonicity finishes the certificate; j=0,1,2 have no admissible t below 7.

If k≤m−2, D₂≥D₁ by the increase of Q up to m. For k=m or m−1, put e=m−k≤1 and use the positive pair j=b+1≥5, for which t=c−1≥4. Reflecting, D₁ is the sum of the differences of Q over m−e−1≤r≤m+e−1, and D_(b+1) shifts the same indices down by b. They obey h_Q(r)≤h_Q(r−b) by row deletion, since r≥m−2>(bc−c)/2 for c≥5, r≤m, and r−L is below the smaller Gaussian's center. These cancellations deal with the only possible negative pair for odd L. Symmetry completes the proof.

Independent exact products checked 703 pairs through c=40, including 342 odd L and 684 near-center comparisons. Direct enumeration matched every coefficient for 1,668,282 words in six cases with b+c≤11. The full triangle and tournament questions remain open, but the even-total families above cross all four fixed-count layers.

### Even-total close-pair criterion (pair need not be largest)

Because F is invariant under permutations of counts, choose any pair s≤t and let the remaining count be r. Assume r≤s+t and r+s+t is even. Then the Reiner–Stanton argument just above proves F unimodal whenever t−s is 0 or 1, or t−s=2 and s is odd. Indeed setting a=r, b=s, c=t in the factorization requires only 2r≤(s+t+r−1)+1 for the Gaussian difference theorem, not that r be smallest. The spike term has the same centered-interval proof; the case r=s+t has B=0. Example: (m,m,2m−2) for m≥5, an unbounded family with unbounded gap between the two largest counts. Exact replay covered 1,200 cases. This does not settle arbitrary triples.

### Eventual unimodality for every fixed pair, with no parity condition

Fix positive a,b and let c grow. Set r=a+b and D=rc+ab. There is C(a,b) such that the directed-triangle polynomial is unimodal for every c≥C(a,b). No uniform threshold or claim about simultaneous growth is made. When r≤4 the previous small-count cases settle it, so assume r≥5.

Set P(q)=∏_{k=1}^a(1−q^k)∏_{k=1}^b(1−q^k), A=q^a+q^b−q^r, B=1−q^a−q^b. The triangle formula in factorial form gives
```
F(q) = (∏_{i=1}^{r−1}(1−q^(c+i))) (A+q^c B) / P(q).
```
For j=0,1,2, the coefficients of (1−q)^j/P have leading term n^(r−j−1)/((r−j−1)!a!b!), with error O((n+1)^(r−j−2)) at n≥0, and zero at n<0. Indeed the pole at 1 has order r−j with leading constant 1/(a!b!); all other poles have order at most floor(a/2)+floor(b/2)≤r−3≤r−j−1. Expanding the numerator gives finitely many shifts kc+O(1); the bounded shift in each truncated power is absorbed into the error uniformly for 0≤n≤D+1. The weights at each k sum to (−1)^k binom(r,k) because A(1)=1 and B(1)=−1. Therefore, for f_r the density of a sum of r independent uniform [0,1] variables, the exact coefficients satisfy
```
[q^n](1−q)^j F = c^(r−1−j) f_r^(j)(n/c)/(a!b!) + O_{a,b}(c^(r−2−j)).
```
Here f_r is the alternating truncated-power spline obtained by inclusion–exclusion on the cube.

For n<c, the first difference is nonnegative exactly: only unshifted A contributes and (1−q)A/P is nonnegative coefficientwise by writing A=q^a+q^b(1−q^a) and canceling factors; if a=1 use the distinct (1−q) factors contributed by a and by b. On any compact subinterval of (0,r/2), f_r′>0: from the triangular density, use f_r′(x)=f_(r−1)(x)−f_(r−1)(x−1) and compare distances from the center of the symmetric strict density (including zero exterior density). Thus n/c in [1,r/2−ε] has nonnegative differences for large c. At the center f_r″(r/2)=2(f_(r−2)(r/2)−f_(r−2)((r−2)/2))<0. Take ε small enough that the second derivative is negative on [r/2−2ε,r/2+2ε]. The uniform second-difference estimate makes first differences decreasing there; all remaining left-side indices and their reflections D+1−n are in that neighborhood for large c. By antisymmetry of the reflected first differences, they are nonnegative on the left. This proves the theorem.

Independent root replay verified the rational expression against Gaussian products for 81 triples, including the reflection; larger checks in the research checkpoint are supplementary. This result is an asymptotic theorem with fixed a,b, not full triangle or general tournament unimodality.
