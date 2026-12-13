# One singleton with mixed incidences on four-vertex blocks

13 December 2026 · companion to [HomogeneousFourVertexBlocks.md][homogeneous]

**Theorem.** Let the doubled letters form an ordinal sum of individual vertices, directed triangles and strongly connected four-vertex tournaments. All arcs between distinct blocks follow the block order. Give a further vertex $x$ multiplicity one and choose **every incidence at $x$ arbitrarily**. Then the tournamented major-index polynomial is unimodal.

In particular, put one strong four-vertex block anywhere in a transitive doubled core. All 14 mixed incidence patterns on the block are allowed, with arbitrary choices outside it. The same proof allows several mixed blocks at once. We address this family only. The [general major-index problem][issue] allows arbitrary cores and multiplicities.

Write $n$ for the number of doubled letters, $t$ for the number of triangles and $u$ for the number of strong fours. The [triangle theorem][triangles] treats $u=0$. Here $u\ge1$ and $3t+4u\le n$. Sections 1–3 prove the result for $4\le n\le49$ by an exact finite certificate. For $n\ge50$ apply the [orientation-independent theorem][cutoff]. Section 4 gives a second certificate for every $10\le n\le49$. The small range is also covered by the [existing small-core theorem][small].

The key step is to bound the effect of the singleton **before** summing the ordinary orders. The total weight of those orders can then be used in a coefficientwise inequality even when a mixed incidence prevents the scalar replacement of the full word polynomial.

## 1. Keep the singleton shift in the order expansion

Use $z=q^2$, $[j]_y=1+\cdots+y^{j-1}$ and $[j]_y!=\prod_{i=1}^j[i]_y$, with empty products equal to one. Let $T$ be the doubled core on $\Omega$, $B=\{v:x\to v\}$ and $b=|B|$. Write $F$ for the tournamented major-index enumerator of all multiset words. In each two-letter projection the statistic adds $i$ if the letter at position $i+1$ beats the letter at position $i$.

Order the letters by **latest last occurrence first**. For a remaining set $Y$ with multiplicities $a_v$ and mass $M_Y$, the [Bressoud–Goulden formula, Theorem 3.2][bg] gives the [last-letter recurrence][rec]
$$
F_Y=\sum_{v\in Y}
 q^{\sum_{w\in Y:\ v\to w}a_w}
 {M_Y-1\brack a_v-1}_q F_{Y\setminus\{v\}},
 \qquad F_\varnothing=1 .
$$
Here the bracket is a Gaussian binomial. In the theorem's factorial product, deleting a first vertex of multiplicity $a$ at mass $M$ uses the identity
$$
 {M\brack a}_q\frac{1-q^a}{1-q^M}={M-1\brack a-1}_q .
$$
Summing over the remaining order gives the displayed recurrence.

For an ordinary deletion order $\pi$, let $c_T(\pi)$ count arcs whose tail occurs earlier than their head in that order. Insert $x$ after $k$ deletions and let $S$ be the set of those $k$ ordinary letters. Put $m=n-k$ and $r=|B\setminus S|$. Each ordinary arc counted by $c_T$ contributes two. Edges at $x$ contribute $k-|B\cap S|+2r=k-b+3r$. When $j$ doubled letters remain, deleting one gives $[2j]_q$ if $x$ is still present and $[2j-1]_q$ otherwise. Thus, writing
$$
D_k=\prod_{j=1}^{m}[2j-1]_q\prod_{j=m+1}^{n}[2j]_q ,
$$
we have the exact formula
$$
q^b F=\sum_{\pi} z^{c_T(\pi)}
       \sum_{k=0}^{n} q^{k+3|B\setminus S_k(\pi)|} D_k . \tag{1}
$$
Here $S_k(\pi)$ denotes the first $k$ vertices of $\pi$. This identity holds for any doubled core. In particular, the exponent involving $B$ still depends on the order inside a mixed block.

## 2. The ordinary order polynomial

Let $W_T(z)=\sum_\pi z^{c_T(\pi)}$. For an ordinal sum with blocks $H$ of sizes $h$, interleave fixed internal deletion orders. The cross-block score counts pairs of positions in the direction of the block order. Reversing the order of the block alphabet makes this an ordinary inversion count. Its enumerator is the Gaussian multinomial, giving
$$
 W_T=C\prod_H \frac{W_H}{[h]_z!}, \qquad C=[n]_z! .
$$
Equivalently, the shuffle factor is the same if the internal orders are made transitive, in which case the full enumerator is $C$ and the internal factors are $[h]_z!$.

The triangle has $W_3=3z(1+z)$. A strong four has
$$
 W_4=z+6z^2+10z^3+6z^4+z^5=z(1+z)^2 P,\qquad P=1+4z+z^2 .
$$
To see the type is unique, the four outdegrees must be $2,2,1,1$. Name the degree-two pair $a\to b$ and the degree-one pair $c\to d$. Then $b$ beats both $c,d$, $a$ beats $c$, and $d$ beats $a$. The checker also enumerates all 64 labeled orientations, finds 24 strong ones, and checks all 24 orders of each.

Set $R=1+z+z^2$. Since $[3]_z!=(1+z)R$ and $[4]_z!=(1+z)^2R(1+z^2)$, we can write
$$
 W_T=3^t z^{t+u}\widehat W,\qquad
 \widehat W=\frac{C P^u}{R^{t+u}(1+z^2)^u}. \tag{2}
$$
The shuffle formula proves that $\widehat W$ is a polynomial with nonnegative integer coefficients. Equation (2) concerns the ordinary orders. We will use it **after bounding** the order-dependent terms of (1).

For a concrete check on the distinction, take $n=4$, let higher labels beat lower labels on $\{0,1,2,3\}$ except for $0\to3$, and set $B=\{0\}$. Let $F_{\rm lin}$ restore $3\to0$. Formula (1) over the 24 orders gives
$
 F=q^2+4q^3+13q^4+O(q^5),\qquad
 F_{\rm lin}=1+4q+13q^2+O(q^3).
$
At degree four, $R(1+z^2)F$ has coefficient 14 while $zP F_{\rm lin}$ has coefficient 17. Thus the homogeneous scalar identity already fails here. Both word polynomials are unimodal.

## 3. Exact comparison and first certificate

Let $\Delta f=(1-q)f$. All arrays are zero outside their indicated support. For fixed $b$, the retained part has
$$
 \max(0,b-k)\le r\le\min(b,n-k).
$$
Use this integer interval $I_k$ for $4\le n\le13$. For $14\le n\le49$ the larger interval $I_k=\{0,\ldots,n-k\}$ already works for all $b$ at once.

Given a polynomial $J$ and an integer interval $I$, form the following three **coefficientwise** extrema
$$
 \mathcal E(J,I)=
 \left(\min_{r\in I} q^{3r}\Delta J,\quad
       \max_{r\in I} q^{3r}\Delta J,\quad
       \max_{r\in I} q^{3r}\Delta^2 J\right).
$$
Define the triple of bounds by componentwise addition and multiplication
$$
 (L,U,V)=\widehat W\sum_{k=0}^n q^k\mathcal E(D_k,I_k). \tag{3}
$$
Let $\widetilde F=q^bF/(3^t z^{t+u})$. Each order in (1) is bounded term by term, since its actual $r$ belongs to $I_k$. Multiplication by the nonnegative monomial $z^{c_T(\pi)}$ preserves the inequalities. Summing that monomial over $\pi$ now supplies (2). Removing the common positive scalar and monomial gives
$$
 L\le\Delta \widetilde F\le U,\qquad \Delta^2 \widetilde F\le V .
$$
This step allows even independent choices of $r$ for each order and each $k$. It imposes no independence assumption on actual orders. The normalization is harmless because $c_T(\pi)\ge t+u$ and a positive scaling or translation leaves unimodality unchanged.

Let $A$ be the first index where $L$ is negative and $Z$ the last where $U$ is positive. If either is absent there is no dip. If $\Delta \widetilde F$ were negative at $i$ and positive at $j>i$, then $A\le i<j\le Z$. But the check
$$
 V_d\le0\quad(A<d\le Z) \tag{4}
$$
forces $(\Delta \widetilde F)_j-(\Delta \widetilde F)_i\le\sum_{d=i+1}^{j}V_d\le0$. This contradiction proves unimodality, including ties. It is the [first- and second-difference test][envelopes] applied to (1).

**Support and arithmetic.** The degree of $D_k$ is $n^2-m$. Including $q^k$, a shift of at most $3m$ and two differences gives degree at most $n^2+2n+2$. Multiplication by $\widehat W$ adds $n(n-1)-4(t+u)$ in $q$. The full padded range is therefore
$$
 0\le d\le 2n^2+n+2-4(t+u).
$$
The [Python checker](mixed-four-checks/check_orders.py) uses arbitrary-precision integers and direct zero-padded strided minima and maxima. It starts with $D_0$ and replaces $[2m-1]_q$ by $[2m]_q$ to get $D_{k+1}$. It verifies the word mass $n!\sum_k D_k(1)=(2n+1)!/2^n$, all exact division remainders and the support bounds. In (2), each prefix of the block cancellations is legal by the same shuffle formula for just those blocks.

The [intermediate table](mixed-four-checks/orders.txt) records passes for all 1,669 admissible triples $(n,t,u)$ with $10\le n\le49$ and $u\ge1$. Splitting by $b$ at $n=10,11,12,13$ gives 1,927 tests. All 95,685 entries tested in (4) are strictly negative. The [small table](mixed-four-checks/small.txt) adds 11 triples and 91 tests for $4\le n\le9$. This finishes the finite part of the proof.

## 4. Independent comparison by splitting blocks at the singleton

This version groups each deletion layer by the set of vertices deleted before $x$. It works with the full interval $0\le r\le m$ even at $n=10$.

For $S\subseteq \Omega$, write $S^c=\Omega\setminus S$, $k=|S|$ and $c(S)$ for the number of arcs from $S$ into $S^c$. Use $W_S$ for the order polynomial of the tournament induced by $S$, with $W_\varnothing=1$. All orders with prefix set $S$ have aggregate weight $z^{c(S)}W_S W_{S^c}$, since the two internal orders can be chosen independently. Define
$$
 E_k=\prod_{j=1}^k[2j]_q,\qquad O_m=\prod_{j=1}^m[2j-1]_q,\qquad
 M=\prod_H [h]_z!=(1+z)^{t+2u}R^{t+u}(1+z^2)^u .
$$
For each block $H$, let $s_H=|S\cap H|$. The polynomial
$$
 Q(S)=z^{c(S)}\prod_H
       {h\brack s_H}_z W_{S\cap H}W_{H\setminus S} \tag{5}
$$
has nonnegative coefficients. Both $S$ and $S^c$ inherit the ordinal sum structure. Applying the shuffle formula separately to them gives
$$
 z^{c(S)}W_S W_{S^c}=\frac{[k]_z![m]_z!}{M}Q(S).
$$
As $E_j=(1+q)^j[j]_z!$, we have $D_k[k]_z![m]_z!=C E_k O_m$. Consequently (1) becomes
$$
 q^b F=\sum_{S\subseteq \Omega}q^{k+3|B\setminus S|}\,
           \frac{C}{M}E_k O_m\,Q(S). \tag{6}
$$
For a single four the only nontrivial local factor in (5) is
$\displaystyle{4\brack s_H}_z W_{S\cap H}W_{H\setminus S}$.
For example, a one-versus-three split distinguishes a cyclic triple from a transitive triple. The mixed incidence enters through the actual membership of $B\setminus S$ in (6). No division of a unimodal sum is involved.

At fixed $k$, partitioning *all* ordinary orders by their prefix set now gives the identity
$$
 \sum_{|S|=k}Q(S)
   =\frac{M W_T}{[k]_z![m]_z!}
   ={n\brack k}_z\prod_H W_H . \tag{7}
$$
In particular, the shifts are retained until after the coefficientwise comparison, just as in (3).

### One common kernel per size and layer

Set $\alpha=\lfloor n/2\rfloor$, $\beta=\lfloor n/3\rfloor$ and $\gamma=\lfloor n/4\rfloor$. Define
$$
 M_*=(1+z)^\alpha R^\beta(1+z^2)^\gamma,\qquad
 J_k=\frac{C}{M_*}E_k O_m .
$$
For every admissible triple the ratio $M_*/M$ is a polynomial with nonnegative coefficients. Indeed $t+2u\le\alpha$, $t+u\le\beta$ and $u\le\gamma$. Also $M_*$ divides $C$. The three factors are the distinct cyclotomic polynomials of orders 2, 3 and 4, each dividing $[j]_z$ whenever its order divides $j$. This establishes polynomiality. The sign comparison needs only the nonnegativity of $(M_*/M)Q(S)$, which multiplies $J_k$ in (6).

Using (7) after taking the extrema, a second triple of bounds for the same normalized polynomial is
$$
 (L',U',V')=
 (1+z)^\alpha R^{\beta-t-u}(1+z^2)^{\gamma-u}P^u
 \sum_{k=0}^n q^k {n\brack k}_z
        \mathcal E(J_k,\{0,\ldots,m\}). \tag{8}
$$
Indeed the prefactor is $(M_*/M)\prod_H W_H/(3^t z^{t+u})$. The multiplier in front of each extremum has nonnegative coefficients, so (4) with the primed bounds suffices.

The [independent JavaScript checker](mixed-four-checks/check_splits.js) uses native BigInt, sliding extrema at stride three, exact Gaussian multiplication and the ratio $J_{k+1}/J_k=(1-q^{2k+2})/(1-q^{2m-1})$. For a factor $(1-q^a)/(1-q^d)$ it computes $y_i=p_i-p_{i-a}+y_{i-d}$ and verifies the trailing remainder. Before the prefactor in (8), the support bound is $2n^2+n+2-\deg_q M_*$, since $\deg_q(C E_k O_m)+k+2km=2n^2-2m$. Restoring the prefactor gives exactly the padded range in Section 3. The [full table](mixed-four-checks/splits.txt) passes all 1,669 triples with 67,391 strict comparisons and no zero or positive entries in the tested intervals.

## 5. Replay and independent coefficient audit

The two methods use different bounds, so the intervals $A<d\le Z$ can differ. The counts below concern $10\le n\le49$.

| Family | Certificate | Distinct triples | Tests | Strictly negative entries checked |
|---|---|---:|---:|---:|
| One four, otherwise transitive | Ordinary orders (3) | 40 | 86 | 1,984 |
| One four, otherwise transitive | Split subsets (8) | 40 | 40 | 1,278 |
| All admissible mixtures with a four | Ordinary orders (3) | 1,669 | 1,927 | 95,685 |
| All admissible mixtures with a four | Split subsets (8) | 1,669 | 1,669 | 67,391 |

For example, at $n=10,t=0,u=1$ the order test with $b=5$ gives $(A,Z)=(100,107)$ and the split test for every $b$ gives $(98,109)$. At $n=49,t=0,u=1$ the two all-incidence tests give $(2387,2461)$ and $(2397,2451)$.

The [coefficient audit](mixed-four-checks/audit_recurrence.py) independently evaluates the original last-letter recurrence and (6), without either envelope. It uses a power-of-two base $q$ strictly larger than the total word count $(2n+1)!/2^n$. Equality at this base is coefficientwise equality because the enumerator and the positive expansion have coefficient sums equal to that count. For (6), this follows also by summing the order weights at $q=1$ in (1). The program checks every individual split against the two unrestricted order polynomials. It verifies the layer sum underlying (7) against the independently computed order polynomial of the full core. To evaluate all masks together, for each vertex apply the matrix with rows $(1,1)$ and $(q^3,1)$ to the two membership choices in $S$. Its second row applies exactly the extra factor for a vertex in $B\setminus S$.

The [audit log](mixed-four-checks/recurrence.txt) covers all 81 ordered block lists containing a four for $4\le n\le10$. All 51,728 incidence masks with their lists matched, including 46,130 with a mixed four. For the one-four family there are 12,304 cases, of which 10,766 are mixed. At $n=10$ alone all $7\cdot14\cdot2^6=6,272$ mixed one-four cases matched. For $n=4$ direct scoring of all 22,680 multiset words under each of the 16 masks also agrees with the recurrence.

### Commands

Run from the [checker directory](mixed-four-checks/) with Python 3.10+ and a modern Node.js, using only their standard libraries. The first pair isolates the requested one-four family. The remaining commands regenerate the complete tables and audit.

~~~sh
python3 -B check_orders.py --first 10 --last 49 --one
node check_splits.js 10 49 --one
python3 -B check_orders.py --first 10 --last 49 --rows
node check_splits.js 10 49 --rows
python3 -B check_orders.py --first 4 --last 9 --rows
python3 -B audit_recurrence.py
~~~

The proof is a finite exact mathematical certificate with two implementations. It has no Lean formalization. The referenced research notes are pinned to the starting revision of the local repository.

[bg]: https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15
[issue]: https://github.com/1337isnot1337/solved-conjectures/issues/1263
[homogeneous]: https://github.com/Caleshu/math-conjectures/blob/7ab6fadb3c4e03cca11cc806f696f91125066df0/ResearchNotes/BressoudGoulden/HomogeneousFourVertexBlocks.md
[triangles]: https://github.com/Caleshu/math-conjectures/blob/7ab6fadb3c4e03cca11cc806f696f91125066df0/ResearchNotes/BressoudGoulden/OrdinalTriangleBlocks.md
[cutoff]: https://github.com/Caleshu/math-conjectures/blob/7ab6fadb3c4e03cca11cc806f696f91125066df0/ResearchNotes/BressoudGoulden/OneSingletonCutoff.md
[small]: https://github.com/Caleshu/math-conjectures/blob/7ab6fadb3c4e03cca11cc806f696f91125066df0/ResearchNotes/BressoudGoulden/TenVertexSingletonComponents.md
[rec]: https://github.com/Caleshu/math-conjectures/blob/7ab6fadb3c4e03cca11cc806f696f91125066df0/ResearchNotes/BressoudGoulden/RecurrenceAndSupport.md
[envelopes]: https://github.com/Caleshu/math-conjectures/blob/7ab6fadb3c4e03cca11cc806f696f91125066df0/ResearchNotes/BressoudGoulden/ThreeArbitraryOutneighbors.md
