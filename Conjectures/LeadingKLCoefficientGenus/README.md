# Leading KL coefficient in genus-zero Bruhat intervals (PatternMiner B.6.1)

**Status:** Disproved by an exact counterexample.

[Conjecture B.6.1](https://arxiv.org/pdf/2611.33966#page=42) predicts an upper bound of one on the coefficient in the largest permitted degree for connected, uncompressible, odd-length type-A Bruhat intervals with G = 0.

Take `x = (1,4,3,2,9,8,7,6,5,12,11,10)` and `w = (4,6,9,1,11,12,2,7,3,8,10,5)`. The interval has length 13, with three relative cycles and twelve positions, so G = (13 − 12 − 3 + 2)/2 = 0. The endpoints disagree everywhere and the transposition graph is connected. The coefficient of q^6 in the Kazhdan–Lusztig polynomial is 4, not at most 1.

[Witness and exact verification](../../ResearchNotes/PatternMinerSharpDescent/). See the first page of the proof for a saturated chain connecting all twelve positions. This is separate from Conjecture B.4.7, where the same witness attains the sharp drop bound.
