# Erdős Problem #614: exact values near the ERSS band

For every $k\ge2$ and $k+2\le n\le 2k$, the exact answer is $(n-k-1)(n+k-2)/2$. The extremal complements are precisely $K_{k+1}$ with rooted trees attached. For $k\ge660$, the exact value is one less between $2k+1$ and $\lceil5k/2\rceil-1$, and two less at $\lceil5k/2\rceil$. The all-$n$ problem remains open in this work.

- [Complete ERSS band and equality cases](erdos-614-final-band.md), with the [large-$k$ argument](erdos-614-entire-band-k294.md) and [bounded-$k$ reduction](erdos-614-small-band.md).
- [Exact values through the five-halves transition](erdos-614-five-halves-k660.md), building on the [first beyond-band proof](erdos-614-beyond-twice-k.md).
- To check the finite rows, run `node erdos-614-small-band-check.js` and `node erdos-614-final-band-check.js`. The programs verify finite integer inequalities; they do not enumerate all graphs.
- [Original problem](https://www.erdosproblems.com/614) and [existing repository proof](../../Conjectures/Erdos614/PROOF.md). These extensions are not claimed to be Lean-formalized.

## Fixed k=3: exact values at orders 104–113 and bounds at 114

Let $D_3(n)=\binom{n}{2}-f(n,3)$ be the maximum edge count of a graph without ordinary subgraphs $C_5$, $K_{2,3}$ and the bowtie. For $0\le t\le8$, $D_3(112-t)=616-11t+\lfloor t^2/4\rfloor-\max(0,t-4)$; also $D_3(113)=617$.

| n | D₃(n) | f(n,3) |
|---:|---:|---:|
| 104 | 540 | 4816 |
| 105 | 548 | 4912 |
| 106 | 557 | 5008 |
| 107 | 566 | 5105 |
| 108 | 576 | 5202 |
| 109 | 585 | 5301 |
| 110 | 595 | 5400 |
| 111 | 605 | 5500 |
| 112 | 616 | 5600 |
| 113 | 617 | 5711 |

The [complete proof and reproducibility archive](Erdos614-104-113-verification.zip) includes a 12-page paper, source, ten explicit constructions from a Sims–Gewirtz biplane, and two independent implementations of finite integer certificates (sharing the mathematical lemmas). Extract and run `python3 -B check.py --matrices matrices` and `python3 -B endpoints.py`. The C++ replay is separate and checks all 1,149,544,528 five-subsets of the original constructions. Orders 110–113 also have hand upper bounds. No result for order 114 is used for these ten exact values. No priority or external peer review is claimed. Archive SHA-256: `753cbc1fe65f2feba747cb3e55fdba75be70ae59a45c0b7a70328b3d52a557b0`.

At n=114, the independently audited range is $621\le D_3(114)\le623$, equivalently $5818\le f(114,3)\le5820$. See the [scoped audit and witness](order114.md). The exact value at 114 and the general Erdős problem remain open.
