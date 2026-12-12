# A singleton with at most three arbitrary outneighbors

**Theorem.** Let the ordinary vertices of a tournament be the transitive order $0,\ldots,n-1$, with higher rank beating lower rank. Double every ordinary letter. Add one copy of a letter $x$ that beats an arbitrary set $B\subseteq\{0,\ldots,n-1\}$ of at most three ordinary letters, and loses to the remaining ones. The tournamented major-index coefficient sequence is unimodal for every $n$. The rank set need not be consecutive. The **unrestricted** Bressoud–Goulden conjecture remains open.

This proof combines a [small-core exact result](TenVertexSingletonComponents.md) for $n\le9$, an [orientation-independent theorem](OneSingletonCutoff.md) for $n\ge50$, and a new exact certificate for every $10\le n\le49$. The intermediate certificate covers 250,790 choices of $(n,B)$, counting labeled ranks and the empty set. It proves more in that range: independently for each subset in the deletion expansion, its added shift can be chosen adversarially from a specified range. The method was suggested by GPT-6.3 Astra; MathResearchLab independently checked the derivation and ran the integer certificate.

## Exact deletion expansion

Write $[j]_q=1+\cdots+q^{j-1}$, $C=[n]_{q^2}!$, $E_k=\prod_{j=1}^k[2j]_q$, $O_m=\prod_{j=1}^m[2j-1]_q$, and $K_k=CE_kO_{n-k}$. For a set $S$ of $k$ ordinary ranks let $a(S)=2\sum_{i\in S}i-k(k-1)$. If $F_B$ is the enumerator and $H_B=q^{|B|}F_B$, then
$$
H_B=\sum_{k=0}^n\sum_{|S|=k}q^{k+a(S)+3|B\setminus S|}K_k .
$$
Indeed, use the [last-letter recurrence](RecurrenceAndSupport.md) and let $S$ be the set deleted before $x$. In each of the deleted and retained ordinary sets the orientation is transitive, so summing their separate orders supplies $[k]_{q^2}![n-k]_{q^2}!$. The ordinary deletion factors are $(E_n/E_{n-k})O_{n-k}$, giving $K_k$ after cancellation. Arcs from deleted to retained ordinary ranks contribute $a(S)$, because one subtracts $\binom{k}{2}$ from the sum of the deleted ranks. The arcs involving $x$ contribute $k-|B\cap S|+2|B\setminus S|$ before multiplying by $q^{|B|}$.

For any $S$ the extra shift is in $R_k=\{0,3,\ldots,3\min(3,n-k)\}$. Also $\sum_{|S|=k}q^{a(S)}=G_k$, the Gaussian binomial with upper index $n$, lower index $k$ and variable $q^2$, by the ordinary subset-sum formula. We use this identity only **after** bounding the shifted kernels, not as an independence assumption.

## Simultaneous certificate for all ranks

For each layer set $d_k=(1-q)K_k$ and $c_k=(1-q)^2K_k$. For arbitrary signed polynomials all comparisons below are coefficientwise, with zero extension. Define $\ell_k=\min_{r\in R_k}q^rd_k$, $u_k=\max_{r\in R_k}q^rd_k$, and $v_k=\max_{r\in R_k}q^rc_k$, and set
$$
L=\sum_kq^kG_k\ell_k,\qquad U=\sum_kq^kG_ku_k,\qquad V=\sum_kq^kG_kv_k.
$$
Each summand of the deletion expansion lies between the corresponding shifted first-difference bounds and below the shifted upper second-difference bound. Summing gives $L\le(1-q)H_B\le U$ and $(1-q)^2H_B\le V$. This holds even if shifts in $R_k$ are assigned separately for every $S$.

Let $A$ be the first index with $L_A<0$, and $Z$ the last index with $U_Z>0$. Use $+\infty,-\infty$ if the respective sets are empty. Any negative first difference followed by a positive first difference would occur at indices $A\le i<j\le Z$. But if $V_t\le0$ for $A<t\le Z$, the actual first differences cannot increase from $i$ to $j$, by summing the second-difference bounds. This tests true unimodality and handles ties.

The [checker](check-three-arbitrary-outneighbors.cpp) verifies $V_t\le0$ on this entire interval for each order 10 through 49. All computations are integer additions and subtractions: multiplication by $(1-q^a)/(1-q^b)$ is evaluated using $y_t=p_t-p_{t-a}+y_{t-b}$. Use $d_{k+1}/d_k=(1-q^{2k+2})/(1-q^{2(n-k)-1})$ and the usual Gaussian product. Each partial Gaussian product is a polynomial. All relevant second differences have degree at most $2n^2+5$, because $\deg K_k+k+2k(n-k)=2n^2-2(n-k)$ and $-2m+3\min(3,m)\le3$.

The checker uses 512-bit residues with signed comparisons. For every $n\le49$ the total word count $M=(2n+1)!/2^n$ satisfies $4M\le4\cdot99!/2^{49}<2^{511}$. A kernel difference or envelope coefficient has magnitude at most $4K_k(1)$ by the triangle inequality. A positive partial Gaussian has coefficient sum no more than $\binom nk$, and $\sum_k\binom nkK_k(1)=M$. Thus every sign comparison sees a value with absolute value at most $4M$, so the signed interpretation is exact. The divisions in the code are formal power series recurrences with constant term one and commute with reduction modulo $2^{512}$.

## Separate exact interpolation check

One can recover every actual rank polynomial without the envelopes. Write $P_B=(1-q)H_B$ and $T=P_\varnothing=(1-q)[2n+1]_q C O_n$. For $i<j$ outside $D$ and $Q=q^{2(j-i)}$,
$$
(1-Q)P_{D\cup\{i,j\}}=(q^3-Q)P_{D\cup\{i\}}+(1-q^3Q)P_{D\cup\{j\}}-q^3(1-Q)P_D.
$$
To prove this, in the subset expansion replace each marked factor $1+q^{2i}w$ with $q^3+q^{2i}w$. Their ratios satisfy exactly the displayed linear identity, as seen by clearing denominators, using $q^{2j}=Qq^{2i}$, and comparing coefficients of $w$. Apply the linear functional $w^k\mapsto (1-q)K_kq^{k-k(k-1)}$.

Let $J_d=P_{\{d\}}$. Then $J_0=qT$ and
$$
(1-q^{2d+3})J_d=q(1-q^{2d})J_{d-1}+(q^3-q^4+q^{2d+1}-q^{2d+3})T.
$$
For a proof put $D_i=\{0,\ldots,i-1\}$. Every transitive ordering has the same multiset major-index enumerator, so $P_{D_i}=q^iT$. Applying the two-rank identity to ranks $i,i+d$ gives this recurrence with $J_d$ replaced by $q^{-i}P_{D_i\cup\{i+d\}}$ on the left and $J_{d-1}$ replaced by $q^{-i-1}P_{D_{i+1}\cup\{i+d\}}$ on the right. Induction starting with the transitive prefix $d=0$ proves that these expressions are independent of $i$. The denominators have constant term one, and the degree bound guarantees that computation through degree $2n^2+5$ is sufficient. The actual first differences have magnitude at most $M$. The direct interpolation run checked all 250,790 actual rank sets in the intermediate range and found no dips. An independent small-order implementation matched the interpolation polynomials coefficient by coefficient against both the subset expansion and direct individual-letter deletion for all 254 rank sets with $1\le n\le8$.

To reproduce:
```
c++ -std=c++17 -O3 ResearchNotes/BressoudGoulden/check-three-arbitrary-outneighbors.cpp -o /tmp/check-bg-three
/tmp/check-bg-three 10 49
# Optional: run all individual rank sets by interpolation, bypassing the envelopes.
/tmp/check-bg-three 10 49 exact
```
