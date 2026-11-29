# Erdős Problem #614: exact values near the ERSS band

For every $k\ge2$ and $k+2\le n\le 2k$, the exact answer is $(n-k-1)(n+k-2)/2$. The extremal complements are precisely $K_{k+1}$ with rooted trees attached. For $k\ge660$, the exact value is one less between $2k+1$ and $\lceil5k/2\rceil-1$, and two less at $\lceil5k/2\rceil$. The all-$n$ problem remains open in this work.

- [Complete ERSS band and equality cases](erdos-614-final-band.md), with the [large-$k$ argument](erdos-614-entire-band-k294.md) and [bounded-$k$ reduction](erdos-614-small-band.md).
- [Exact values through the five-halves transition](erdos-614-five-halves-k660.md), building on the [first beyond-band proof](erdos-614-beyond-twice-k.md).
- To check the finite rows, run `node erdos-614-small-band-check.js` and `node erdos-614-final-band-check.js`. The programs verify finite integer inequalities; they do not enumerate all graphs.
- [Original problem](https://www.erdosproblems.com/614) and [existing repository proof](../../Conjectures/Erdos614/PROOF.md). These extensions are not claimed to be Lean-formalized.
