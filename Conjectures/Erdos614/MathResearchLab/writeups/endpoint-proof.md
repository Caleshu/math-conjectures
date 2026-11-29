# Erdős #614 at the endpoint

**The endpoint bound holds for every $M\ge4$.** The proof gives $e(C)\le S_M(m)$ throughout the core range. It uses a finite integer check for $7\le M\le127$ and an analytic density argument for $M\ge128$. The small graph enumerations supplying the induction bases are in §5. Equality for the original problem is attained by a clique on $M$ vertices with $M-2$ pendant vertices.

**U2 is proved in full.** The first cycle in a core-deletion ordering needs at most $r+1-\varepsilon$ outside vertices. The suggested claim that validity forces an entire interval of orders to be absent from $K^*$ has an explicit counterexample in §5.

**U1 is proved for $m\ge10{,}000$**, with a more general exact-order lemma in §2. Its unrestricted finite remainder is open in this report. Sections 3–4 prove the edge inequality for those parameters without assuming U1.

Call a nonempty vertex set *good* if its induced graph has minimum degree at least two. Validity excludes a good set of size $M+1$. Write
$$
 S_M(m)=h(m)-(2M-1-m)=\binom{M-1}{2}+2(m-M).
$$

## 1. A short cycle proves U2

Let $Q=V(K^*)$, $|Q|=M$, and $R=V(C)\setminus Q$, $|R|=r$. Every $v\in R$ has at most one neighbor in $Q$, since otherwise $Q\cup\{v\}$ is good. Contract $Q$ to a root $o$, discarding the internal edges of $Q$. The resulting graph $J$ is simple, and every nonroot vertex retains its original degree. Thus $J$ has a cycle. Indeed, a forest component containing a nonroot vertex of positive degree has at least two leaves, and at least one would be a nonroot vertex. Put $E=e(J)=r+\varepsilon$.

There is an ordering starting with $o$ in which every later vertex has at most two earlier neighbors. To see this, first remove the vertices of $C$ of original degree two, in any order. Next use the deletions of current degree at most one that take $C[B]$ to $K^*$. Reverse these deletions, with $Q$ contracted. This establishes the claimed bound at every insertion.

Let $t$ be the first number of inserted nonroot vertices for which the prefix has a cycle. Just before insertion $t$ there are $t$ vertices including $o$, spanning a forest with at most $t-1$ edges. The insertion contributes at most two edges, as does each of the $r-t$ remaining insertions. Consequently
$$
 E\le(t-1)+2+2(r-t)=2r+1-t,
 \qquad t\le r+1-\varepsilon .
$$
Take a simple cycle in this first cyclic prefix and let $X$ be its nonroot vertices. Write $x=|X|$. Then $2\le x\le t\le r\le M-2$. If the cycle avoids $o$, it needs no attachments in $Q$. If it uses $o$, lift its two root edges to their original endpoints in $Q$. Let $A$ be the set of those endpoints. They may coincide. In either case $|A|\le2$, every vertex of $X$ has two distinct neighbors in $X\cup A$, and each vertex of $A$ has a neighbor in $X$. Other edges from $X$ to $Q$ can be ignored.

**Completion lemma.** Suppose $2\le x\le M-2$, put $p=M+1-x$, and let $X,A$ have the preceding support properties, allowing any $|A|\le p$. Validity implies that $Q$ misses at least $p-1=M-x$ edges.

**Proof.** We have $3\le p\le M-1$. Suppose $Q$ misses at most $p-2$ edges. If a missing edge has an endpoint $u\notin A$, choose a $p$-set $P\subset Q\setminus\{u\}$ containing $A$. This is possible since $p\le M-1$. Then $P$ misses at most $p-3$ edges, so all its vertices have at least two neighbors in $P$. In the remaining case every missing edge has both endpoints in $A$. Choose any $p$-set $P\subseteq Q$ containing $A$. Every vertex of $P\setminus A$ has $p-1\ge2$ neighbors in $P$. Every vertex of $A$ has at least $p-1-(p-2)=1$ neighbor in $P$ and another in $X$. In both cases $P\cup X$ is good of size $M+1$, a contradiction. ∎

Applying the lemma to the cycle gives the entire U2 inequality
$$
 \mu^*\ge M-x\ge M-t\ge M-1-r+\varepsilon .
$$
Since $e(C)=\binom M2-\mu^*+E$, this is precisely $e(C)\le S_M(m)$.

The same completion lemma verifies the flexibility statement in L4 by taking all attachments as $A$. In that setting $x=1$ is impossible because each outside vertex has at most one neighbor in $Q$. The case of no chosen outside vertices gives no completion statement and is discussed in §5.

## 2. An exact-order lemma for minimum degree three

Let $G$ be a simple graph of order $n$ with minimum degree at least three, and set
$$
 L=\lceil\log_2(n+1)\rceil,\qquad t=2L,\qquad F(L)=2L(12L+9).
$$
If $4n/7>10(t-1)$, then $G$ contains a good set of **every integer order from $F(L)$ to $n$**.

**Choosing vertices that can be added independently.** Pass to an edge-minimal spanning subgraph of minimum degree at least three. Good sets in this subgraph are good in $G$. Vertices of degree at least four form an independent set, since an edge between two such vertices could be deleted. If there are $a$ degree-three vertices and $b$ others, counting edges between the classes gives $4b\le3a$, so $a\ge4n/7$.

Choose an independent set $D$ of $t$ original degree-three vertices such that deleting $D$ leaves minimum degree at least two. After $j$ choices exclude the chosen vertices and all their original neighbors, at most $4j$ vertices in total. In the current graph all degree-two vertices are original neighbors of the deleted vertices, so there are at most $3j$ of them. Exclude their current neighbors as well, at most $6j$ vertices. There remains an original degree-three vertex to choose, since $a>10j$. Its deletion preserves the required minimum degree. This proves the assertion inductively.

Write $H=G'-D$, where $G'$ is the edge-minimal graph, and $T=N_{G'}(D)$. We have $|T|\le3t$, and all vertices of $H\setminus T$ have degree at least three in $H$.

**Finding a small good set containing $T$.** Start with $W=T$. If $u\in W$ has fewer than two neighbors there, it has a neighbor $y\notin W$, since $\delta(H)\ge2$. Start a breadth-first search at $y$, using $uy$ as the entering edge, and search outside $W$. Stop upon finding an edge back to $W$ other than the entering edge, or a nontree edge between discovered vertices. Expand in increasing depth, up to depth $L-1$. If neither event occurs, every expanded vertex has at least two distinct new children, since it lies outside $T$ and has degree at least three. There would be at least $2^{L+1}-1>n$ vertices through depth $L$. Thus one of the two events occurs.

In the first event, add the path from $y$ to the returning edge, with the two attachment edges to $W$. The return may be to $u$ by a different edge. In the second event, add the tree paths from $y$ to both ends of the nontree edge, together with that edge and $uy$. Their union outside $W$ is a cycle with a possibly empty path from $y$ to it. In either event at most $2L+1$ new vertices suffice, each new vertex has degree at least two in the enlarged set, and $u$ gains a neighbor. The total deficit $\sum_{w\in W}\max(0,2-d_W(w))$ falls by at least one. It starts at most $2|T|$, hence the process ends with a good $W$ of size at most
$$
 |T|+2|T|(2L+1)\le 3t+6t(2L+1)=F(L).
$$
Every subset of $D$ can be adjoined to $W$, since all three original neighbors of every member of $D$ are in $T\subseteq W$.

**Growing from $W$ while preserving this choice.** Given a good $U$ with $W\subseteq U\subsetneq V(H)$, we can add between one and $2L+1$ vertices of $H$ to obtain another good set. If some outside vertex has two neighbors in $U$, add it. Otherwise contract $U$ to a root, discarding its internal edges. The resulting graph is simple. All nonroot vertices retain degree at least three, since $T\subseteq U$.

This contracted graph has a cycle of length at most $2L+1$. Indeed, in the absence of such a cycle the radius-$L$ ball around any nonroot vertex would be a tree. A nontree edge in that ball would close a cycle of length at most $2L+1$ along the breadth-first tree. The center has at least three branches. At most one branch contains the exceptional root. In each of two other branches the vertices short of depth $L$ have at least two children. The ball has at least $1+2(2^L-1)>n$ vertices, impossible. Lift the cycle as in §1. Its nonroot vertices are the desired addition, since the full $U$ is retained.

Iterate to reach all of $H$. At a stage of size $u$, adding any number of vertices of $D$ gives all orders in $[u,u+t]$. Successive stage sizes differ by at most $2L+1=t+1$. These integer intervals therefore cover every order from $|W|$ through $|H|+t=n$. This proves the lemma.

**Numerical range.** For $10{,}000\le n<2^{14}$ one has $L=14$, $F(L)=4956\le n/2$, and $4n/7>10(2L-1)$. For $2^p\le n<2^{p+1}$, $p\ge14$, we have $L=p+1$ and $F(p+1)\le 2^{p-1}$. The initial check is $F(15)=5670\le8192$. The quotient $F(L+1)/F(L)$ is less than two for $L\ge3$, by expansion of the quadratic. The inequality $4n/7>10(2L-1)$ also holds at $p=14$ and persists under doubling. In particular the lemma gives U1 throughout $n\ge10{,}000$.

If $M\ge4955$ and $M+2\le m\le2M-2$, take $n=m$. For $m\ge10{,}000$ the preceding argument applies because $M+1\ge m/2+2$. Otherwise $L\le14$, $M+1\ge4956\ge F(L)$, and $4m/7\ge4(4957)/7>270\ge10(2L-1)$. Thus every order needed by the fixed-$M$ induction is covered.

## 3. Core reductions and the induction

We prove the strong bound for increasing $M$, and for fixed $M$ by increasing core order $m$. The smaller-$M$ hypothesis is used only in the finite splitting argument in §4. The bases $M=4,5,6$ are established in §5. Here is a verification of L1–L3 and the remaining algebra in L4.

**L1.** For any valid graph $H$ on $N=2M-2$ vertices, delete vertices of current degree at most one until the 2-core remains. If its order is $c$, at most $N-c$ edges were deleted. For $0\le c\le M$ we have $\binom c2-c\le\binom M2-M$ by convexity and comparison at the two endpoints. This gives the required bound, including the empty core. The case $c=M+1$ contradicts validity. For $c\ge M+2$, the strong bound on the core implies $e(H)\le S_M(c)+N-c\le h(c)+N-c=h(N)$. Validity is inherited by every induced subgraph.

**L2 and L3.** Let $B$ be the vertices of original degree at least three in a minimum-degree-two core $C$. Put $b=|B|$, $D=V(C)\setminus B$, and $Q=V(\operatorname{core}_2(C[B]))$, with $c=|Q|$. Deleting $D$ costs $2|D|-e(C[D])$ edges. Peeling $C[B]$ to $Q$ costs at most $b-c$ more. In particular
$$
 e(C)\le \binom c2+2(m-c)-(b-c)-e(C[D]).
$$

* If $c=0$, this is a deletion ordering with each current degree at most two, so $e(C)\le2m-3$ by counting the last two deletions separately. For $M\ge6$, $\binom{M-1}{2}-2M\ge-2$, which suffices. For the $M=5$, $b\ge M$ case of L3, $C[B]$ is a forest and $e(C)\le2(m-b)+b-1\le 2m-6$.
* If $3\le c\le M-2$, then $\binom c2-2c$ is increasing in this range. Subtracting the displayed upper bound from $S_M(m)$ gives a difference at least $M-6+(b-c)$, by setting $c=M-2$ in the quadratic term. This suffices for $M\ge6$, and for $M=5$ when $b\ge M$.
* If $c=M-1$, write $p=|D|$. The crude bound before any savings is $\binom{M-1}{2}+2(m-c)=S_M(m)+2$. Two units of savings suffice. If $b-c\ge2$, the displayed estimate supplies them. If $b=c$, then $p\ge3$. When $e(C[D])=0$, any two vertices of $D$ each have two neighbors in $Q$, so adjoining both to $Q$ is forbidden. When $e(C[D])=1$, adjoining the endpoints of its one edge is forbidden, since each has another neighbor in $Q$. Thus $e(C[D])\ge2$. Finally suppose $b=c+1$, with extra vertex $v$. One unit comes from its deletion in $C[B]$. A missing edge of $Q$, an edge inside $D$, or $d_Q(v)=0$ supplies the second. In the remaining case $d_Q(v)=1$ and $D$ is independent. Since $d_C(v)\ge3$, it has a neighbor $w\in D$. The other neighbor of $w$ lies in $Q$, so $Q\cup\{v,w\}$ is forbidden.
* The values $c=1,2$ cannot be orders of a nonempty simple 2-core. The case $c=M$ was proved in §1, and $c=M+1$ contradicts validity. If $M+2\le c<m$, the same deletion count gives $e(C)\le e(C[Q])+2(m-c)\le S_M(c)+2(m-c)=S_M(m)$ by induction at fixed $M$.
* If $c=m$, then $\delta(C)\ge3$. Section 4 supplies precisely the required edge bound.

This also proves the edge conclusion of L2 without needing a convention for counting threads. L1 then gives the asserted endpoint. The example in the introduction is valid because any $M+1$ vertices include a pendant vertex, and it has exactly $\binom M2+M-2$ edges.

## 4. The edge bound in the minimum-degree-three case

Let $G$ be a putative valid graph with $\delta(G)\ge3$, $M+2\le m\le 2M-2$, and put $s=M+1$, $N=2M-2$. The following facts give upper bounds on the number of edges in *any* $q$-set of $G$.

**Extending a good set.** From a good $U$ of size $u<s$ one can add a nonempty piece of size at most
$$
 b(u)=\min\{N-u,\,2\lfloor\log_2(N-u+2)\rfloor+1\}.
$$
Each piece uses at most two specified vertices of the preceding set for support. A vertex with two neighbors in $U$ is a one-vertex piece. Otherwise contract $U$ as in §2. There are at most $N-u+1$ vertices in the contraction, with minimum degree three off the root. In the ball argument of §2 take $L=\lfloor\log_2(N-u+2)\rfloor$. The tree lower bound $2^{L+1}-1>N-u+1$ gives the required cycle. Its root edges specify the two possible support vertices.

**Crossing the target from a dense set.** Suppose a $q$-set $Q$, with $q<s$, has internal minimum degree at least $d\ge2$. Start at $Q$ and extend until first reaching or passing $s$. Just before the last step the size is some $u$ with $q\le u<s$. There have been at most $u-q+1$ steps including the last one. Mark the vertices of $Q$ used by their specified support edges. There are at most $2(u-q+1)$ marked vertices. The actual overshoot $j$ satisfies $0\le j\le u+b(u)-s$. An overshoot zero gives a forbidden set directly. For a positive overshoot, if
$$
 q\ge 2(u-q+1)+j,\qquad d\ge j+2,
$$
delete any $j$ unmarked vertices of $Q$. The vertices left in $Q$ retain at least two internal neighbors. Every added vertex retains the support it had at its insertion, including any support from earlier pieces. This gives a forbidden $s$-set.

**Sampling above the target.** If $q\ge s$ and a $q$-set has internal minimum degree at least $d$, fix $d$ neighbors of each vertex within it. With $\binom ij=0$ for $j<0$ or $j>i$, the number of $s$-sets containing a given vertex and at most one of its fixed neighbors is
$$
 \binom{q-1-d}{s-1}+d\binom{q-1-d}{s-2}.
$$
If $q$ times this number is less than $\binom qs$, some $s$-set is good.

### Analytic bound for every $M\ge128$

Set $K=\lceil\log_2(2M-1)\rceil$ and $d=2K+2$. Every $q$-set with $q>3M/4$ has internal minimum degree at most $d-1$. For $q<s$, a crossing from a set of minimum degree $d$ has $j\le2K$. There are at most $2(s-q)$ marks, and $q\ge2(s-q)+2K$ follows from $q>3M/4$ and $M/4\ge 2+2K$. The crossing argument applies. For $q\ge s$, choose a uniform $s$-set of $Q$. Conditional on a given vertex belonging to it, the probability that any fixed $d-1$ neighbors are all omitted is at most $((q-s)/(q-1))^{d-1}\le 2^{-(d-1)}$, by sampling without replacement. If the vertex has fewer than two chosen neighbors, one of $d$ such omissions occurs. Summing over vertices bounds the failure probability by $qd/2^{d-1}<1$, since $q<2^K$ and $2K+2<2^{K+1}$ here.

Both $2K+1\le M/6$ and $2+2K\le M/4$ hold in this range. For $2^i\le M<2^{i+1}$ use $K\le i+2$. The resulting inequalities $2i+5\le 2^i/6$ and $2i+6\le 2^i/4$ hold at $i=7$ and persist under doubling.

Peel to $p=\lfloor3M/4\rfloor$ vertices. This gives $e(G)\le \binom p2+(M/6)(m-p)$. The difference of this upper bound and $S_M(m)$ is largest at $m=2M-2$, by its slope. At that endpoint the upper bound is at most
$$
 \tfrac12(3M/4)^2+(M/6)(2M-3M/4)=47M^2/96<M^2/2.
$$
Indeed $x^2/2+(M/6)(2M-x)$ increases from $p$ to $3M/4$. Meanwhile $S_M(2M-2)=(M^2+M-6)/2\ge M^2/2$. This proves the strong bound throughout the range.

### Finite inequalities for $7\le M\le127$

The accompanying file [astra_verify.py](astra_verify.py) verifies integer inequalities only. Its graph-theoretic justification follows.

1. **Degree peeling.** For each $q$ compute an upper bound $D_q$ on the minimum degree of every $q$-set. For $q\ge s$ use the sampling inequality above, giving $D_q=d-1$ at the first sufficient $d$, or $q-1$ if there is none. For $q<s$ inspect each possible last size $u=q,\ldots,s-1$. Put $j_{\max}=u+b(u)-s$. Values $j_{\max}\le0$ impose no condition on $d$ beyond $d\ge2$. If $2(u-q+1)+j_{\max}>q$ at a positive value, use the trivial bound $D_q=q-1$. Otherwise $d=\max(\{2\}\cup\{j_{\max}+2:j_{\max}>0\})$ suffices for every possible crossing, giving $D_q=\min(q-1,d-1)$. Set $E_0=0$ and $E_q=\min(\binom q2,E_{q-1}+D_q)$. Deleting a minimum-degree vertex inside a $q$-set proves the edge bound $E_q$ by induction on $q$. In particular $E_m\le S_M(m)$ suffices.
2. **A partition when the degree bound alone is insufficient.** Choose a good set $A$ of greatest size $a\le M$, put $R=V(G)\setminus A$, and write $r=|R|$. Such an $A$ exists. A shortest cycle of length $g\ge5$ has no chord, and an outside vertex with two neighbors on it would give a cycle of length at most $\lfloor g/2\rfloor+2<g$. Every cycle vertex needs an outside neighbor by minimum degree three, hence $2g\le m$. Shortest cycles of length three or four also fit in $M$. Every vertex outside $A$ has at most one neighbor in $A$, by maximality or validity, so $R$ is good and $r\ge3$. The case $a<r\le M$ contradicts the choice of $A$. There are at most $r$ crossing edges. If $a<M$, two adjacent vertices of $R$ with neighbors in $A$ would give a good $(a+2)$-set, contradicting maximality or validity. The vertices of $R$ incident to a crossing edge therefore form an independent set. If it is nonempty, any member has two neighbors in $R$ outside that independent set. Hence the cut has size at most $r-2$ in this case.
3. **Bounds when one order is absent.** Let a good $q$-set miss order $p\ge3$. If $p=q$ the case is impossible, and if $p>q$ use $\binom q2$. For $p=3$, triangle-freeness gives $e\le\lfloor q^2/4\rfloor$. To see this, sum the degree sums of endpoints over edges. Each sum is at most $q$, while $\sum_v d_v^2\ge 4e^2/q$. For $p=4$, absence of a 4-cycle gives $\sum_v\binom{d_v}{2}\le\binom q2$ by counting pairs of endpoints of two-edge paths. The same square-sum inequality gives $e\le\lfloor q(1+\sqrt{4q-3})/4\rfloor$. For $p\ge5$ set $N'=2p-4$. If $p<q\le N'$, apply the strong induction hypothesis $S_{p-1}(q)$. If $q>N'$, every $N'$-subset has at most $\binom{p-1}{2}+p-3$ edges by the smaller-parameter endpoint. Averaging gives
$$
 e\le\left\lfloor\frac{\binom q2}{\binom{N'}2}
        \left(\binom{p-1}{2}+p-3\right)\right\rfloor .
$$
    Denote these bounds by $T(q,p)$, with $-1$ for an impossible case. An edge count above $T(q,p)$ forces order $p$. Every order passed to this test has $p\le M$, so the invocation of induction is strictly downward in $M$.
4. **Bounds when several orders are absent.** Take the minimum of their individual bounds. Also, if all orders $3,\ldots,g$ are absent, every $g$-subset is a forest. A cycle in such a subset would give a good set on its own vertices. Averaging its at most $g-1$ edges gives $e\le\lfloor q(q-1)/g\rfloor$ for $2\le g\le q$. The code uses the largest available initial interval, with $g=2$ giving the trivial bound.
5. **Checking both sides.** Enumerate $a,r$ from step 2 and edge counts $a\le e_A\le E_a$, $r\le e_R\le E_r$. An order $x$ forced in $A$ forbids $s-x$ in $R$, and conversely, since unions of disjoint good sets are good. Test $3\le x\le s-3$ in each direction. The set $R$ also misses every order from $a+1$ to $M$ by maximality, and every order from $3$ to $s-a$ by adjoining that set to all of $A$. Apply step 4 on each side. For a fixed $e_A$, the code tests $e_R$ downward and stops at its largest surviving value, since this maximizes the total for that $e_A$. Adding the cut bound from step 2 yields the asserted upper bound on $e(G)$.

Running `python3 astra_verify.py` checked all 7,744 parameter pairs. The degree bound sufficed for 7,638 pairs. The remaining 106 passed the partition test. The maximum computed upper bound minus $S_M(m)$ over all pairs was zero. A second implementation recomputed the degree bounds, then explicitly enumerated all 906,517 edge-count tuples in the 106 split cases whose total could exceed the target, subject to the two degree-peeling bounds and the cut bound. Every tuple failed at least one of the forbidden-order tests. The verification uses exact binomial coefficients and integer square roots. Together with §§1 and 3 and the base checks below, this completes the endpoint proof.

## 5. Graph enumeration and two checks on the hand-off

The table counts isomorphism classes of valid graphs of minimum degree at least two. In every row the number with minimum degree at least three is zero. Each entry in a series corresponds to the indicated orders from left to right.

| $M$ | Orders $m$ | Valid counts | Maximum edges |
|---:|:---|:---|:---|
| 4 | 6 | 5 | 7 |
| 5 | 7, 8 | 9, 30 | 9, 11 |
| 6 | 8, 9, 10 | 25, 62, 250 | 12, 13, 16 |
| 7 | 9, 10, 11, 12 | 54, 156, 516, 2298 | 13, 15, 18, 22 |
| 8 | 10, 11, 12, 13, 14 | 169, 393, 1149, 5162, 35604 | 15, 18, 19, 24, 29 |
| 9 | 11, 12 only | 555, 1064 | 19, 20 |

For $M=4,5,6$, I reran the full streams using the supplied checker. These are the only graph enumerations required by the endpoint proof.

~~~sh
for M in 4 5 6; do
  for m in $(seq $((M+2)) $((2*M-2))); do
    geng -q -d2 "$m" | ./check2 "$M"
  done
done
~~~

For the larger rows I enumerated valid graphs by vertex extension, then used nauty's shortg to remove isomorphs, pickg to filter by minimum degree, and the supplied check2 on all retained minimum-degree-two candidates. The following recurrence specifies the enumeration.

* Store the valid graphs with minimum degree at least one and at most two leaves. Initialize at orders $M-1,M$ from geng, where validity is automatic.
* From a stored parent add a new vertex with each possible nonempty neighborhood for which that new vertex is of minimum degree in the result. Retain the child if it has at most two leaves and is valid. A new leaf cannot participate in a good set, so validity is then automatic. Also extend a stored graph with no leaves by a disjoint $K_2$.
* Deduplicate at each order. This recurrence is exhaustive. In a graph of minimum degree two, removing a minimum-degree vertex creates at most two leaves if its degree is two, and creates none if its degree is larger. In a graph with leaves, remove one leaf. Unless its component is $K_2$, the resulting minimum degree is at least one, and the number of leaves cannot increase. In the exceptional case remove the whole $K_2$. All parents are valid by heredity.

For $M=7$ I also ran a separate vertex-extension calculation starting with all graphs of order seven. It kept all valid graphs through order ten, then minimum degree at least one at order eleven and at least two at order twelve. Those cutoffs are exhaustive since deleting one vertex lowers each surviving degree by at most one. It reproduced the table, including all 516 and 2298 graphs in the two new orders. The $M=9$ graph enumeration was stopped after the two reported orders. Section 4 covers its endpoint independently.

**Counterexample to the proposed interval of absent orders.** With $M=8$, use the graph6 string `M???OIKFAECWc?W?_`. With vertices numbered from zero, its 2-core inside $B$ has vertex set $Q=\{4,5,6,7,8,9,10,11\}$ and ten edges. There are $r=6$ outside vertices and $19$ edges overall, so $\varepsilon=19-10-6=3$. Inside $Q$ the cycles $(4,8,5,9,4)$ and $(4,6,10,7,5,8,4)$ witness orders four and six. Both lie in the proposed interval $[3,6]$. The supplied checker verifies validity on all nine-vertex sets and classifies this input under $k^*=M$.

~~~sh
printf '%s\n' 'M???OIKFAECWc?W?_' | ./check2 8
# M=8 n=14 valid=1 max_e=19 ... k*=M: 1 (max 19 M???OIKFAECWc?W?_)
~~~

**The empty-set qualification in L4.** The literal hypotheses on $X$ in the hand-off allow $X=\varnothing$. Then the asserted conclusion would be $\mu^*\ge M$. In the given $\Gamma_6$, $K^*$ is the five-vertex clique minus $ab$, together with $v$ and its two edges to $a,b$. Hence $\mu^*=15-(10-1+2)=4$. Its graph6 string is `I^~?GC@@G`. Running the following command gave one valid graph, 16 edges, and $k^*=6$.

~~~sh
printf '%s\n' 'I^~?GC@@G' | ./check2 6
~~~

More generally, in the stated construction any good set meeting a degree-two vertex of the added cycle must contain that whole cycle, by propagation around its non-$v$ path. Reaching $M+1$ vertices requires exactly two vertices of the old clique. Each would have to be adjacent to $v$ and to the other one, which fails because $ab$ was removed. Avoiding the added degree-two vertices leaves only $M$ available. This verifies the claimed validity. The count $b=M$ applies for $M\ge5$. At $M=4$ the old clique vertices have degree two. The nonempty form of L4 used in §1 has no empty-set exception to handle.

For the relation with the one-sided function in the literature, taking graph complements gives the parameters $q(M-1,2,M-3)$ in the notation of Pikhurko and Thomason. Their definition and previously proved parameter ranges appear in §§1 and 4. [Pikhurko and Thomason, *Disjoint subgraphs of large maximum degree*](https://pikhurko.github.io/E/PikhurkoThomason02dm.pdf)
