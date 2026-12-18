# The reverse-reply strategy wins the permutation avoidance game

**Result.** [Ulfarsson, Conjecture 2.9](https://arxiv.org/html/2603.16004#S2) holds for every pattern length $k\ge3$. In fact, for every $k \ge 2$, the bound
$$
n \ge k+(k+1)^2(k-1)^2+1
$$
suffices. For $k=5$ this is $n\ge 582$. No sharp threshold is claimed.

## Reduction to a witness

A position has forbidden set $F\subseteq S_k$, and consists of the length-$n$ permutations avoiding every member of $F$. A pattern is legal if one of these permutations contains it, as in Definition 1.1 of the source. Write $p^r$ for the reversal of $p$.

Suppose $F$ is reversal-closed and $p$ is legal. It is enough to find a length-$n$ permutation that avoids $F\cup\{p^r\}$ and contains $p$: reversing it witnesses the legality of the reply $p^r$ after $p$. In particular, the reply then leaves a reversal-closed forbidden set. Since $p^r\ne p$ for $k \ge2$, and every move makes a new pattern forbidden, the second player wins if such witnesses always exist.

## Monotone runs and their finite shadows

An interval of a permutation is a set of consecutive positions whose entries form a consecutive set of values. In a *run family*, one marked entry of a fixed frame is replaced by a monotone interval of length $L\ge1$ in a fixed direction. Every entry outside the run is either left or right of all run entries and either below or above all run entries. Thus the pattern induced by a set of outside entries and some run entries depends on the chosen outside entries and the number of run entries, not on their locations within the run. Consequently the set of $k$-patterns appearing in any member of the family is contained in the set appearing when $L=k$.

Take a length-$n$ avoider of $F$ containing $p$, and fix a copy of $p$ in it. The remaining points lie in $(k+1)^2$ cells defined by the position and value gaps of this copy. By the stated bound on $n$, a cell contains at least $(k-1)^2+1$ points. Erdős–Szekeres gives a monotone subsequence of length $k$ in that cell. Restrict to it and the original copy of $p$. The new points are a monotone interval in this restriction, so this defines a run family that avoids $F$ at every length and that contains $p$ in every member. The family has a member of length $n$.

## Eliminating the reverse occurrence

Start with this family. If its length-$n$ member avoids $p^r$, the witness is found. Otherwise, fix a copy of $p^r$ using $j$ run entries and a set $S$ of outside entries. Here $j\ge 1$, because the outside entries are just the original copy of $p$.

For any $m\ge0$, use the family member whose run has $j+m$ entries. By the shadow property, $S$ and the first $j$ run entries still form $p^r$. In the restriction to $S$ and the entire run, the last of those $j$ entries has been inflated to a monotone interval of length $m+1$. This restriction avoids $F$; hence so does its reversal. We have obtained a new family, consisting of **inflations of a single entry $u$ of $p$** in the opposite monotone direction, for every length of the inflation. Moreover, $u$ lies in a monotone interval of $p$ of size at least $j$ in that direction, namely the reversal of the $j$ entries selected in the copy of $p^r$.

Now let $s$ be the size of a largest monotone interval $I$ of $p$ containing $u$ in the direction of this point inflation. In the inflated permutation, $I$ together with the newly inserted entries is itself a monotone interval, so we view that whole interval as the run. If an occurrence of $p^r$ used $j\le s$ entries of this run, we could replace them by $j$ entries of $I$ and obtain $p^r$ inside $p$. That is impossible. Thus any reverse occurrence uses at least $s+1$ run entries. Apply the preceding restriction-and-reversal construction to such an occurrence in the length-$n$ member. It produces another point-inflation family avoiding $F$ with its corresponding largest monotone interval of $p$ of size at least $s+1$.

This strict increase cannot continue beyond $k$. Therefore some family has a length-$n$ member avoiding $F\cup\{p^r\}$ and containing $p$. The reverse-reply strategy follows, for all positions reachable by playing it from the empty forbidden set. ∎

**Credit and verification.** The proof route was found in a Claude-assisted attempt commissioned for $k=5$ and independently checked and written out for general $k$. It is a written combinatorial proof, not a Lean verification. Ulfarsson’s exact smaller-$k$ bounds are unaffected.
