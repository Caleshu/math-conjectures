# Independent replay of the merged polytope gonality results

This audits the computational data in [PR #1](https://github.com/Caleshu/math-conjectures/pull/1) and [PolytopeGonality.md](PolytopeGonality.md). It uses the graph files at the merge, not independently regenerated polytope coordinates. The checks below are not a Lean formalization, priority claim, or referee report.

## Rank certificates and Platonic lower bounds

All 19 recorded upper-bound divisors passed a separately written chip-firing replay, using 937 single-vertex or unordered vertex-pair requests. The replay checks that the graph files are simple and connected, and that every divisor has its claimed degree. To subtract a chip at a vertex $q$, first use Dhar burning to fire the unburned set legally until $q$ has a chip or the divisor is $q$-reduced with zero at $q$. In the former case subtract one chip; in the latter the request fails. For rank two, subtract at each vertex of a requested pair in sequence. This is valid because equivalence is preserved by subtracting a fixed chip.

For a rank-two lower bound at degree $D$, it suffices to enumerate effective divisors of degree $D$ with at least two chips at vertex 0: if a divisor has rank two, its difference with twice vertex 0 is equivalent to an effective divisor. Adding chips preserves rank, so excluding degree $D$ also excludes lower degrees. Enumerating all weak compositions of $D-2$ after putting those two chips at vertex 0 gave:

| Graph | Degree excluded | Candidates | Of rank at least 2 |
|---|---:|---:|---|
| tetrahedron | 3 | 4 | none |
| cube | 5 | 120 | none |
| octahedron | 5 | 56 | none |
| icosahedron | 11 | 167,960 | none |
| dodecahedron | 9 | 657,800 | none |

Combined with the verified upper-bound divisors, this reproduces all five second gonalities.

## 24-cell

Enumerating all 16,777,216 vertex subsets independently reproduced hitting number 16 and egg-cut number 18 for the scramble of connected triples. A subset contains an egg exactly when some vertex has at least two neighbors within the subset. The largest subset not containing an egg has size 8; the smallest boundary for a split with an egg on both sides has size 18. Thus the scramble gives the lower bound 16, matching the independently replayed degree-16 rank-one divisor.

## Exact size check for archived exhaustive chunks

The archived search splits at the third occupied vertex, except when that vertex is the final coordinate, which is assigned directly at a leaf. For each prefix with its third positive entry at a nonfinal coordinate $j$, and $R$ chips still unassigned, the number of completions is the binomial coefficient with top $R+n-j-2$ and bottom $R$ (zero-based $j$). Add that count to exactly the chunk owning the prefix, following the recorded depth-first order. Any leaf that did not trigger a split appears in both chunks; this includes some divisors with three occupied vertices, not only those with fewer than three. This computes the expected count exactly for each chunk, without rerunning the corresponding chip-firing tests. All ten counts below matched their archived logs exactly, with zero reported witnesses.

| Graph | Degree | Chunk | Expected and reported candidates |
|---|---:|---:|---:|
| snub cube | 15 | 0 | 2,830,615,094 |
| snub cube | 15 | 1 | 3,276,474,031 |
| truncated cube | 5 | 0 | 8,970 |
| truncated cube | 5 | 1 | 8,805 |
| truncated cuboctahedron | 7 | 0 | 10,613,516 |
| truncated cuboctahedron | 7 | 1 | 12,344,937 |
| truncated dodecahedron | 9 | 0 | 3,287,619,831 |
| truncated dodecahedron | 9 | 1 | 3,234,743,826 |
| truncated icosahedron | 9 | 0 | 3,287,619,831 |
| truncated icosahedron | 9 | 1 | 3,234,743,826 |

This checked the completeness counts of those runs, not their billions of individual rank-below-one decisions. The unresolved Archimedean solids remain unresolved.
