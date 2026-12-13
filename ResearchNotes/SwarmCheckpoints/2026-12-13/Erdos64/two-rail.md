# Two paths through bounded pieces, with an explicit length bound

Private draft for Erdős #64, 13 December 2026. This complements [the bounded strip theorem](bounded-strips.md) and uses the [single-tile linkage lemma](two-edges.md).

**Theorem.** Let \(m\ge2\). Each tile is a finite connected simple graph of at most \(m\) vertices with two left and two right external half-edges. It has degree three at each vertex counting these half-edges. Suppose

* there are two disjoint through paths, joining the left to the right in either pairing and allowing paths of length zero,
* every nonempty vertex subset has at least three outgoing incidences, counting half-edges.

Then any chain of \(201m^4+1\) such tiles, joined in a line by arbitrary bijections of successive interfaces, has a power-of-two cycle. In particular the order of the tiles need not be periodic. The outgoing incidence assumption holds for every proper piece carved out of a 3-edge-connected cubic graph with all its exterior incidences retained.

## 1. A group of tiles with an adjustment by two

We may suppose the chain has no cycle of length four or eight. Call a tile nontrivial if it has more than two vertices. There is no one-vertex tile. A two-vertex tile consists of one edge joining two vertices each bearing one left and one right half-edge. Two consecutive such tiles would give a 4-cycle. Thus at least one of every two consecutive tiles is nontrivial.

In a nontrivial tile, take as possible increments all differences between available through totals and the least such total. A through total is the sum of the internal lengths of a disjoint pair of through paths. The set of positive increments lies in \(\{1,\dots,m\}\) and has gcd one or two by the linkage lemma.

In any group of \(4m^2\) nontrivial tiles, the sum of their through totals can be chosen in two ways differing by two. To see this, call an increment rare if it occurs in fewer than \(4m\) tiles of the group. Fewer than \(4m^2\) tiles have any rare increment. Choose a tile with none, let \(D\) be its positive increments, and put \(a=\min D\).

Modulo \(a\), the residue of two is a nonnegative sum of elements of \(D\), since their gcd divides two and the group is finite. A shortest such sum uses at most \(a-1\) terms, as no residue of its running sum can repeat. Let \(s\) be the ordinary sum of those terms, \(0\le s\le m(a-1)\). Adjoin \((2-s)/a\) signed copies of \(a\), meaning negative terms if this integer is negative. The resulting signed sum equals two and uses fewer than \(4m\) terms. Since each chosen increment is non-rare, assign these terms to distinct tiles supporting them.

For negative terms put the increment on the baseline and zero on the alternative. For positive terms do the reverse. Use the least total in the remaining tiles. This gives the required two choices. The pairing of the two paths is free to change, since successive disjoint pairs concatenate into disjoint pairs whatever their permutations.

## 2. Turning the adjustments into a cycle

Group the nontrivial tiles in order into groups of \(4m^2\), ignoring a possible final incomplete group. Fix the baseline in each group, and use any pair of through paths in the remaining tiles. Denote their total internal length at tile \(i\) by \(p_i\le m-2\). Within this tile choose a shortest path between the two through paths, which by connectedness exists and has interior off both. Using this connector together with the two left prefixes gives a simple path of length \(a_i\) between the left ends. Using the right suffixes gives one of length \(b_i\) between the right ends. In particular
\[
 a_i,b_i\le m-1,\qquad a_i+b_i\equiv p_i\pmod 2.
\]
Write \(T_1=0\) and \(T_{i+1}=T_i+p_i+2\). These coordinates increase by at least two and at most \(m\).

For \(i<j\) use the right-end path of tile \(i\), the left-end path of tile \(j\), both interface edges at every intervening join and the disjoint through pairs in the intermediate tiles. This gives a single simple cycle of baseline length
\[
 L_{ij}=T_j-T_i+b_i+a_j-p_i.
\]
Its parity is that of \((T_j+a_j)-(T_i+a_i)\). Changing every tile of a complete group strictly between \(i,j\) to its alternative increases the length by two, always preserving simplicity. We only change groups wholly in the interior.

Choose a power of two \(P\) between \(100m^4\) and \(200m^4\). Take three tiles at the first indices whose coordinates are at least \(0,P-5m,2P-10m\), respectively. Such indices exist because the last coordinate is at least \(402m^4\). Each overshoot is less than \(m\). Two of their \(T_i+a_i\) have the same parity. For that pair \(i<j\), write \(h=1\) or \(2\) according as the selected targets are one or two steps apart. Then the cycle is even and
\[
 hP-12m\ \le\ L_{ij}\ \le\ hP-2m.
\]
Indeed the coordinate difference lies within \(m\) of \(h(P-5m)\), and the remaining correction lies between \(-m\) and \(2m\).

There are at least \(100m^3-7\) intermediate tiles by the upper bound \(m\) on each coordinate step. At least \(\lfloor(100m^3-7)/2\rfloor\) of these are nontrivial. Even discarding the two partial groups at the ends, there are at least \(6m\) complete groups strictly in the interior, since
\[
 \left\lfloor(100m^3-7)/2\right\rfloor
 \ \ge\ (6m+2)\,4m^2\quad(m\ge2).
\]
Use precisely \((hP-L_{ij})/2\) of their increases by two to reach the power \(hP\). This proves the theorem.

**Limitation.** The small-cut assumption is used by the linkage lemma. A general cubic graph need not have a long decomposition of the required form.
