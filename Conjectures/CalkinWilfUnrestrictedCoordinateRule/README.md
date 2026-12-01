# Calkin–Wilf: unrestricted coordinate criterion

**Status:** Disproved as scoped below.

False as an unrestricted extension; binary digits {0,1,2,3,4,5,7,10} are monotone although the coordinate test rejects them.

**Verification:** Proof; exact check of binary minimality.

[Proof and verification](../../ResearchNotes/CalkinWilf.md)

## Why the binary digit set is a counterexample

For D={0,1,2,3,4,5,7,10}, the even offsets are A₀=(0,1,2,5) and the odd offsets are A₁=(0,1,2,3). The last coordinate of A₀−1 is 4, larger than the last coordinate 3 of A₁, so the predicted wrap inequality fails.

Let g(n)=f(n)−f(n−1) for the representation counts and u(n)=g(n)+g(n−1)+g(n−2)−g(n−4), both zero at negative indices. The binary digit recurrence gives g(2m)=u(m), g(2m+1)=g(m−3)+g(m−4), u(2m)=u(m)+g(m−1)+g(m−6), and u(2m+1)=u(m−2)+g(m)+g(m−1). With g(0)=u(0)=1, induction shows all first differences are nonnegative. [Current page](https://github.com/Caleshu/math-conjectures/tree/main/Conjectures/CalkinWilfUnrestrictedCoordinateRule) · [Published recurrence derivation](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/CalkinWilf.md)
