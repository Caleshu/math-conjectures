# Private checkpoint, 13 December 2026

**Partial and unresolved.** No proof for all primes, no counterexample to Graham's statement and no closed finite reduction. No publication.

README.md contains the exact hypotheses and proofs. For distinct nonzero residues the question excludes the empty sum. At zero total it asks for a simple cycle. A one-element replacement reduces general total to zero total at the same size, with an explicit exceptional family. The two alternating chains solve zero-total sets with at most four elements whose negatives are absent. Consequently the original statement holds when at most two elements are unpaired or the set has at least p−5 elements. The rank-drop condition is only a necessary filter. The large-set literature supplies no usable numerical cutoff here.

The existing standard-library checks passed with `python3 -B verify.py` from this directory. They check the literal predicate and the failure of the particular construction for the quadratic residues modulo 11. They do not prove the general statement.

## Two directions to resume

1. For a zero-total set choose representatives in 1,...,p−1. If their ordinary sum is q p, subtract p from the q largest. The resulting positive steps P and negative steps −N have equal ordinary total magnitudes. Their maxima M=max P and L=max N satisfy M+L≤p−1 by the gap at the cut. It would suffice to prove that every such pair of sets admits an integer simple cycle with maximum vertex minus minimum vertex at most M+L. This width bound remains a conjecture. A sufficient open-path version would start at zero, remove −L, and order the rest so all nonempty vertices are distinct in [1,M+L] and the last is L. Then close with −L. Ordinary integer orderability alone gives no such width control.

2. An algebraic test for a zero-total A of size n uses basis vectors e_v indexed by residues. Fix labels and sum sgn(π) times the wedge e_{s_0}∧...∧e_{s_{n−1}} over cyclic orders, identifying translates of wedges. The simultaneous rotation of step and vertex lists makes this well defined. A nonzero result certifies a simple cycle. Negating all labels and reversing order gives the factor (−1)^{n−1} for oriented label lists. Thus when A=−A and 4 divides n the test vanishes over the rationals by symmetry even though the alternating construction succeeds. Nonvanishing for nonsymmetric A is unproved. No general conclusion rests on experimental ranks.

The next research step would be to analyze the integer width bound or the kernel of this signed map. The exact task would still require a universal proof or a fully certified counterexample.
