# The only decimal digital anomaly is 5 ÷ 2 = 2.5

Under [Seraj's Definition 1.1](https://arxiv.org/html/2512.06056v1#S1), the sole anomaly in base ten is the original example. This uses the explicit logarithm estimate in Seraj's Lemma 4.2 and a reproducible integer-arithmetic continued-fraction certificate. The result does not rule out longer anomalies in other bases.

Set N=10^k and d=N−y. Then x/N=y²/d<1, so y<√N. Also d divides Ny², and hence divides N³, because y≡N (mod d). Write d=2^s5^t. The reduced denominator of x/N is a power of two and v₂(y)=k by the [elementary denominator restriction](./DigitalAnomalyDenominatorAndThue.md), so s≥k. Because y<√N<5^k, v₅(y)<k, hence t=v₅(y)<k. Put u=s−k and v=k−t. Then v≥1, k≥v, and

    1−10^(−v/2) ≤ 1−10^(−k/2) < 2^u/5^v < 1.

For v=1, the only possible u is 2, since 1/5 and 2/5 are too small, 4/5 is allowed by the first bound, and 8/5 is too large. This implies y=N/5; y²<N forces N<25 and hence k=1. The defining equation gives x=5, y=2. For v=2, the greatest power of two below 5² is 16, giving ratio 16/25<9/10. For v=3 it is 64, giving ratio 64/125<9/10. These violate the bound.

For v≥4 define Λ=v log 5−u log 2. We have u<3v, Λ>0, and Λ<2·10^(−v/2) by −log(1−t)<2t for 0<t<1/2. [Seraj's explicit logarithm bound, Lemma 4.2](https://arxiv.org/html/2512.06056v1#S4), with C=3v and D=2·32^8 log(2)log(5)<4.4·10^12, now gives

    (log 10) v/2 < log 2 + D log(3v).

This implies v<10^15: at the endpoint the left side exceeds 10^15, the right side is less than 1+47D, and the difference increases thereafter (derivative log(10)/2−D/v>0).

Moreover log 2>2/3, so |u/v−log(5)/log(2)|<3·10^(−v/2)/v<1/(2v²), using 6v<10^(v/2) for v≥4. By Legendre's continued fraction criterion, the reduced fraction p/q=u/v must be a convergent of log(5)/log(2), with q≤v and p/q below that number. It must satisfy

    0 < q log 5−p log 2 ≤ Λ < 2·10^(−max(4,q)/2).

The [checker](./check-decimal-digital-anomalies.cjs) excludes all these convergents. It computes certified intervals for log 2 and log(5/4) with 80 terms of the positive series 2 Σ x^(2j+1)/(2j+1), at x=1/3 and 1/9 respectively. Each integer-floor error is less than one unit of scale 10^(−65), and the geometric bound on the remaining tail is less than another such unit. The checker certifies the two ratio endpoints have a common continued-fraction prefix through the first denominator exceeding 10^15. The 32 convergents within the range are each on the wrong side or have certified error greater than 2·10^(−min(50,⌊max(4,q)/2⌋)), which is at least the right side of the displayed inequality. There is thus no candidate with v≥4.

The [complete classification for bases 2 through 100](./DigitalAnomaliesBasesThrough100.md) contains exactly eight base-specific examples, only two with two digits and none longer.
