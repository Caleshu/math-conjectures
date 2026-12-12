# One-singleton cores through nine vertices

**Theorem.** Suppose a strongly connected component contains one letter of multiplicity one and all its other letters have multiplicity two. If it has at most nine vertices, its tournamented major-index polynomial remains unimodal after multiplication by any symmetric unimodal polynomial with nonnegative coefficients. In particular, in the one-singleton profile with all other letters doubled, the full polynomial is unimodal whenever the component containing the singleton has at most nine vertices. This includes every orientation on eight doubled letters and one singleton.

This is a proof with an exact finite certificate, not a Lean formalization. It extends the [eight-vertex result](SmallSingletonComponents.md) and does not resolve the [general major-index question](https://github.com/1337isnot1337/solved-conjectures/issues/1263).

## An interval comparison that does not require an integer center

Let $f_i$ be the core coefficients padded by zero. For each parity separately, compare $f_v-f_u$ for $u<v$, indexed by the sum $u+v$. The certificate establishes that a negative comparison never occurs at a strictly smaller sum than a positive comparison of the same parity. For a symmetric unimodal multiplier, decompose it into nonnegative weighted indicator intervals $[a,b]$ with a common center. At index $k$, each interval contributes first difference $f_{k-a}-f_{k-b-1}$. The sum of the two indices is $2k-1-(a+b)$. Thus all intervals use the same sum at each index, and the parity is the same at all indices, regardless of whether the center is integral. A negative followed later by a positive difference of the product would require a negative comparison at a smaller sum than a positive comparison of the same parity. This is excluded.

The [ordinal-sum factorization](RecurrenceAndSupport.md#ordinal-sum-reduction) splits off a symmetric unimodal Gaussian multinomial and the polynomials of the other components. Those components may have different common multiplicities, not necessarily two: each is symmetric unimodal if its letters have a common multiplicity at least two, by the [equal-multiplicity theorem](EqualMultiplicity.md), which gives an alternative proof of the earlier result credited there. A singleton component has polynomial 1 at any positive multiplicity. More generally, any exterior components with individually symmetric unimodal polynomials suffice. There is no parity restriction on the exterior.

## What was checked

For orders one through seven the [small-core checker](check-small-singleton-components.cjs) enumerates ordinary tournaments up to relabeling and now tests both comparison parities. For orders eight and nine, use [McKay’s nonisomorphic tournaments](https://users.cecs.anu.edu.au/~bdm/data/digraphs.html#tournaments) on the ordinary vertices (seven and eight, respectively). Try every incident edge pattern at the singleton, retaining exactly the tournaments with full reachability in both directions from that vertex. No strongly connected rooted core is omitted: deleting its singleton gives an ordinary tournament isomorphic to a catalogue row, and its incident pattern occurs among those tested.

The [C++ checker](./check-nine-vertex-singleton-core.cpp) evaluates the [last-letter recurrence](RecurrenceAndSupport.md#a-recurrence-indexed-only-by-subsets-of-letters) using a table whose entries are indexed by induced ordinary subgraphs and incident edge patterns restricted to the retained vertices. Each deletion term is a polynomial times a monomial or a shifted interval. The table shares the result among all full orientations that restrict to that state. Every coefficient is computed as an integer; the mass for a nine-vertex core is $17!/2^8$, safely within signed 64-bit range. The comparison scan includes the two nearest zero-padded indices on either side of the degree range; more distant padding cannot lower the minimum negative sum or raise the maximum positive sum of a given parity.

| Ordinary catalogue rows | Total core order | Strong rooted cases checked | Nonunimodal | Odd failures | Even failures |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 456 | 8 | 50,668 | 0 | 0 | 0 |
| 6,880 | 9 | 1,634,407 | 0 | 0 | 0 |

The eight-vertex row independently matches the earlier subset test. An independent check of the rooted case counts uses the first and last strongly connected components of the ordinary tournament. If the ordinary graph is strongly connected, only the all-in and all-out patterns are excluded. Otherwise, the root needs an arc out to its first component and an arc in from its last component, with all other incident directions free.

### Reproduction

```sh
cd ResearchNotes/BressoudGoulden
node check-small-singleton-components.cjs 6
curl -fLO https://users.cecs.anu.edu.au/~bdm/data/tourn7.txt
curl -fLO https://users.cecs.anu.edu.au/~bdm/data/tourn8.txt
c++ -O3 -std=c++17 -DR=7 check-nine-vertex-singleton-core.cpp -o replay8
c++ -O3 -std=c++17 check-nine-vertex-singleton-core.cpp -o replay9
./replay8 < tourn7.txt
./replay9 < tourn8.txt
```

Catalogue SHA-256: `tourn7.txt` is `0cfe541b63bbb90eecda8d6e1f717aaba021c1a6d8ba6fe7cf6ba7bd58b9fd86`; `tourn8.txt` is `26203e97cc710e14aa64a426512618add39b9f42f7a619dcf3058c35df15b37a`.
