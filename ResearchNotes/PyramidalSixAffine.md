# Six generalized pyramidal terms for seven of the eight polygon residue classes

For a polygon with r≥3 sides, put d=r−2 and write

P_d(x) = d(x³−x)/6 + x(x+1)/2    (x∈Z).

**If 8 does not divide d, every integer is a sum of six P_d values.** For odd d and d≡4 mod 8, a single affine-index identity suffices. For d≡2 mod 4 there is one affine identity for each target residue modulo 4.

**When 3|d and 8∤d, six is optimal among finite families of affine-index formulas.** This includes pentagonal pyramidal numbers and every odd r≡5 mod 6. The statements allow negative indices. They give a uniform improvement over the Lab’s existing seven-term construction on the specified parameters. They do not decide Alkan’s three-term conjectures. First-publication priority is unverified. [Alkan’s general conjecture](https://oeis.org/A000330) · [Pentagonal case](https://oeis.org/A336205) · [Lab report with the seven-term bound](https://github.com/Caleshu/math-conjectures/blob/main/Conjectures/A000330SquarePyramidalNumbers/research/2026-11-27-run-74796540.md)

## Paired indices

For integers s and x, expansion gives

P_d(x)+P_d(s−x) = P_d(s)+(1+d s/2)x(x−s).

Use three such pairs with slopes a,b,1 and pair sums s₁,s₂,s₃. Let C_i=1+d s_i/2. In pair i put x_i=a_i n+u_i, where (a₁,a₂,a₃)=(a,b,1). The quadratic coefficient of the sum is C₁a²+C₂b²+C₃. After it is cancelled, shifting u_i by 1 changes the linear slope by 2C_i a_i.

We can choose a odd, b in any specified residue class modulo 1, 2 or 4, and a²+b²+1≡0 modulo any odd M. We can additionally ensure gcd(aH,b)=1 for any specified odd H coprime to M. Modulo each odd prime dividing M, the sets of squares and of −1 minus a square both have more than half the field, so a²+b²=−1 has a solution. At least one coordinate is a unit, and changing that coordinate lifts the solution one prime power at a time. Combine the solutions by CRT. Choose an odd a in its class. For each prime dividing aH and M the chosen b residue is already nonzero, because that prime divides a only and a²+b²≡−1. For all other primes dividing aH, impose a nonzero b residue by CRT. This is compatible with the optional parity residue because aH is odd.

## Odd d

Use M=d, H=d+2, s₁=1, s₂=0 and s₃=−2(a²+b²+1)/d−a². Then 2C₁a²+2C₂b²+2C₃=0. The linear coefficient is an integer because the paired sum is integer-valued on the integers. Its changes by a(d+2) and 2b are coprime, so two shifts set the slope to 1. The resulting identity is n plus a fixed integer and covers every target.

For r=5, there is also a short explicit example. Here P_3(x)=x²(x+1)/2. Take two opposite pairs at n, which contribute 2n², and the pair 2n−1 and −2n, which contributes −(2n−1)(2n)/2. Their sum is n.

## d≡4 mod 8

Write e=d/2. Choose a odd and b even using M=e/2 and H=e+1. Then S=a²+b²+1 is divisible by e and S/e is odd, since S≡2 mod 4 and e≡2 mod 4. Take s₁=1, s₂=0 and s₃=−S/e−a². This cancels the quadratic term and makes s₃ even. Starting with u_i=s_i gives initial slope aC₁+C₃s₃, which is odd. The two available changes 2aC₁ and 2b have gcd 2, so they set the slope to 1. Again every integer is represented.

## d≡2 mod 4

Now e=d/2 is odd. Choose s₁=1 for e≡1 mod 4 and s₁=−1 for e≡3 mod 4, and take s₂=0. Thus C₁=1+e s₁≡2 mod 4. Apply the slope choice with M=e and H=C₁/2. Run it first for b≡0 mod 4 and then b≡2 mod 4. Put S=a²+b²+1 and s₃=−S/e−s₁a². This cancels the quadratic term, makes s₃ odd, and gives C₃=−C₁a²−b²≡2 mod 4.

Start at u_i=s_i. The initial slope aC₁s₁+C₃s₃ is a multiple of 4 because a,s₁,s₃ are odd and C₁,C₃ are 2 mod 4. First set u₂ to either 0 or 1. Its slope change is a multiple of 4 because b is even. The remaining two changes, from u₁ and u₃, are 2aC₁ and 2C₃. After dividing by 4 they are coprime. Indeed gcd(aC₁/2,C₃/2)=gcd(aC₁/2,b²/2)=1 by the choice of b and the oddness of aC₁/2. The two remaining shifts therefore make the slope 4.

The first and third pairs’ constants modulo 4 are unaffected by their shifts, since C_i is even and u_i(u_i−s_i) is also even. Their base residue is P_d(s₁)+P_d(s₃)≡T(s₁)+T(s₃) mod 4, where T(s)=s(s+1)/2. The cubic-binomial term vanishes modulo 4 at each odd input. The four cases are

| e mod 4 | b mod 4 | s₃ mod 8 | Base constant mod 4 |
|---:|---:|---:|---:|
| 1 | 0 | 5 | 0 |
| 1 | 2 | 1 | 2 |
| 3 | 0 | 3 | 2 |
| 3 | 2 | 7 | 0 |

The middle pair contributes u₂² to the constant. Its choices give 0 and 1. Thus the four resulting identities each have slope 4 and together cover all target residues.

## No five-term affine family when 3 divides d

Suppose a sum of k≤5 terms P_d(a_i n+b_i) is a nonconstant linear polynomial in n. Its cubic and quadratic coefficients vanish, so ∑a_i³=0 and ∑(1+d b_i)a_i²=0. At least one slope is nonzero. Divide every slope by their common highest power of 3. The two equations stay zero after removing their common factors, and at least one resulting slope is a unit modulo 3.

The quadratic equation implies that the number of slopes not divisible by 3 is a multiple of 3. There are at most five, so that number is exactly three. Cubes of these three slopes are ±1 modulo 9, and all other cubes vanish modulo 9. A sum of three signs cannot be zero modulo 9. This contradiction rules out a nonconstant linear output. Any remaining affine-index formula has constant output or produces a polynomial of degree at least two, whose integer image has density zero. A finite collection of such formulas cannot cover all integers.

## Replay

The checker constructs the formulas in all 140 applicable parameters through d=160 and tests each target from −40 to 40, for 11,340 exact signed-integer identities. The proof covers unbounded targets and parameters. [Checker](./check-pyramidal-six-affine.cjs)

## All polygon sizes through 121

These fourteen affine identities fill every gap through 121 sides. Each row gives Σᵢ P_{r−2}(aᵢ n+bᵢ); the slope ±1 covers every integer.

| r | Slopes a_i | Shifts b_i | Sum |
|---:|---|---|---:|
| 10 | (-3, -2, 5, -4, -3, 1) | (0, 0, 0, 0, -1, 1) | n + 1 |
| 18 | (-3, -2, 5, -4, -3, 1) | (0, -1, 0, 0, 0, 0) | −n |
| 26 | (-13, 7, 7, 8, 10, -1) | (8, 0, -4, -3, -10, 18) | −n + 21237 |
| 34 | (-3, -2, 5, -4, -3, 1) | (12, 7, -4, -1, -5, 23) | n + 75150 |
| 42 | (-22, 1, -7, 12, 21, 1) | (4, 3, 8, 2, -6, -1) | −n + 2630 |
| 50 | (-29, -2, -1, 4, 23, 23) | (0, -5, 12, -2, 2, -2) | −n + 12813 |
| 58 | (0, 5, 6, -7, 1, 1) | (0, 0, 0, 0, -1, -1) | n |
| 66 | (-22, -20, 1, 5, 21, 21) | (-8, -1, 9, -7, 6, 4) | −n + 1725 |
| 74 | (-43, -4, 1, 1, 22, 41) | (-3, -2, -3, -1, 1, 3) | −n − 346 |
| 82 | (-27, -4, -3, 1, 13, 26) | (8, 3, 2, -3, -3, -8) | −n − 161 |
| 90 | (-17, -6, -1, 3, 12, 15) | (0, 0, 1, -1, 0, 0) | −n + 1 |
| 98 | (-19, -7, 4, 13, 13, 14) | (-6, 8, 0, 0, 0, 9) | n + 16320 |
| 106 | (-17, -9, -4, 10, 11, 15) | (-2, -7, -4, -2, 6, 3) | −n − 2960 |
| 114 | (-29, -12, -9, 11, 18, 27) | (2, 7, -4, -7, 2, -3) | −n − 1280 |

The checker verifies all four polynomial coefficients exactly for each row. Together with the uniform result, this proves at most six terms for all 3≤r≤121 and for all other r with 8∤(r−2). At r=26, 50, 74 and 98 the mod-9 argument makes six optimal for finite families of affine-index recipes. At r=58 the zero term can be dropped.

## Why pairing stops at the excluded residue class

If 8 divides d, three opposite-slope pairs cannot yield a nonconstant affine-linear identity. Their quadratic cancellation would read Σᵢ(1+(d/2)sᵢ)aᵢ²=0. Divide the slopes by their common power of two, then reduce modulo 4. The coefficients are all 1 modulo 4, so the sum is the number of odd reduced slopes modulo 4. That number is between one and three, a contradiction.

More generally, when 8 divides d no finite family of at most four affine-index formulas covers every integer. For any linear output the same quadratic cancellation after normalizing the slopes is Σᵢ(1+d bᵢ)aᵢ²=0. Modulo 4 there must be exactly four odd slopes, but four odd squares sum to 4 modulo 8, contradicting the cancellation. With the same density-zero argument as above, even a finite family cannot cover every integer. Consequently the five-term identity at r=58 is optimal for finite affine-index recipes, not necessarily for unrestricted representations.
