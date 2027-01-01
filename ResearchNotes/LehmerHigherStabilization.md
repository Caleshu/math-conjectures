# A local coloring test for higher Lehmer stabilization levels

This answers [Allagan–Gao–Testart, Problem 7.3](https://arxiv.org/pdf/2608.24476v2#page=12) for permutations and inversion sequences, in fact for every finite integer word. It does not address fixed-level enumeration (Problem 7.2) or the mean-time asymptotics (Problem 7.1).

## Theorem

Write $x(t)=\Theta^t(x)$, where $\Theta(x)_i$ counts earlier strictly smaller entries. Put $p_i=\max(\{h<i:x_h<x_i\}\cup\{0\})$. Draw the directed arc $h\to i$ exactly when $h<p_i$ and $x_h\ge x_i$. For positive integer arc colors $c$ define $A_i(t)=p_i-\#\{h\to i:c(h,i)\ge t\}$ for $t\ge1$. Call a coloring admissible if every arc with color $s$ satisfies
- $A_h(s)<A_i(s)$;
- if $s>1$, $A_h(s-1)\ge A_i(s-1)$.

There is exactly one admissible coloring on the arcs. Stabilization by $k\ge1$ holds if and only if there is an admissible coloring using only $1,\ldots,k-1$. An empty palette is allowed when there are no arcs.

## Proof

An earlier strict comparison persists under $\Theta$: all contributors to the earlier entry, and that entry itself, contribute to the later one. If $p_i<h<i$, all contributors to $i$ lie before $h$ and have values smaller than $x_i\le x_h$, so $\Theta(x)_h\ge\Theta(x)_i$. Hence $p_i$ is invariant. From time one, each word is an inversion sequence: its $i$th value $e_i$ lies in $[0,i-1]$. Its first $e_i$ entries are smaller than $e_i$, so $e_i\le p_i$; if $e_i<p_i$, position $p_i$ contributes in addition. Since $\Theta(e)_i\le p_i$, every coordinate increases up to $p_i$ and then stays there. Thus $p$ is exactly the eventual fixed point.

Color each arc by the first time its source is strictly smaller than its target. This time exists since $p_h<h<p_i$. Among positions through $p_i$, precisely the arcs whose color is at least $t$ do not contribute at time $t-1$, and no later position contributes. Thus $A_i(t)=x_i(t)$, and the first strict time passes both comparisons.

Conversely, fix an admissible coloring and induct on $i$, so $A_h(t)=x_h(t)$ for every $h<i$ and $t\ge1$. Call an arc into $i$ late at $t$ if its color exceeds $t$ but $x_h(t)<A_i(t)$. If there is a late arc, choose the least such source $h$ at time $t$. Every $a<h$ counted in $x_h(t+1)$ satisfies $x_a(t)<A_i(t)$; minimality says it is not an arc source of color above $t$. All those positions count in $A_i(t+1)$, and so does the additional position $p_i>h$. Thus the comparison is strict again at $t+1$. The second test precludes color $t+1$, so a late arc also exists at $t+1$. Iterating would exceed the largest arc color, a contradiction.

Initially $A_i(1)=x_i(1)$ by the definition of the arcs. Given equality at $t$, arcs colored $t$ are strict by the first test, earlier strict comparisons persist, and larger colors are nonstrict by absence of late arcs. Counting gives equality at $t+1$ and identifies colors uniquely as first strict times. Finally $x(k)=p$ exactly when no arc has color at least $k$.

For $k=2$ this specializes to the original paper's Proposition 6.2 on permutations: on an arc, the two first-image counts differ by the number of entries between the endpoints and below the target, minus the number before the source with values between the endpoint values. For $k=1$ the input graph has no arcs precisely when there is no 101 or 201 occurrence. Convergence and Catalan fixed points were previously obtained by [Šunić](https://doi.org/10.37236/1745).

[Lean source](LehmerHigherStabilization.lean) formalizes the theorem for signed integer words. The archived Lean 4.19.0 verification used `lean -t0 -DwarningAsError=true LehmerHigherStabilization.lean` (same source as the archived check) and reported only the standard axioms `propext`, `Classical.choice` and `Quot.sound`; the independent proof audit reviewed the source but did not rerun Lean. Independent enumeration also checked 92,468 permutation and inversion-sequence inputs through length eight. AI-assisted research; no priority or peer-review claim.
