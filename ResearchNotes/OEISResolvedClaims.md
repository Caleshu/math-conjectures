# Five resolved OEIS claims

## A000364, Bala's secant-number periodicity claim

The universal statement is false. Modulo 27 the first and nineteenth secant numbers have residues 1 and 10, although φ(27)=18. The existing Lab report contains this checked witness. It also sketches the following exact classification, checked here using the primary congruence source. The published trureturing refutation already reports the same counterexample, so it should receive credit.

For any positive integer k, the secant numbers a(n), n≥1, have a pure period dividing φ(k) precisely when no odd prime cube divides k. At every excluded modulus there is no pure period of any length.

Define b(n)=(-1)^n a(n) as the signed Euler number E_(2n). For odd q, 2 times the alternating sum of exp((2j+1)x), 0≤j<q, equals sech(x)(1+exp(2qx)). Taking derivative 2n at zero gives b(n) ≡ Σ_(j=0)^(q−1)(−1)^j(2j+1)^(2n) modulo q, since every positive derivative of the exponential factor contributes a multiple of q and 2 is invertible modulo q. This is also Sun's equation (1.1).

For an odd prime p let q=p^e and ε=(−1)^((p−1)/2). The nonunit terms have j=(p−1)/2+pt. Their sum is εp^(2n)b(n) modulo q, using the same formula modulo p^(e−1). This substitution remains valid if e=1, since the nonunit terms vanish modulo p. Thus the unit contribution, multiplied by (−1)^n, is (1−εp^(2n))a(n) modulo q. It has period φ(q) by Euler's theorem, and therefore every multiple of φ(q) is a period of the unit contribution.

If e≤2, the nonunit part vanishes for all n≥1. If e≥3, take any positive multiple T of φ(q). The nonunit term at n=1+T vanishes, so a(1+T)≡1−εp² modulo q, distinct from a(1)=1. A hypothetical pure period would have a positive common multiple with φ(q), impossible. This also gives the modulo-27 witness analytically.

For powers of two, Stern's congruence, stated and reproved in Sun's Theorem 1.2, gives E_(2(n+2^(e−1)))≡E_(2n) modulo 2^e. The alternating sign is unchanged when e≥2. For e=1 all even-index signed Euler numbers are odd by the same congruence, so sign is immaterial. Hence φ(2^e) is a period of the secant numbers modulo 2^e. Combining the local conclusions by the Chinese remainder theorem gives the classification. k=1 is immediate. The same argument gives eventual period φ(k) once n is at least the maximum of 1 and ⌈e/2⌉ over the odd prime powers p^e dividing k. For 27 it works at every n≥2 and fails at n=1, so the transient there is exactly one term.

References: https://oeis.org/A000364 · https://arxiv.org/pdf/math/0410085 · https://the-omega-institute.github.io/trureturing-mdbook/Problems/oeis-a000364-secant-number-pure-period-refutation.html · https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/A000364EulerOrSecant/research/2026-11-27-run-6f322b0e.md

## A000247, the unit-primitive matrix identity

The exact statement tracked by the Lab is true. Let A be the adjacency matrix of the path on 1,…,n, with a single loop at n. Then (A^n 1)_(n−2)=2^n−n−2 for n≥3. The base a(2)=0 is immediate. Read a row as the walk counts, or fold a path on 1,…,2n by x↦2n+1−x to implement the loop. Count the 2^n step words from n−2 on the unfolded path, subtracting those that hit 0 or 2n+1. The upper endpoint is too far away. The first lower hit can only occur at step n−2 or n. The first case gives four arbitrary two-step suffixes. The second uses exactly one right step, necessarily among the first n−2 positions, and all such choices work. Subtracting n+2 gives the identity.

The Lab's novelty pre-check already has an equivalent direct walk proof under a combined trivial_or_ill_posed label. This is a well-posed short theorem. Preserve any policy about counting elementary identities, but its inclusion in the Open total is inaccurate. Checked the matrix entries through size 128. [OEIS A000247](https://oeis.org/A000247) · [Existing Lab record](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/A000247N2N/README.md)

## Other settled identities with existing sources

- A000188. Fried's theorem resolves Yanev's identity. Direct bijection: represent a root x mod n by y in 1,…,n, then map it to k=y²/n. The inverse takes the positive square root of nk and reduces it modulo n. The Lab already quotes the resolved status under a combined trivial_or_ill_posed label. [Fried](https://oeis.org/A006519/a006519.pdf) · [Lab record](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/A0001881NumberSolutions/README.md)
- A000254. Fried's Theorem 1 gives the four congruences in the tracked Detlefs conjunction. The first clause excludes n=4; the other three cover the full tracked range. [Fried](https://oeis.org/A000254/a000254_1.pdf) · [Lab record](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/A000254UnsignedStirlingNumbers/README.md)
- A000332. Adamson's exact formal product identity for b≥2 follows by telescoping each finite geometric sum: the N-factor product is x(1−x^(b^N))^5/(1−x)^5. Coefficients stabilize to x/(1−x)^5. The quoted 14 is a typo for 15. The Lab already has the proof under the combined trivial_or_ill_posed label. [Lab record](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/A000332BinomialCoefficientBinomial/README.md)

These five records previously appeared in the Open table. Statuses above apply to the stated claims, irrespective of whether the repo counts elementary identities as research accomplishments.

## Reproducible checks

Run `node ResearchNotes/check-oeis-secant-and-matrix.cjs` from the repository root. The checker independently tests the secant classification for moduli through 256 and the matrix identity through size 128. The proofs do not depend on these finite cutoffs.
