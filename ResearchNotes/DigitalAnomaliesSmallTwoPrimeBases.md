# Digital anomalies in bases at most 100 with at most two distinct prime factors

For every base from 2 through 100 with at most two distinct prime factors, the complete list under [Seraj’s Definition 1.1](https://arxiv.org/html/2512.06056v1#S1) is:

| Base | Digits | Numerator x | Denominator y |
| ---: | ---: | ---: | ---: |
| 6 | 2 | 18 | 4 |
| 10 | 1 | 5 | 2 |
| 36 | 1 | 18 | 4 |
| 68 | 1 | 17 | 4 |

There are 56 bases with exactly two distinct prime factors, plus 35 prime-power bases. The eight bases in this range outside the theorem are 30, 42, 60, 66, 70, 78, 84, and 90. Base 42 has the known two-digit example x=1323, y=36. The base-6 and base-36 entries are the same rational identity with 6²=36. Their input digit lengths differ. The base-68 identity can be verified directly as 17/4=4+17/68. The result is a complete classification on the stated base set, and the general question of three or more digits stays Open. Literature priority has not been established.

The [companion calculation](./DigitalAnomaliesBasesThrough100.md) covers the eight remaining bases and gives the complete list for bases through 100.

## Reduction to two logarithms

Write N=B^k and d=N−y. The equation gives xd=Ny² and 0<x<N implies y²<d<N. Also d divides Ny² and hence divides N³, because y≡N modulo d. Since 0<x<N, there is a prime r dividing N with ν_r(x)<ν_r(N). Comparing valuations in xd=Ny² gives ν_r(d)>2ν_r(y). If ν_r(y) differed from ν_r(N), the valuation of their difference would be at most ν_r(y), a contradiction. So ν_r(y)=ν_r(N). This immediately rules out prime-power bases.

For B=p^a q^b with p^a<q^b, only r=p can have this property, since (q^b)^k>√N. Thus ν_p(y)=ak and ν_p(d)≥ak. Also ν_q(y)<bk and ν_q(d)=ν_q(y) because q^{bk}>√N>y. Put u=ν_p(d)−ak≥0 and v=bk−ν_q(d)≥1. We have v≤bk and d/N=p^u/q^v. Consequently

    0 < 1−p^u/q^v = y/N < B^(−k/2) ≤ B^(−v/(2b)) < 2^(−v/2).

The last strict inequality uses B>2^b. For v≥40, the positive quantity Λ=v log q−u log p is therefore less than 2·2^(−v/2), by −log(1−t)<2t for 0<t<1/2.

## A bound on v and the finite continued-fraction certificate

By [Seraj’s Lemma 4.2](https://arxiv.org/html/2512.06056v1#S4), with C=7v and D=2·32^8 log p log q<5.5·10^13, we get v log(2)/2 < log(2)+D log(7v). Here u<v log(q)/log(p)<7v since p≥2 and q≤100<2^7. At v=10^17, the left side exceeds 2.5·10^16 and the right side is below 1+42D. The derivative of the left side minus the right side is greater than 1/4−D/v and positive for all larger v. Hence v<10^17.

Now |log(q)/log(p)−u/v|=Λ/(v log p)<4·2^(−v/2)/v<1/(2v²) for v≥40. The final inequality is 8v<2^(v/2), true at 40 and increasing in strength thereafter. By Legendre’s criterion, the reduced fraction j/l=u/v occurs among the convergents of log(q)/log(p) and has l≤v. It must be below that number and satisfy

    0 < l log q−j log p ≤ Λ < 2·2^(−max(40,l)/2).

The exact checker obtains certified intervals for log p and log q, reducing each integer to a ratio in [1,2] times a power of 2. For a ratio A/B in that interval, use log(A/B)=2 Σ x^j/j over positive odd j with x=(A−B)/(A+B)≤1/3. The first 100 terms are floored at scale 10^80. The 100 floor losses contribute less than 100 integer units and the remaining tail less than one unit. Indeed the tail is bounded above by 3·(1/3)^201 and 10^80<3^200. Using rational arithmetic on the lower and upper endpoints certifies the common continued-fraction prefix through the first denominator ≥10^17. At each convergent below that cutoff, either the upper bound on l log q−j log p is negative or the lower bound exceeds 2·2^(−min(200, floor(max(40,l)/2))). This comparison uses only integer shifts and implies the required exclusion.

## Exact small-exponent search

For 1≤v<40, iterate every u≥0 with p^u<q^v and set Δ=q^v−p^u. For each k≥ceil(v/b), the inequality y<√N requires Δ²B^k<q^{2v}. This fails monotonically in k, so the loop halts when it first fails. Reconstruct d=p^{ak+u}q^{bk−v}, y=N−d, and test integrality and the digit bounds on x=Ny²/d. The checker independently enumerates every y<√N for lengths 1 through 4 on all 56 bases and verifies it recovers the same results.

Reproduced with exact BigInt arithmetic across 56 bases, 35 ordered prime pairs, and 1,217 continued-fraction convergents. Run `node ResearchNotes/check-two-prime-digital-anomalies.cjs` to replay the [certificate](./check-two-prime-digital-anomalies.cjs).
