# Directional localization on products of complete graphs

## Statement and source

John Jones and William B. Kinnersley, [The Directional Localization Game on Graphs](https://arxiv.org/html/2609.01745v1#S6), Question 6.1, ask for the partial-feedback directional localization number of the binary cube $Q_n$. Corollary 3.9 bounds it between $n$ and $n+1$.

**Theorem.** For every $n\ge1$, the partial-feedback directional localization number is $n$. More generally, if $H=K_{q_1}\square\cdots\square K_{q_n}$, put $t_i=q_i-1\ge1$, $m=\min_i t_i$, and $D=\sum_i t_i$. Then
$$
\zeta_d(H)=1+D-m.
$$

The game is as in Section 2.1: probes are simultaneous; if a probe is not a hit, the robber reports one neighboring vertex on a shortest path to the target. After an unresolved round he can stay or move one edge. A unique possible location wins immediately.

## Binary cube: direct proof

Represent vertices by binary words. Fix a base word $b$. Probe $b\oplus e_i$ for every $i\in[n]$, where $e_i$ flips coordinate $i$. A hit determines the robber. If none hits, let $j_i$ be the changed coordinate in the reply to the $i$-th probe. If $j_i=i$, the robber agrees with $b$ in coordinate $i$; otherwise the robber differs from $b$ in coordinate $j_i$. The all-diagonal transcript identifies $b$.

If there is a nondiagonal reply $j_i=j\ne i$, probe $j$ cannot reply diagonally, because the robber differs from $b$ at $j$. So $j_j\ne j$ is another mismatch. Correct both at the base. Every compatible robber location has distance reduced by two; the subsequent robber move can restore at most one. Starting with distance at most $n$, repeat until the known distance is at most two. At that point a hit, all-diagonal transcript, or two disclosed mismatches determines the whole word. Thus the cops win in at most $\max(1,n-1)$ rounds.

For the lower bound, keep both endings of one prefix (a word of length $n-1$) possible after each probing phase. Initially all vertices are possible. After movement, each of the $n$ prefixes in the closed radius-one ball of that prefix is possible with both endings. With $n-1$ probes, one such prefix is missed. For every probe, reply by changing a prefix coordinate where it differs from the missed prefix. Both endings survive simultaneously. This invariant defeats every proposed bounded-time strategy.

## Unequal alphabet sizes

The same lower bound uses all $q_i$ symbols of a last coordinate with $t_i=m$, and the closed radius-one ball in the other coordinates contains $1+D-m$ prefixes. When fewer probes are used, choose a missed prefix; each probe can report the required differing symbol in a prefix coordinate.

For the upper bound maintain a word $b$ and a certified set $C$ of coordinates, with at most one incorrect coordinate in $C$ just before a round. Start with $C=\varnothing$. Choose a pivot $j\notin C$; label the alternatives to $b_i$ by $1,\ldots,t_i$ independently in each coordinate.

Start with the probe at $b$ and each word changing a single coordinate $i$ to alternative $r$. Omit the $m$ probes changing $j$ to $r\le m$. For every $i\in C,r\le m$, replace its single-change probe by the paired change at $i,j$ to alternatives with the same label $r$. This gives $1+D-m$ simultaneous probes.

If no probe hits, let $I$ be the set of coordinates at which a reply discloses a robber symbol different from the original $b$. The base probe guarantees $I\ne\varnothing$. Correct $b$ on $I$. If $|I|\ge2$, reset $C$ to empty: after the robber move the Hamming distance has decreased by at least one.

If $I=\{i\}$ with reported alternative $r$, the single-change probe at $(i,r)$ must have been omitted or replaced. Otherwise it agrees with the robber at $i$, and any non-hit reply would disclose another mismatch. Thus $r\le m$ and $i\in C\cup\{j\}$.

* If $i=j$, the paired probe for each $h\in C$ and label $r$ agrees with the robber at $j$. Since no second correction is disclosed and no hit occurs, that probe must disclose agreement with the old base at $h$. All of $C$ is correct.
* If $i\in C$, the correction resolves the sole possible error in $C$, and the paired probe for $(i,r)$ agrees at $i$. Its response must disclose agreement at $j$.

In either case enlarge $C$ by $j$. All coordinates of the enlarged set are now correct, and at most one can become incorrect during a robber move. The distance never increases from one round to the next; at most $n-1$ rounds correct two or more coordinates. Between resets at most $n-1$ unresolved rounds can enlarge $C$. If every coordinate is certified the precise location is known. This proves a uniform bound of $n^2$ rounds.

## Attribution and verification

The lower bounds agree with the source's Theorem 3.8 and Corollary 3.9. The small cases are known; Xiaojian Zeng's *Three Probes Suffice for Directional Localization on the Three-Cube* handles dimension three, and SCOPE 2026 reported finite strategies in dimensions three and four. The arguments here cover all dimensions and arbitrary alphabet sizes. AI-assisted research with independent mathematical checks; not externally refereed or Lean-formalized. No claim of historical priority.
