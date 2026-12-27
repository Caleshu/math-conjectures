# Erdős #614 · Audit of the 624-edge exclusion

**The computation supports D₃(114) ≤ 623, equivalently f(114,3) ≥ 5,818.** The final 938 integer inequalities eliminated every remaining assignment. I found one interval error. It admits extra cases and leaves the exclusion valid.

Deleting edges preserves admissibility in the complement, so excluding exactly 624 suffices. The audit covers the upper bound only. It leaves attainability at 623 or 622 and the general problem outside its scope. I make no priority claim.

## Which inputs passed

I checked the v9 proof and all 51 archive hashes. The two v9 PDFs agreed in text and rendered appearance on all 41 pages. The first v9 replay stops at 20,000 of 46,454 exclusions in the second fixed file. A later complete replay used independently pinned v12 data.

**The complete replay used 23 pinned v12 files.** All 68 v12 manifest hashes and 69 ZIP CRCs passed. All overlapping mathematical results agreed. The 896 records of the independent terminal check matched byte for byte. Proof pages 2–21 rendered identically at 96 dpi after adjusting only the page total. Pages 1 and 22 differed. I could not establish byte identity between archives.

## Reduction and certificates

The independent weighted tests gave preliminary blue slacks of 28/37 and 5/7. The sharper test passed 347,986 ordered blue checks in each triangle-free branch and 1,386,117 blue plus 52,900 red checks in the triangle branch. A shorter cut argument gave D₃(113) ≤ 617, hence minimum degree at least seven at 624. The remaining cut and degree tests force a bipartite graph on a 57 × 57 board of maximum degree 11.

For 627, none of 1,620,016 correlation comparisons worked. For 626, every one of 88 parameter choices failed or forced completion to 627. For 625, I independently rebuilt all 9,139 systems and verified their certificates, with minimum strict margin 2.

The uniform case has three degree-ten vertices on each side. A header specifies the degree deficits, incidences among short vertices and their pair intersections.

| Stage | Checked result |
|---|---|
| Nonuniform · `verify624.py` | 603 headers, 6,304,571 matrices and 1,921 multipliers left ten cases. The independently rebuilt systems gave minimum margin 15,062. Eight exclude the case directly. The other two force repeated rows of weight four or a pairing on 21 vertices. |
| Uniform · `verify_uniform.py` | 1,753 headers, 1,531,497,666 matrices and 31,465 multipliers left 41,581 matrices on 128 headers. |
| Projection · `verify_projection.py` | Two triple intersections refined these to 163,535 assignments. At 2,540 nodes, 4,055 multipliers left 57,670. |
| Fixed matrices | 56,607 exclusions used 58,276 leaves. A separate check of all 11,584,081 multiplier entries gave minimum strict margin one. The files retained 482 and 581 jobs. |
| Slices · `verify_slices.py` | Across 1,063 jobs, 25,411 allocations and 17,156 certificates eliminated 88 jobs. |
| Joint classes · `verify_joint.py` | 114 certificates eliminated 79 more, leaving 896. |
| Neighborhoods · `verify_stars.py` | 889 direct checks and seven splits of 2, 3, 3, 4, 7, 8 and 22 leaves excluded every job. |

Separate traversals matched both grids and the projection tree. I matched all 1,548,879 common constraints and all 108,730 joint constraints. For refined programs I checked every certificate and reconstructed every constraint in a sample of 438 systems. The extra fixed check reused the equation generators and separately implemented branching and integer arithmetic. The terminal checks matched 303,824 tables and 2,893,200 neighborhoods, then reconstructed 3,050,698 constraints. Of 896 jobs, 72 had minimum margin one. Two altered copies of record 267 were rejected as required, one at equality and one with a negative inequality multiplier.

## Defect and impact

In `aggregate624.py` line 453, `doublebounds` resets a negative upper bound to zero. This can accept total zero for a one-element class allowing only ones. The fix `hi = min(hi, 0)` matched direct counts on 27,840 inputs. The original admitted 1,653 extra possibilities and lost none.

The correction preserved 1,428,832 eligible profiles and removed 77,105 extras. Of 668 excess assignments with fixed triples, 78 passed the tree and none passed the fixed checks. Three excess slice allocations at zero-based record 392 were individually excluded. The replay retained the original source and certificate indices.

Separately, the joint verifier admits 691 extra column vectors across 40 jobs. Reapplying the empty-mask incidence tests explained the difference. Every certificate passed on the larger lists.

## Reproducibility

I reran the complete supplied sequence from the two pinned archives in a clean directory with the original scheduler. All stages exited 0. It matched the earlier recorded run on every final result, including all 79 joint and 896 terminal records. The recorded run grouped fixed cases into 567 batches whose digests, modes and leaf counts I checked separately. Early edits to live wrappers caused two v9 wrappers and one smoke script to exit nonzero after their mathematical checks passed. The fresh runs resolved the wrapper issue.

Some cross-checks reuse original equation generators or upstream lists. This is a computational audit without formal proof-assistant verification. In the replay ZIP, see `evidence/README.md` for reproduction, `reduction.md` and `model-audit.md` for the derivations, and `validation.log` and `pristine.log` for the final checks. The separate input ZIP pins the source and data for offline reproduction. The short `--archived` check verifies the saved evidence. The `reproduce.sh all` command reruns the calculations.


The complete certificate and replay archives are not mirrored in this commit. This is the independently checked audit account; consult the [bound note](order114.md) for the exact pinned input hash and the public reproducibility limitation.
