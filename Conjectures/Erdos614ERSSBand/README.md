# Erdős 614 for every $k+2\le n\le 2k$

[Main.lean](Main.lean) proves the proposition [ERSSConjecture614](../Erdos614/Main.lean) already stated in this repository. The result covers the exact value in the entire conjectured range for $j=2$. The equality cases are discussed in the [existing research note](../../ResearchNotes/Erdos614/erdos-614-final-band.md). The Lean theorem here is about the value only. The general all-$n$ problem remains open.

The [previous formal proof](../Erdos614/Main.lean) covers $2n\le3k+2$. This proof reuses its definitions, graph construction and upper bound. For the lower bound it uses a largest block, counting arguments and a small recurrence checked by the Lean kernel.

The value in this range was previously obtained in [this repository](../../ResearchNotes/Erdos614/README.md) and by [tunaovul](https://github.com/tunaovul/erdos614-certified-values/blob/main/PROOF_ALL_K.md). Tanmay Patil with OpenAI Codex developed the block argument independently. Terminology and background also draw on the references below.

## Checking the proof

Run `lake build Conjectures.Erdos614ERSSBand.Main`. To inspect the exact statement and its dependencies, use the following in a Lean file.

```lean
import Conjectures.Erdos614ERSSBand.Main
#print Conjectures.Erdos614.ERSSConjecture614
#check Conjectures.Erdos614.f_eq_band
#print axioms Conjectures.Erdos614.erss614
```

The proof uses only `propext`, `Classical.choice` and `Quot.sound`. The finite checks use `decide +kernel` on lists of integers. No graph enumeration or external certificates are needed.

- [Blocks.lean](Blocks.lean) develops the edge counts in the complement and the bounds for four-cycle-free graphs.
- [Attachments.lean](Attachments.lean) handles sparse exteriors, minimal sets with excess and marked vertices.
- [Counting.lean](Counting.lean) proves the small-block recurrence and combines all cases in `Band.upper_complement`.
- [Main.lean](Main.lean) translates back to the original minimization problem and proves `erss614`.

## Proof

**Theorem.** If $k+2\le n\le2k$, put $r=k+1,\ s=n-r$. Then

$$
 f(n,k)=sk+\binom s2.
$$

Equivalently an $n$-vertex graph $H$ with no set of $r+1$ vertices inducing minimum degree at least two has at most $\binom r2+s$ edges. A clique on $r$ vertices with $s$ leaves attains this. Such leaves can also pad any counterexample to $n=2r-2$. Work at this last order. We write $p(a)=\binom a2$. Suppose

$$
 e(H)\ge p(r)+r-1=n(n+6)/8.
$$

Throughout, *supported* means minimum induced degree at least two. We only consider nonempty supports.

## Blocks

A block of order $u\ge4$ contains supported subsets of every order from 4 to $u$, including itself. A supported set of order four is exactly a set containing a four-cycle. In a four-cycle-free graph on $a$ vertices the degrees satisfy

$$
 \sum d(d-1)\le a(a-1),\qquad 2(2z-1)e\le a(a-1+z^2).
$$

Indeed two vertices have at most one common neighbor. Add the inequalities $(d-z)^2\ge0$ to get the second estimate. With $z=3$ the bound $e\le a(a+8)/10$ is strictly below $a(a+6)/8$ for $a>2$.

Take a largest block $U$, of size $u$. Thus $4\le u\le r$. Write $S=V\setminus U,\ a=|S|,\ x=r-u$, so $a=u+2x-2$. Each vertex of $S$ has at most one neighbor in $U$, since a vertex having two neighbors would enlarge the block. Call vertices having such a neighbor attached. There are $c$ attachments, and

$$
 e(S)+c\ge p(r)-p(u)+r-1,\qquad
 e(S)\ge L=x(2u+x-3)/2+1.
$$

Here are three useful facts.

1. If $W\subseteq S$ is supported of order $b\le u-3$, then $U\cup W$ is a larger block. Indeed $4,\ldots,u$ and $b+4,\ldots,b+u$ cover the interval. If $U$ also has a triangle one can allow $b\le u-2$.
2. If all subsets of size at most $t$ in $S$ are unsupported, $2\le t\le a$, then $t e(S)\le a(a-1)$. Each $t$-set spans at most $t-1$ edges by successively removing vertices of degree at most one. Average over the $t$-sets. Equivalently, delete a vertex of at most average degree until $t$ remain, preserving the lower bound on edge density.
3. Suppose a set of size $u\ge 4$ lacks at most $u-3$ pairs. Mark at most two vertices of it. For any $3\le q\le u$ there is a $q$-subset containing the marks in which every unmarked vertex has degree at least two, and every marked one degree at least one. As long as a missing edge with an unmarked endpoint exists, discard such an endpoint until the desired size is attained. The deficit stays at most the current size minus three. If all missing edges are between marks, take any subset of the desired order containing them. In particular, if this condition holds on $U$, attached vertices in $S$ are independent. Otherwise two adjacent ones and the selected $u-1$ vertices of $U$, marking their attachment points, give order $u+1$. Taking all of $U$ with the same two gives $u+2$, hence a larger block.

## The last two possible block sizes

If $x=0$, put $d=p(u)-e(U)$. No proper nonempty subset of $S$ is supported, by fact 1 as $a=u-2$. Hence $e(S)\le a$, by fact 2 applied to $a-1$ or directly for $a\le2$. As $e(S)+c\ge a+1+d$, this gives $d\le a-1=u-3$. Choose a smallest nonempty $W\subseteq S$ with $e(W)+c(W)>|W|$, where $c(W)$ counts attachments in $W$. Each vertex of $W$ has at least two neighbors counting its attachment, by minimality. The induced graph is connected, since splitting it into parts with no crossing edges would violate minimality. Thus it has at least $|W|-1$ edges. Keep just enough attachments for strict excess, at most two. Each vertex still has degree at least two counting the kept attachments, again by minimality of $W$. Mark their endpoints in $U$. By fact 3 choose $q=r+1-|W|$ vertices of $U$, with $3\le q\le u$ as $2\le|W|\le a$. Together with $W$ they give a forbidden support.

If $x=1$ then $a=u$ and $e(S)+c\ge2u$. Attached vertices are independent, since two adjacent ones together with $U$ give the forbidden order. No subset of $S$ of size 3 through $u-2$ is supported, by taking its union with a support in $U$ of the complementary size. Fact 2 gives $e(S)\le u(u-1)/(u-2)$. For $u\ge5$ this is less than $u+2$. Thus at least $u-1$ vertices are attached and $e(S)\le u-1$, a contradiction. For $u=4$, $e(S)+c\le p(4)-p(c)+c\le7$.

## The other sizes

Suppose $x\ge2,\ u\ge7$. The exterior is four-cycle-free by fact 1. If $x\ge u-2$, then $a\le3x$. With $z=5$ we have

$$
 e(S)\le a(a+24)/18\le x^2/2+4x < L.
$$

Otherwise $x\le u-3$. There are no supported subsets of $S$ of sizes through $u-3$ by fact 1, or of sizes $x+1$ through $r-3$ by adjoining a support from $U$. Thus fact 2 gives

$$
 e(S)\le a(a-1)/(r-3)<L.
$$

For the last strict inequality substitute $u=7+y,\ x=2+z$. Twice the gap after multiplication by $r-3$ is a polynomial with positive constant and nonnegative coefficients.

## Blocks of order 4, 5 and 6

Here is an elementary numerical bound for graphs with maximum block order at most $h\le6$. It uses no search over graphs. Let $F_h(v)$ denote the upper bound on $v$ vertices. Start with $F_3(v)=\min(p(v),\lfloor v(v+8)/10\rfloor)$. For $h>3$, include $F_{h-1}(v)$ among the candidates for a maximum and use only this candidate when $v<h$. Otherwise put $b=v-h$, $D=F_h(b)$, and $E=F_3(b)$ if $h=6$, $E=D$ otherwise. Include the candidates

$$
 p(h)-(h-2)+b+E,\qquad
 p(h)+\max_{0\le j\le b}(j+\min(E,p(b)-p(j))).
$$

For $h=6$ include $9+b+D$ also.

To verify the recurrence take a largest block of order $h$. If $h=6$ and it has at most nine edges use the extra candidate. Otherwise at $h=6$ it has a triangle by Mantel, so the exterior is four-cycle-free by fact 1. For any $h$, if at least $h-2$ pairs are missing use the first candidate. Otherwise use fact 3, with $j$ attached vertices independent. This proves the bound by induction.

For $v=2r-2$ we need $h\le\min(6,r-2)$. The small table (independently recomputable by the recurrence) and the following induction suffice. At $14\le v\le19$, $8F_6(v)<v(v+6)$. For $v\ge20$ use induction on $v$. Removing $h$ vertices saves $p(h)+b$ in the comparison with $v(v+6)/8$ for $h=5,6$, since $b\ge14$. At $h=4$ it saves $5+b$, which suffices except for a complete block with all exterior vertices attached. In that case the exterior is independent and the total at most $6+b$, strictly below the target. Equivalently apply the same arithmetic directly to every candidate in the recurrence. This finishes the proof.

| $v$ | 6 | 8 | 10 | 12 | 14 | 15 | 16 | 17 | 18 | 19 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ used | 3 | 3 | 4 | 5 | 6 | 6 | 6 | 6 | 6 | 6 |
| bound | 8 | 12 | 18 | 26 | 34 | 39 | 42 | 46 | 51 | 55 |

The case $r=3$ already contradicts the existence of a block of size at least four.

## References

- Erdős, Reid, Schelp and Staton, [Sizes of graphs with induced subgraphs of large maximum degree](https://doi.org/10.1016/0012-365X(95)00008-K), 1996.
- Pikhurko and Thomason, [Disjoint subgraphs of large maximum degree](https://pikhurko.github.io/E/PikhurkoThomason02dm.pdf), 2002. The general conjecture was disproved. This note concerns only the $j=2$ case.
- Ma and Tang, [complement reformulation](https://www.erdosproblems.com/forum/thread/614).
- Koch, [exact values near the diagonal, v2](https://doi.org/10.5281/zenodo.24694560), and [subgraphs of minimum degree two, v4](https://doi.org/10.5281/zenodo.25134963). Yu, [large-k theorem](https://doi.org/10.5281/zenodo.24732919).
