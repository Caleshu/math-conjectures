# One singleton and arbitrary doubled letters

Research note · 13 December 2026

**Theorem.** Take any tournament on $n+1$ letters. Give one letter multiplicity one and every other letter multiplicity two. The tournamented major-index polynomial is unimodal, for every $n\ge0$.

This includes every doubled core and every choice of the singleton's incident arcs. The argument below gives an exact, orientation-independent certificate for $1\le n\le49$, including the whole intermediate range $10\le n\le49$. For $n\ge50$ use the [existing all-orientation cutoff][cutoff]. The case $n=0$ has one word. The [unrestricted question][issue] allows other multiplicity profiles.

The proof uses the order expansion in the [mixed four-block note][mixed] and the idea of averaging opposite deletions as in [Cinna Davis's common-multiplicity argument][paired]. The new step is a lower bound for convolution by **any** ordinary order polynomial. A count of transitive triples controls the second moment of the possible shifts at every deletion. This permits three signed coefficient bounds to be propagated without enumerating tournaments or assuming that their order polynomials are unimodal.

## 1. Isolate the singleton

Let the ordinary tournament be $T$ on $n$ vertices. Let $B$ be the set beaten by the singleton $x$, and $b=|B|$. In a two-letter projection of a word, add position $i$ if the next letter beats the current one. Sum the scores of the projections to obtain $\mathrm{MAJ}$, and put $F=\sum_w q^{\mathrm{MAJ}(w)}$. Write $[a]_q=1+\cdots+q^{a-1}$.

Use deletion order, latest last occurrence first. For a permutation $\pi$ of the ordinary letters let $c_T(\pi)$ count arcs whose tail occurs before their head in that order. Define
$$
 W_T(z)=\sum_\pi z^{c_T(\pi)}, \qquad
 D_k=\prod_{i=1}^{n-k}[2i-1]_q\prod_{i=n-k+1}^n[2i]_q .
$$
If $S_k(\pi)$ consists of the first $k$ vertices, then
$$
 q^bF=\sum_{\pi}q^{2c_T(\pi)}
       \sum_{k=0}^n q^{k+3|B\setminus S_k(\pi)|}D_k . \tag{1}
$$

Indeed, [Bressoud and Goulden, Theorem 3.2][bg], grouped as a [last-letter recurrence][rec], assigns a deletion of multiplicity $a$ at remaining mass $M$ the Gaussian factor $\displaystyle{M-1\brack a-1}_q$ and a power of $q$ whose exponent is the total remaining multiplicity it beats. Deleting an ordinary letter with $i$ ordinary letters present therefore gives $[2i]_q$ before the singleton is deleted and $[2i-1]_q$ afterward. Deleting the singleton gives factor one. Each forward ordinary arc adds two. If $x$ is deleted after $k$ ordinary letters and $r=|B\setminus S_k|$, the arcs at $x$ add $k-|B\cap S_k|+2r=k-b+3r$, proving (1).

For an interval $b_0\le b\le b_1$ of possible outdegrees, let
$$
 I_k=\{\max(0,b_0-k),\ldots,\min(b_1,n-k)\}.
$$
It contains every possible $r$ in (1). Use backward differences $\Delta f=(1-q)f$ and zero-extend all arrays. Form **three lower bounds**, taking the minimum separately at every coefficient and separately for each of the three entries,
$$
 (p_1,p_2,p_3)=\sum_{k=0}^n q^k\min_{r\in I_k}
        q^{3r}\big(\Delta D_k,-\Delta D_k,-\Delta^2D_k\big). \tag{2}
$$
Writing $G=q^b F/n!$, we get
$$
 \big(\Delta G,-\Delta G,-\Delta^2 G\big)
 \ \ge\ \frac{W_T(q^2)}{n!}\,(p_1,p_2,p_3) \tag{3}
$$
coefficientwise. For each order the actual shift belongs to the allowed set, and translating the bounds by $2c_T(\pi)$ preserves them. Summing over $\pi$ proves (3). The occurrence of $W_T$ in this inequality requires no independence of the shift from the order.

## 2. A moment inequality at every ordinary deletion

Take a tournament $R$ on $j+1$ ordinary vertices. Write $d_v$ for its outdegrees and
$$
 g_v=|2d_v-j|,\qquad \mathcal G_j=\{g\in\mathbb Z:0\le g\le j,\ g\equiv j\pmod 2\}.
$$
The centered shift has magnitude $g_v$, which belongs to $\mathcal G_j$. If $\tau(R)$ is the number of directed triangles, then
$$
 \frac1{j+1}\sum_v g_v^2
    =\frac{j(j+2)}3-\frac{8\tau(R)}{j+1}
    \le\frac{j(j+2)}3 . \tag{4}
$$
In fact $\sum_v {d_v\choose2}={j+1\choose3}-\tau(R)$, since a transitive triple has exactly one vertex beating both others. Expand the squares using $\sum_v d_v=(j+1)j/2$. This also shows that the second-moment cap is sharp for the transitive tournament.

Let $P_R=W_R(q^2)/(j+1)!$, and similarly normalize each child by its own factorial. Condition on the first vertex of an order, then on the last, and average the two identities. The respective shifts are $2d_v$ and $2(j-d_v)$, in some order $j-g_v$ and $j+g_v$. Hence
$$
 P_R=\frac{1}{2(j+1)}\sum_v
    \big(q^{j-g_v}+q^{j+g_v}\big)P_{R-v}. \tag{5}
$$
The same child occurs in both halves. This pairing concerns ordinary orders only, after taking the singleton bounds.

## 3. Propagate a signed lower array

Fix any of the three signed polynomials $p$ from (2). Start with $f_1=p$ and build $f_{j+1}$ from $f_j$ as follows. For output index $s$ and $g\in\mathcal G_j$, set
$$
 x_g=3g^2-j(j+2),\qquad
 h_g=f_j(s-j-g)+f_j(s-j+g).
$$
Define
$$
 f_{j+1}(s)=
 \left\lfloor\frac12
 \min\left(
 \{h_g:x_g\le0\}
 \ \cup\
 \left\{\frac{x_a h_g-x_g h_a}{x_a-x_g}:
                      x_g<0<x_a\right\}
 \right)\right\rfloor . \tag{6}
$$
The first set is always nonempty. The floor is toward $-\infty$.

**Claim.** For every tournament $R$ on $j$ vertices, $f_j\le P_R p$ coefficientwise.

For one vertex this is equality. In (5), the induction hypothesis bounds each child product $P_{R-v}p$ below by the same $f_j$. Multiplication by the monomials preserves this lower bound even though $p$ may be signed. Thus the new coefficient is at least $\tfrac12\mathbb E h_g$ for the empirical distribution of $g_v$. By (4) this distribution satisfies $\mathbb E x_g\le0$. Any probability law with that constraint is a mixture of the atoms and two-point laws used in (6). To see this, pair mass at positive $x_a$ with mass at negative $x_g$ in proportions that give mean zero. Split atoms as needed, exhausting one of the two at each step. The nonpositive mean guarantees enough negative moment to exhaust the positive side. All remaining atoms have $x\le0$. The balanced pair has expected value $(x_a h_g-x_g h_a)/(x_a-x_g)$. This proves the claim by induction. In particular the gap choices may depend on the child tournament, since the inductive bound is uniform over all children.

Apply (6) to all three arrays and call the outputs at size $n$ respectively $l,h,v$. From (3),
$$
 l\le\Delta G,\qquad h\le-\Delta G,\qquad v\le-\Delta^2G . \tag{7}
$$
Let $A$ be the first index where $l$ is negative and $Z$ the last where $h$ is negative. An absent endpoint immediately rules out a dip. A negative first difference at $i$ followed by a positive one at $s$ would require $A\le i<s\le Z$. The certificate checks
$$
 v_d\ge0 \quad\text{for every } A<d\le Z . \tag{8}
$$
It follows that $(\Delta G)_s-(\Delta G)_i\le-\sum_{d=i+1}^s v_d\le0$, a contradiction. This includes ties. The positive scalar and monomial in $G$ do not affect unimodality.

The support range covers the full calculation. With $m=n-k$ we have $\deg_q D_k=n^2-m$. Adding $k+3m$ and two differences gives an upper bound $n^2+2n+2$ before (6). A step of size $j$ increases it by at most $2j$. The final arrays therefore use every index from 0 through $2n^2+n+2$ inclusive.

## 4. Two exact certificates

| Sizes | Method | Outdegree intervals | Individual $(n,b)$ covered | Checks in (8) | Zeros | Negative |
|---|---|---:|---:|---:|---:|---:|
| 1–9 | [Python](moment-small.txt) | 54 | 54 | 189 | 2 | 0 |
| 10–49 | [Python](moment-intervals.txt) | 476 | 1,220 | 15,680 | 0 | 0 |
| 1–9 | [C++](dual-small.txt) | 54 | 54 | 189 | 0 | 0 |
| 10–49 | [C++](dual-individual.txt) | 1,220 | 1,220 | 62,486 | 0 | 0 |

**First certificate.** The [Python checker](verify_moments.py) uses arbitrary-precision integers. It starts with $D_0$ and replaces $[2m-1]_q$ by $[2m]_q$ as $k$ increases. It checks exact polynomial division and the word mass $n!\sum_k D_k(1)=(2n+1)!/2^n$. It evaluates (2) on padded arrays and (6) by an integer scan. A candidate with $h_a$ at least the current integer minimum can be skipped, since the other endpoint is also at least that minimum. Taking the floor of the minimum before dividing by two and flooring again gives the same integer as (6), even for negative values.

For $n\le27$ the checker uses individual $b$. For $28\le n\le31$ and $32\le n\le37$ it partitions $0,\ldots,\lfloor n/2\rfloor$ into consecutive groups of lengths $\lfloor n/10\rfloor$ and $\lfloor n/6\rfloor$, respectively, truncating the last group. At $38\le n\le49$ it uses one group on this half. It reflects the ranges to cover the remaining outdegrees, removes any duplicated midpoint, and **checks both halves directly**. The program asserts exact coverage. The two zero bounds occur at $n=3$, $b=1,2$. Nonnegativity suffices.

**Independent certificate.** The [C++ checker](verify_dual.cpp) treats every $b$ separately and uses the dual inequality in place of the two-point minimization. For any $a\le0$ and $d>0$, the quantity
$$
 \left\lfloor\frac{\min_g(dh_g-a x_g)}{2d}\right\rfloor
 \ \le\ \tfrac12\mathbb E h_g
$$
is a valid lower bound, since $a\mathbb E x_g\ge0$. A lower convex hull proposes a slope $a/d$, and the program checks the intercept against every allowed gap. Taking the maximum with the constant lower bound $\lfloor\min_g h_g/2\rfloor$ is valid too. This proof needs no optimality claim for the proposed slope.

The second checker constructs each layer from scratch at the common scale $S/(2^n n!)$, with $S=2^{46}$. It starts from $(S,-S)$ and $(-S,2S,-S)$ and successively convolves with $[w_i]_q/(2i)$, where $w_i=2i-1$ or $2i$ as in $D_k$. It floors after each convolution. Nonnegative factors preserve lower bounds. Symmetry of $D_k$ makes the reflected first difference its negative, so reflecting its lower bound supplies the second array. This fixed scale is positive and the rounding is one-sided throughout.

Each convolution factor has mass at most one, so the resulting arrays have magnitude at most $2S+49<3S$ including accumulated rounding. The sliding sums have magnitude below $300S$. Adding at most 50 layers gives magnitude at most $150S$. The dual bound lies between the floored half-minimum and half-maximum of the paired values, by the constant candidate and by testing a gap with $x_g\le0$. The code checks the looser bound $200S$ at each stage. Thus the signed 64-bit sums and differences have ample range, including paired-value differences bounded by $800S$. The products with $x_g$ or differences of $x_g$ use signed 128-bit integers, with magnitudes below $2^{71}$ since $3j^2\le6912$. The recorded C++ run also enabled undefined-behavior checks.

Each certificate proves (8) throughout the finite range. Together with the [cutoff theorem][cutoff] this proves the stated result. The [cutoff's rational checks][cutcheck] were also replayed. The finite proof does not need a catalogue of unlabeled tournaments.

**Strength of the conclusion.** For $1\le n\le49$ the proof allows the shift parameter in (1) to be chosen separately for each order and each $k$ anywhere in its allowed interval for a fixed $b$. The actual choices made by the singleton are a special case.

## 5. What the ordinary order distribution changes

Let $\pi$ be uniform and write $C=\binom n2$. The ordinary shift has variance
$$
 3\,\operatorname{Var}(2c_T(\pi))
       = C+\sum_v(2d_v-n+1)^2 . \tag{9}
$$
Indeed $2c_T-C$ is a sum of signs, one per edge. Signs on disjoint edges are independent. On two edges meeting at a vertex their covariance is $1/3$ if both arrows enter or both leave, and $-1/3$ otherwise, by the six orders of a triple. The sum over unordered pairs at vertex $v$ of the corresponding $\pm1$ is $((2d_v-n+1)^2-(n-1))/2$. Expanding the variance gives (9).

For a concrete comparison at $n=10$, use the exact ordinary histogram without the relaxation (6). Denote the three arrays $W_T(q^2)(p_1,p_2,p_3)$ by $(L,-U,-V)$, **without** dividing by $10!$. The unrestricted interval $0\le r\le n-k$ corresponds to $b_0=0,b_1=n$. Compare it with fixing $b=5$. The band is written as the pair $(A,Z)$, so it tests $A<d\le Z$.

| Ordinary core | $3\,\operatorname{Var}(2c_T)$ | Unrestricted band | Positive $V$ entries there | Band at $b=5$ |
|---|---:|---:|---:|---:|
| Transitive | 375 | $(98,113)$ | 6 | $(102,109)$ |
| Near-regular | 55 | $(101,110)$ | 0 | $(103,108)$ |
| Irregular | 95 | $(101,110)$ | 0 | $(103,108)$ |

For the near-regular core use vertices $0,\ldots,9$ and $i\to j$ when $j-i$ modulo 11 is in $\{1,2,3,4,5\}$. For the irregular example reverse the pairs $(0,1),(0,2),(0,3),(3,6),(4,5)$ of that core. At fixed $b=5$ all three exact bands pass. The uniform certificate at $n=10,b=5$ covers the wider interval $(100,111)$ for every tournament. These examples measure the effect of $W_T$. The proof uses (4) at every stage and does not infer a band from the variance alone.

**Exact obstruction to the unrestricted interval.** For the transitive core $W_T(z)=[10]_z!$. The unrestricted test fails, for instance, at
$$
 V_{99}=440\,058\,695\,818>0,\qquad 98<99\le113.
$$
At those endpoints $L_{97}=2\,002\,830\,633\,271$, $L_{98}=-1\,346\,625\,938\,075$, $U_{113}=1\,346\,625\,938\,075$ and $U_{114}=-2\,002\,830\,633\,271$. The other five violations are in the [audit log](audit-bounds.txt). This is an obstruction to discarding all outdegree information in that certificate. It does not imply a dip in any word polynomial. For example, placing the singleton in the transitive order gives a Gaussian multinomial and the fixed-outdegree bound passes.

## 6. Reproduction and direct audit

The [audit script](audit_bounds.py) compares the saved tables and calculates ordinary order polynomials directly by deletion. It checks the moment cap and (9), and verifies the propagated inequalities against the actual convolutions coefficient by coefficient. It also calculates the original last-letter recurrence with the singleton present or absent and compares the two differences with the original order bounds. Polynomial evaluation in this last step uses a power-of-two base strictly larger than the word count, so coefficient recovery is exact.

All 1,099 labeled ordinary tournaments through $n=5$ were checked with all their singleton orientations. Ordinary histograms were also checked against all permutations there. With the three ten-vertex cores above and all 1,024 orientations each, the audit covered 36,938 rooted cases. Every individual C++ band was contained in its Python group band. The endpoints matched in all 415 groups of one outdegree. The audit supports the derivation, while the universal certificates supply the full coverage.

Use Python 3.10+ and C++17 with signed 128-bit integer support. The programs use no external datasets or packages. These commands replay the proof in the draft directory and compare the output against the saved logs.

~~~sh
set -eo pipefail
python3 -B verify_moments.py --first 1 --last 9 --rows | cmp - moment-small.txt
python3 -B verify_moments.py --rows | cmp - moment-intervals.txt
c++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined verify_dual.cpp -o /tmp/bg-one-dual
/tmp/bg-one-dual 1 9 --rows | cmp - dual-small.txt
/tmp/bg-one-dual 10 49 --rows | cmp - dual-individual.txt
python3 -B audit_bounds.py | cmp - audit-bounds.txt
~~~

Omit the pipes to print the results. The Python checker also accepts the optional flag `--individual` for a slower check without grouping. The result is a computer-assisted proof for this multiplicity profile. It has no Lean formalization.

### Sources

- D. M. Bressoud and I. P. Goulden, [Constant Term Identities Extending the q-Dyson Theorem, §3, Theorem 3.2][bg], 1985.
- Cinna Davis, [paired recurrence for equal multiplicities][paired] and [recent major-index results and scope][recent], 12 December 2026.
- The repository's [deletion recurrence][rec], [mixed four-block order expansion and sign comparison][mixed], and [orientation-independent cutoff][cutoff] with its [rational arithmetic checker][cutcheck], pinned to revision `c09b584`.

[bg]: https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15
[issue]: https://github.com/1337isnot1337/solved-conjectures/issues/1263
[paired]: https://github.com/1337isnot1337/solved-conjectures/blob/bfc20a1c818b1006dc65426ec6e9e1e0dbd86c4a/research/bressoud-goulden/common-multiplicity.md
[recent]: https://itsdavis.com/solved-conjectures/docs/research-results/bressoud-goulden-major-index/
[rec]: https://github.com/Caleshu/math-conjectures/blob/c09b584b926f39a03d652743ecbe06a2fbc27335/ResearchNotes/BressoudGoulden/RecurrenceAndSupport.md
[mixed]: https://github.com/Caleshu/math-conjectures/blob/c09b584b926f39a03d652743ecbe06a2fbc27335/ResearchNotes/BressoudGoulden/MixedFourVertexBlocks.md
[cutoff]: https://github.com/Caleshu/math-conjectures/blob/c09b584b926f39a03d652743ecbe06a2fbc27335/ResearchNotes/BressoudGoulden/OneSingletonCutoff.md
[cutcheck]: https://github.com/Caleshu/math-conjectures/blob/c09b584b926f39a03d652743ecbe06a2fbc27335/ResearchNotes/BressoudGoulden/check-one-singleton-cutoff-50.mjs
