# Denominator restrictions and Thue equations for digital anomalies

Use [Seraj’s definition](https://arxiv.org/html/2512.06056v1#S1): x/y=y+x/B^k and B^(k−1)≤x<B^k. Write x/B^k=a/b in lowest terms, with 0<a<b. Then

    a B^k = y(by+a).

The earlier [fraction classification](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/DigitalAnomalyFractions.md) settles attainability at k=2. The results below apply to additional scopes of the longer-length question.

## The denominator uses only a small part of the base

Let D be the full divisor of B supported on the primes of b. Since b divides B^k, every prime of b divides B. For p|b, neither a nor by+a is divisible by p. Taking valuations in the displayed identity gives v_p(y)=k v_p(B). Thus D^k divides y. The same identity and a<b give y²+y<B^k. Therefore

    b ≤ D^k ≤ y < B^(k/2),   so D² < B.

In particular, **there are no digital anomalies in any prime-power base at any length.** If B=P Q with P and Q powers of distinct primes and P<Q, D can only be P. So b is a power of the prime underlying P, and y is an exact multiple of P^k in the sense that its valuation at that prime is k v_p(P). In ordinary base 10 only reduced denominators that are powers of 2 can occur, and v₂(y)=k. This argument uses the entire prime-power parts of B, which can be substantially larger than the corresponding parts of b.

An independent proof of the prime-power corollary starts with N=B^k and d=N−y. Integrality gives d|N³. If B is a prime power then d<N implies d|N, hence d|y and x/N=y²/d≥1, a contradiction.

## Squarefree numerator gives an explicit bound on the number of solutions

Suppose a is squarefree, including a=1. Reducing the equation modulo a gives a|y², so y=a u for a positive integer u. It follows that

    B^k = a u(bu+1),   gcd(u,bu+1)=1.

For k≥2 every prime divisor of a must divide one of u and bu+1. Write a=rs, where r is the product of those dividing u and s the product of those dividing bu+1. Prime valuations give positive integers U,V with

    u = r^(k−1) U^k,
    bu+1 = s^(k−1) V^k,
    B = a U V.

Thus every anomaly gives a positive solution of

    s^(k−1) V^k − b r^(k−1) U^k = 1.

Conversely a positive solution for any ordered factorization a=rs gives u,y,B as above. Retain a candidate only if b|B^k, B≥2, and aB≥b. Then x=aB^k/b is integral, the defining equality holds, and the digit bound is exactly aB≥b since a<b. The additional divisibility is essential when reconstructing x from a fractional-part equation.

For k≥3, [Bennett’s Theorem 1.1](https://personal.math.ubc.ca/~bennett/B-Crelle2.pdf#page=3) gives at most one positive pair (U,V) for each ordered factorization. Therefore there are **at most 2^ω(a) anomalies at each fixed squarefree fraction and fixed length k≥3**, where ω counts distinct prime factors. In particular at most one can have a given unit fraction at a given length.

## Infinite classes of forbidden unit fractions at specified lengths

For a=1 the equation is V^k−b U^k=1. Let d≥3 divide k. If b=c^d−1 or c^d+1 for an integer c≥2, the positive pair (V',U')=(c,1) is already the sole solution of |V'^d−b U'^d|=1 by Bennett. Apply this to V'=V^(k/d) and U'=U^(k/d). The plus case has the wrong sign. The minus case forces U=1 and y=1, which is impossible for an anomaly since x/y would be an integer. For b=2 the same argument uses c=1 and b=c^d+1. If b=c^d, consecutive positive d-th powers cannot differ by one, which also excludes the fraction. For example at k=3 the exclusions include 1/7, 1/8, 1/9, 1/26, 1/27 and 1/28.

## Reduction of the existential search over lengths

If an anomaly exists at length k≥3 and d≥3 divides k, use B'=B^(k/d). The equality has the same B'^d=B^k. Since aB'≥aB≥b, the digit lower bound holds as well. Thus the existence question for k≥3 reduces to length 4 and odd prime lengths. This also transfers the unit-fraction exclusions to all multiples of the stated exponents.

Exact integer controls directly enumerated 14 one-digit anomalies through base 250 and four two-digit anomalies through base 500. All 18 obeyed the denominator restriction and all four two-digit cases replayed the squarefree factor splitting. The small comparison ranges at k=3 and k=4 had zero anomalies. These checks cover the indicated ranges and serve as controls for the algebra. The unrestricted existence question stays open.
