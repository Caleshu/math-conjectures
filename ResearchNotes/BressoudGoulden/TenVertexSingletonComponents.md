# One-singleton cores through ten vertices

**Theorem.** Let a tournament have one letter occurring once and every other letter occurring twice. If the strongly connected component containing the singleton has at most ten vertices, the tournamented major-index polynomial is unimodal. In particular, this settles every orientation with nine doubled letters and one singleton. In fact, a ten-vertex core polynomial remains unimodal after multiplication by any nonnegative symmetric unimodal polynomial, whether its center is an integer or a half-integer (see the full replay below).

This is an exact computational certificate for the stated family, not a Lean formalization or a resolution of the [unrestricted question](https://github.com/1337isnot1337/solved-conjectures/issues/1263).

## Coverage and outcomes

Delete the singleton in a rooted ten-vertex core. Relabel the other nine vertices to a row of [McKay's complete ordinary tournament catalogue](https://users.cecs.anu.edu.au/~bdm/data/digraphs.html#tournaments), add the singleton in all 512 possible incident orientations, and keep exactly those with full reachability in both directions from the singleton. Possible repeated rooted isomorphism types do not affect coverage. The input `tourn9.txt` has SHA-256 `1f71781ef5b9a27858b1af167f2fda4346e61f1e4fb78faf2bddfa5948de9b62`.

| Ordinary rows | Rooted strongly connected checks | Nonunimodal | Odd comparison failures | Even comparison failures |
| ---: | ---: | ---: | ---: | ---: |
| 191,536 | 94,224,222 | 0 | 0 | 3,854,904 |

These totals cover every row in 96 consecutive nonoverlapping shards. The [raw shard receipts](ten-vertex-singleton-shards.jsonl) record starts, counts and the first parity obstruction per shard. The independent count of rooted strong cases is 90,847,830 from strongly connected ordinary tournaments and 3,376,392 from the remainder. For the former, 510 masks survive. For the latter, if the first and last components have sizes $a,b$, exactly $(2^a-1)(2^b-1)2^{9-a-b}$ masks survive. A rooted tournament is strong exactly when the root beats a vertex of the first component and loses to a vertex of the last. Counts by first and last sizes follow from the ordered decomposition into strongly connected tournaments.

Evaluating the [Bressoud–Goulden last-letter recurrence](RecurrenceAndSupport.md) gives exact integer coefficients. A ternary table indexes the state of each ordinary vertex as absent, present and beaten by the singleton, or present and beating the singleton. Each deletion subtracts the ternary digit of that vertex, so the restricted subproblem is shared by all incident orientations extending it. The evaluated coefficient mass is $19!/2^9$, and even the factorial used to compute it fits signed 64-bit. The reachability filter does not depend on coefficients.

## Integer centers: why the odd checks suffice

As in the [nine-vertex theorem](NineVertexSingletonComponents.md), pad the coefficients $f_i$ by zeros. If $u<v$ and $u+v$ is odd, a negative $f_v-f_u$ never occurs at a smaller sum than a positive one. A centered interval factor $[i,j]$ contributes first difference $f_{k-i}-f_{k-j-1}$, with index sum $2k-1-(i+j)$. An integer-centered symmetric unimodal multiplier is a nonnegative sum of intervals at the same integer center, so every summand compares the same odd sum at a given degree. This rules out a decrease followed by an increase. With doubled letters in exterior components, their factors and the Gaussian multinomial have integer center, as in [SmallSingletonComponents.md](SmallSingletonComponents.md). For smaller singleton cores, both parities already follow from the certificate through nine. The even failures invalidate a sufficient condition for half-integer-centered multiplication, not the original conjecture and not, on their own, unimodality after any actual multiplier.

## Linear comparison audit and reproduction

First test ordinary unimodality by scanning adjacent coefficients. Only on passing, take the first mode $m$ and the first index $j>m$ with coefficient below the mode, allowing leading and trailing zero padding. Among comparisons entirely on the rising side (allowing index $m$), the largest positive sums of the two parities are $2m-1$ and $2m-2$. Among comparisons on the declining side the smallest negative sums come from $m+j$ rounded upward to the desired parity: use right index $j$ or $j+1$. For straddling comparisons with $u<m\le v$, as $u$ increases the first right index smaller than $f_u$ and the last greater than $f_u$ can only move left. Round the former upward and latter downward to the required parity. Thus both extrema can be obtained in linear time. On a control shard of 50,745 strong rooted cases, the native checker asserted exact equality of both extrema for both parities against direct quadratic comparison.

```sh
cd ResearchNotes/BressoudGoulden
curl -fLO https://users.cecs.anu.edu.au/~bdm/data/tourn9.txt
c++ -O3 -std=c++17 -DR=9 check-ten-vertex-singleton-core.cpp -o replay10
./replay10 < tourn9.txt
```

The checker emits its full summary even when parity failures cause exit status 1; for this dataset that status is expected from the even failures. To shard, pass the starting row (zero-based) and the number of rows as arguments. Build with `-DCHECK_QUADRATIC` to replay the independent extrema audit, for example `./replay10 95700 100 < tourn9.txt` with the audit build.

## Half-integer centers: full replay

The stronger result above follows from a second exact replay. Every one of the 3,854,904 old even-comparison failures passes the conflict-band slope test below. The remaining rooted checks still pass the earlier two-parity sufficient test. In the [96 replay receipts](ten-vertex-half-centered-shards.jsonl) the aggregate is 191,536 ordinary rows, 94,224,222 strong rooted checks, zero nonunimodal cases, zero odd-comparison failures, zero conflict-band failures, and zero actual half-centered multiplier failures. All baseline counts agree shard by shard with the original run.

Translate a half-integer center to $1/2$. Every nonnegative symmetric unimodal factor with this center is a nonnegative sum of intervals $[1-\ell,\ell]$ for integers $\ell\ge1$. Convolution with such an interval gives at output index $k+1$ the first difference
$$
d_k(\ell)=f_{k+\ell}-f_{k-\ell}.
$$
Let $S_-$ be the least even comparison sum at which there is a negative difference and $S_+$ the greatest even sum at which there is a positive difference. Any negative combined difference followed by a positive one must have both comparison midpoints in $[S_-/2,S_+/2]$. In each flagged core check $d_{k+1}(\ell)\le d_k(\ell)$ throughout that band for every $\ell$. The band lies in $0\le k\le D$ for the zero-extended core of degree at most $D$, so $\ell>D+1$ contributes zero there. Every nonnegative sum of the tested slopes is therefore nonincreasing in the band, precluding a dip even when the old extrema cross.

The code includes an exact fallback, not needed in this run. For candidate midpoints $k<j$ use pairs $(d_k(\ell),d_j(\ell))$. A pair with negative first coordinate and positive second coordinate already witnesses failure. Otherwise discard pairs with nonnegative first coordinate and nonpositive second coordinate, as they cannot help create a dip. A mixture can cross from negative to positive exactly if some pair $(a,b)$ with $a<0,b\le0$ and some pair $(c,d)$ with $c\ge0,d>0$ satisfy $(-b)c<d(-a)$. Sufficiency follows by choosing the ratio of their weights between $c/(-a)$ and $d/(-b)$, without an upper bound if $b=0$. Necessity follows by adding each class separately and comparing its extremal ratios: the class aggregates are weighted averages of the individual ratios when the corresponding denominators are nonzero, and $c=0$ automatically passes against any helpful first-class pair. The cross products in the fallback fit signed 128-bit integers. This decides actual failure if the slope-band criterion is inconclusive; it does not treat an old even flag as a counterexample.

To reproduce the strengthened replay, use the same table and SHA-256 above, then:
```sh
c++ -O3 -std=c++17 -DR=9 check-ten-vertex-half-centered.cpp -o replay10-half
./replay10-half < tourn9.txt
```
This build exits successfully provided no actual half-centered multiplier, odd comparison, or ordinary unimodality failure occurred. As before it can take a starting row and a row count, for example `./replay10-half 0 2000 < tourn9.txt`. See the original count and extrema audit above. The stronger multiplier result does not add any new sizes to the unrestricted one-singleton orientation range.
