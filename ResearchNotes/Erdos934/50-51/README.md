# Erdős #934: the first exact-size gap at maximum degree four

For finite simple graphs of maximum degree at most four whose line graph has diameter at most three, ignoring isolated vertices:

* Every exact edge count from 1 to 50 occurs.
* 51 does not occur, so it is the first missing positive edge count.
* At 50 edges the completed computer-assisted census gives 122 isomorphism classes: 120 quartic on 25 vertices, and two irregular on 26 vertices.

This is about **exactly** a given edge count, not the customary at-least threshold, which was already known to be 71. The unrestricted Erdős problem remains open. See [sources and scope](proof/sources.md).

## Reproduce

Python 3.10+ (standard library only):
```sh
python3 -B Erdos-934-first-gap.py
python3 -B Erdos-934-50-edge-witnesses.py
```

These independently construct witnesses for each size 1–50 and check the 122 valid nonisomorphic 50-edge examples. They alone do not show completeness. The [reduction](proof/reduction.md) and [search coverage](proof/coverage.md) give the case decomposition and explain the primary classification searches. This folder contains the primary programs used below, not the separate supplementary searches also described in the coverage note. [Catalogue](catalogue.g6).

Compile with GNU C++20 on Linux. Individual searches may take substantial time.
```sh
for p in low irregular long cross cycles shared classes; do
  g++ -std=c++20 -O3 -march=native "src/$p.cpp" -o "$p" || exit 1
done
./low > low.txt
for m in 50 51; do
  for k in 0 2; do
    for n in 26 27 28; do
      ./irregular "$m" "$k" "$n" > "i-$m-$k-$n.txt" || exit 1
    done
  done
done
./long > long.txt
./cross 0 > cross0.txt
./cross 2 > cross2.txt
./cycles > cycles.txt
./shared > shared.txt
./classes representatives.txt low.txt cross0.txt cross2.txt cycles.txt shared.txt > isomorphisms.txt
wc -l representatives.txt
```
No outputs are expected in the independent-cubic files or `long.txt`. The `low.txt` hits are all at 50 edges. The five positive inputs to the exact isomorphism classifier have respectively 108, 9, 634, 1,950 and 13,148 hits, giving 122 representatives. At 51 edges, quarticity is excluded by parity, so the degree-sum-six search and the six independent-cubic runs cover every case. The latter and the degree-sum-six search were freshly replayed during an independent audit with exact agreement. The audit also separately checked the catalogue and all sizes 1–50. AI-assisted research, not Lean-formalized or externally refereed. No priority claim.
