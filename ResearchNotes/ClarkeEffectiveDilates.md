# Clarke’s effectiveness-of-dilates conjecture (8.7)

**Result.** For an involution, an effective equivariant h*-series stays effective under every positive integer dilation.

## Statement

[Clarke’s Conjecture 8.7](https://arxiv.org/html/2610.17988v1#S8.SS3) asks whether effectiveness of a lattice polytope’s equivariant h*-series for an involution implies effectiveness after every positive integer dilation. Even dilates are already effective independently of this hypothesis; see [Clarke §6.2](https://arxiv.org/html/2610.17988v1#S6.SS2), including the reference to Stapledon’s corrected theorems. [Jaime Nistal’s December 2 proof](https://github.com/n1stal/conjecture-lab/blob/c85ab629424449be7e2cb2d0ebf5023759b76997/PalomarPackages/ClarkeEffectiveDilates/PROOF.md#1-odd-veronese-dominance) gives an earlier resolution of the odd case using the same Veronese factorization. The representation-ring presentation below is an independent derivation, not a first resolution.

Work in the complex representation ring R(C₂)=ℤ[ε]/(ε²−1), with ε the sign representation. Effective classes are nonnegative integer combinations of 1 and ε. Write p,q for the multiplicities of the trivial and sign representations on the homogenized lattice, let D(t)=(1−t)^p(1−εt)^q, and let E_P(t) have coefficient [ℂ[kP∩M]] at degree k. Clarke’s series is Φ_P=D E_P.

Let V_m extract degrees divisible by m and divide their exponents by m. Dilation gives E_{mP}=V_m(E_P), and coefficient comparison gives V_m(Q(t^m)F(t))=Q(t)V_m(F(t)). Thus Φ_{mP}=V_m(D(t^m)E_P). If m is odd, ε^m=ε and
$
D(t^m)=D(t)\left(\sum_{j=0}^{m-1}t^j\right)^p\left(\sum_{j=0}^{m-1}\epsilon^j t^j\right)^q.
$
Both factors following D have effective coefficients. Multiplying them by the effective series Φ_P and applying V_m therefore gives an effective Φ_{mP}. This proves the implication for odd m, completing the result.

This note makes no priority claim and has not been formalized in Lean.

## Related prior result: Question 8.8

[Nistal’s same write-up, Section 3](https://github.com/n1stal/conjecture-lab/blob/c85ab629424449be7e2cb2d0ebf5023759b76997/PalomarPackages/ClarkeEffectiveDilates/PROOF.md#3-exact-genuine-polytope-counterexample-to-the-suggested-dichotomy) already shows that Clarke’s Example 5.6 is effective exactly for the positive integers m ≥ 2. It refutes the suggested all-or-none dichotomy for odd dilates, but does not classify all possible sets in Question 8.8. An independent convolution check reproduces the trivial multiplicities (1, 53, 377, 623, 377, 53, 1) and sign multiplicities (0, 53, 351, 623, 351, 53, 0) at m=3. This is corroboration of the prior result, not a separate disproof in this project.
