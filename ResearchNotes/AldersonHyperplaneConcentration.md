# A hyperplane concentration criterion for Alderson 8.1(i)

**Update:** An [exact direction-set computation](AldersonAG3DirectionThresholdF5.md) lowers the threshold to **12** in a hyperplane. The original plane-occupancy proofs below remain useful as separate routes.

Every set in $\operatorname{AG}(4,5)$ that has at least 18 points in one affine hyperplane determines a full projective line of directions. In particular the conclusion of [Alderson's Conjecture 8.1(i)](https://arxiv.org/pdf/2607.22297#page=22) holds for any 25-point set with this concentration. There is no conclusion here for unrestricted 25-point sets.

## 17 points using an established coding-theory bound

A 25-point set over $\mathbf F_5$ in fact needs only **17** points in one hyperplane for this criterion. Choose 17 such points and give their affine three-space coordinates $(x,y,z)$. If no plane contains six of them, the columns $(1,x,y,z)^\mathsf T$ span $\mathbf F_5^4$: otherwise a nonzero affine form would vanish on all 17. Every nonzero affine form vanishes on at most five chosen points, since its zero set is either an affine plane or empty. Thus the span of the four rows would be a quinary linear code with parameters $[17,4,d]$ for $d\ge12$. [Boukliev, Kapralov, Maruta and Fukui, Theorem 2.6 (1997)](https://www.moi.math.bas.bg/moiuser/~iliya/pdf_site/getPDFbkmf.pdf#page=2) exclude this code (the Griesmer value at distance 12 is 17, to which their theorem adds at least one). Hence six points are coplanar. This proof uses their published computer-assisted nonexistence theorem; the argument below for 18 is search-free.

The plane-size step cannot be pushed to 16 without another idea: the affine points
`232, 423, 242, 324, 312, 031, 203, 120, 402, 040, 204, 020, 430, 443, 044, 304`
(with digits denoting coordinates) have respectively 3, 32, 16, 16, 56 and 32 planes with intersection sizes 0 through 5, and none with size at least six. This was checked by enumerating the five translates for each of the 31 projective plane normals. Their pairwise differences determine all 31 directions, so this is **not** a counterexample to a 16-point direction criterion.

## Elementary proof at 18 points

It suffices to show that any 18 points in three-dimensional affine space over $\mathbf F_5$ have an affine plane containing at least six of them. In that plane any given direction has five parallel affine lines, so six points determine the direction by pigeonhole. All six directions of the plane form a projective line.

## The 18-point bound

Let $S$ consist of 18 points in $\operatorname{AG}(3,5)$ and suppose no affine plane contains six of them. A line containing $\ell$ points of $S$ lies in six affine planes. Their complements of the line partition the points outside it, so $|S|\le \ell+6(5-\ell)=30-5\ell$. In particular $\ell\le2$ whenever the line is a secant.

For an affine plane $P$, write $k_P=|P\cap S|$. For a secant $L$, the six planes through it have a total of $18-2=16$ points off $L$ counted with multiplicity. Thus
`sum_{P containing L} (5-k_P)=6(5-2)-16=2`.
In particular no plane with exactly two points of $S$ can exist, as it would contribute three to this nonnegative sum.

Fix $x\in S$. Let $b_j$ be the number of planes through $x$ meeting $S$ in exactly $j$ points, for $j=3,4,5$. Sum the secant defect over the 17 distinct lines from $x$ to other points. Each plane with $j$ points contributes $(j-1)(5-j)$. This gives $4b_3+3b_4=34$. Counting those same line-plane incidences without the defect gives $2b_3+3b_4+4b_5=102$. Subtracting shows $b_3$ is even; the first equation and nonnegativity give $b_3\in\{1,4,7}$, hence $b_3=4$ for every $x$.

Consequently there are exactly $18\cdot4/3=24$ planes with three points of $S$. Denote the counts of planes with four and five points by $a_4,a_5$. Summing the defect over the $\binom{18}{2}=153$ secants gives $6\cdot24+6a_4=306$, or $a_4=27$. Counting all pair-plane incidences now gives
`3(24)+6(27)+10 a_5=6(153)`.
This would make $10 a_5=684$, impossible. The bound follows.

## A general finite-field bound

Over $\mathbf F_q$ for $q\ge4$, the same idea gives the sufficient threshold $q^2-q-1$ inside an affine three-space. Suppose exactly that many points are present and no plane has more than $q$. The $q+1$ planes through a line containing $\ell\ge3$ points would give the impossible bound $q^2+q-q\ell\le q^2-2q$. Therefore every secant has exactly two chosen points and, since the total deficit across its planes is one, lies in a unique plane with exactly $q-1$ points. The secant pairs would be partitioned into sets of size $\binom{q-1}{2}$, requiring
`binom(q^2-q-1,2)/binom(q-1,2)=(q^2-q-1)(q+1)/(q-1)`
to be an integer. The numerator is congruent to $-2$ modulo $q-1$, a contradiction. As before a plane with $q+1$ points supplies every direction in the plane.

The argument is an elementary refinement of counting planes through a secant; compare Proposition 5 of [Storme and Sziklai](https://ftp.gwdg.de/pub/EMIS/journals/JACO/Volume14_3/u8317n067597m52p.fulltext.pdf). No priority claim is made.

## One-point completion preserving every direction

A separate Astra attempt gave a useful structural observation. If $T$ consists of $q^{n-1}-1$ points of $\mathbf F_q^n$, with $q^{n-1}>2$, and misses at least one direction, it can be completed to $q^{n-1}$ points without creating any new direction. Set $z=-\sum_{t\in T}t$ in affine coordinates. For each missing direction $U$, project to $\mathbf F_q^n/U$. The image has exactly one omitted element, and the sum of the entire quotient space is zero. Therefore the omitted element is precisely the projection of $z$. The same $z$ fills the vacancy in every missing-direction quotient; it is not in $T$, and all previously missing directions stay missing.

For 24 points in $\operatorname{AG}(3,5)$, this also gives the distinct proof route of completing to 25 and applying [Storme and Sziklai, Corollary 6](https://ftp.gwdg.de/pub/EMIS/journals/JACO/Volume14_3/u8317n067597m52p.fulltext.pdf). Unlike the stronger size thresholds above, the completion preserves the entire original direction set.
