# A sharp bound for common right descents in length-thirteen Bruhat intervals

**Result.** Conjecture B.4.7 holds, and the maximum drop is four. The argument proves the stronger statement that the original leading coefficient is at most four without needing the connectedness hypothesis. The example attaining the bound refutes Conjecture B.6.1.

Read [the five-page proof](Proof.pdf) first. The proof is computer-assisted and can be replayed with a C++20 compiler and Python 3.10 or later. No external data or network access is needed. All permutation words in the proof are one-based. The machine-readable records use zero-based digits `0123456789ab`, with `a=10` and `b=11`.

## Reproduce

Run the following commands in this directory. Choose the scope desired.

```sh
python3 witness.py
python3 verify.py --records
python3 verify.py
python3 verify.py --both
```

- `witness.py` checks comparability by a saturated chain, graph connectivity, absence of common entries, the cycles, all four lengths, and the polynomials in the equality example. It evaluates Dyer paths with arbitrary-precision integers. It also checks both nonzero corrections in (B.17).
- `--records` checks the saved ranges, Mahonian counts, row counts and histograms. It does not execute the enumerations.
- The default `verify.py` run is the complete fixed-size proof. It enumerates all necessary cases, bounds coefficients, performs exact path inversion where needed, compares the path polynomials coefficient by coefficient with the exact descent recurrence, and checks the sharp example. It also compares the common rank-12 orbit set with the independently saved second calculation.
- `--both` additionally regenerates the complete varying-size calculation. All 60,451 of its rows receive exact top coefficients. It verifies the generated files byte-for-byte by SHA-256.
- Optionally run `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS` to check the supplied files.

The verifier uses `c++` by default. Set `CXX` to a GCC or Clang executable if needed. It uses 32-bit unsigned integers, 64-bit packed words and the GCC/Clang 128-bit unsigned extension for the 66 transposition labels. Keep assertions enabled. The calculations are sequential and use a temporary directory. Allow roughly 400 MB of free memory and several minutes on a modern CPU. The default proof needs no PDF tools. The optional typesetting script uses pdfLaTeX with newpx, ReportLab and pypdf.

## Why both computations cover the question

For a pair in the symmetric group on n letters, let d be its odd gap, c the number of cycles in the relative permutation including fixed points, and h the number of cancellable positions. Enlarge the problem to the class

```text
1 <= d <= 13,    d - n + c <= 4,    n + c - 2h >= d + 2.
```

At n=12 and d=13 these tests are precisely c=3 and h=0. A minimal exception to the proposed coefficient bound must have all descents of the upper word in the lower word, on both sides. The three-position star operation further forces every inversion two positions apart upstairs to lie over a decreasing triple downstairs. The proof of closure under shortening is on page 2. It is important to retain the second inequality. For instance, the one-cycle, gap-eleven pair `0321765498,3670891245` in S10 has coefficient 5 and fails that inequality.

The fixed-size calculation keeps all twelve positions. The other calculation removes cancellable positions, relying on the standard cancellation theorem. Both enumerate all required gaps and all admissible lower inversion numbers, with different symmetry conventions. Their raw row counts need not coincide because a symmetry fixing one endpoint can move the other. At n=12 and h=0 the paired orbits agree exactly, giving 49,737 distinct orbits in the union of the six gaps.

| Calculation | Main files | Coverage |
|---|---|---:|
| Fixed S12, upper endpoint chosen up to symmetry | [check12.cpp](check12.cpp) | 13,359,697 cases after the proved reductions |
| Exact inversion via Dyer paths | [paths.cpp](paths.cpp) | 2,356 full polynomials, all top coefficients at most 4 |
| Varying size, lower endpoint chosen up to symmetry | [generate.cpp](generate.cpp) | 60,451 uncompressible cases |
| Exact KL descent recurrence | [evaluate.cpp](evaluate.cpp) | All 60,451 leading coefficients and all 2,356 full polynomials |

Both finite checks avoid using any earlier checkpoint as an exclusion. The fixed calculation uses sorted-prefix subsets, fills free slots from the largest value down, and tests upper bounds in the eight symmetry images. It computes exact values for the 1,955 surviving gap-eleven rows and 401 surviving gap-thirteen rows. The varying-size calculation uses Lehmer digits, packed prefix ranks and direct correction enumeration. Its 38,939 gap-thirteen rows have multiplicities 29,432, 9,018, 200, 109 and 180 for leading coefficients 0 through 4, respectively.

## Evidence and arithmetic

- [fixed-census.txt](evidence/fixed-census.txt) gives one row for each of the 177 (gap, lower length) choices in the fixed-size run. [residual.txt](evidence/residual.txt) gives gap, cycles, cancellable positions and words for every surviving pair. [path-values.txt](evidence/path-values.txt) appends the exact polynomial coefficients in increasing degree, including a trailing zero at the permitted top degree when appropriate.
- [census.txt](evidence/census.txt) gives the 640 (size, gap, lower length) rows in the varying-size run. [values.txt](evidence/values.txt) gives size, gap, lower length, cycles, lower word, upper word and exact leading coefficient.
- [witness.txt](evidence/witness.txt) gives the independent example transcript. The two gap-thirteen intervals have 45,440 and 35,584 elements, respectively.

The capped bound uses only integers from 0 to 5. In the descent recurrence, removing nonnegative corrections gives the crude bound 2^ell(w) on any coefficient by induction. The relevant upper lengths are at most 39. Products used in corrections are bounded by the nonnegative running sum, checked before multiplication. In the packed comparisons, a field stores 16 plus a difference in [-12,12], so 5 bits suffice without inter-field carries or borrows. Path sums use checked integer additions and subtractions. Both exact engines reproduce the published gap-ten polynomial with top coefficient 8 and a positive control with top coefficient 5.

## Scope and sources

The precise statement is [PatternMiner, Appendix B.4.4, pp. 36-37](https://arxiv.org/pdf/2611.33966#page=36). Proposition B.4.6 is a sufficient-condition argument. Under a hypothetical failure of length-thirteen invariance it starts at a coefficient at least 126, orients the lower length at most 26, and descends until the coefficient is zero. At least one step would drop by five or more. The [later invariance theorem](https://github.com/openai/math/tree/main/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026) does not imply the converse. The finite proof here does not use it. The authors distinguish the corrected drop from the uncorrected even-gap coefficient in Table 20, which is reproduced in [their code](https://github.com/uw-math-ai/PatternMiner/tree/main/kazhdan-lusztig-coefficients). The same paper states the stronger conjecture in [Appendix B.6.2](https://arxiv.org/pdf/2611.33966#page=41).

The symmetry, star and cancellation facts are in [Warrington, Facts 5-8](https://arxiv.org/pdf/1010.3961). The reflection-order convention, Dyer formula and KL inversion identity are stated in [Barkley and Gaetz, Definition 2.2 and Theorems 2.3-2.4](https://doi.org/10.1093/imrn/rnag022).
