# Counts of full affine queen placements in dimensions four, five and six

Consider the labeled graph z=a₁x₁+⋯+a_(d−1)x_(d−1)+c modulo n, in dimension d, either on the torus or represented on the ordinary board. Let F_d(p) count its admissible ordered slope vectors modulo p. The number of such placements at side n is

    n · ∏_(p^e∥n) p^((d−1)(e−1)) F_d(p).

The product is zero if any prime factor p≤2^d, and is empty for n=1. For the remaining primes, the following are exact.

- d=4: F₄(p)=(p−11)(p−13)(p−15).
- d=5: F₅(p)=(p−29)(p−31)((p−30)²+71).
- d=6: F₆(p)=p⁵−363p⁴+54,310p³−4,182,690p²+165,591,769p−2,691,439,347 for every p≥97. The six smaller admissible primes have the counts below.

| p | F₆(p) | Placements at side p |
|---:|---:|---:|
| 67 | 23,040 | 1,543,680 |
| 71 | 161,280 | 11,450,880 |
| 73 | 334,080 | 24,387,840 |
| 79 | 1,589,760 | 125,591,040 |
| 83 | 3,686,400 | 305,971,200 |
| 89 | 10,656,000 | 948,384,000 |

These count exactly the affine placements. The unrestricted counting question in the recent queens paper is separate. [Original modular queens theorem](https://arxiv.org/abs/2611.14754) · [Ordinary affine equivalence](./OrdinaryAffineQueens.md)

## From attack directions to a finite-field arrangement

Write the normal as (−a₁,…,−a_(d−1),1). The earlier affine criterion is that its dot product with every nonzero vector of {−1,0,1}^d is a unit modulo n. Equivalently, modulo every prime p dividing n all subset sums of the d weights are distinct. This is impossible if p<2^d, and p=2^d is composite for d≥2. When p>2^d, the binary powers give at least one solution.

Each permitted slope vector modulo p lifts freely to p^((d−1)(e−1)) vectors modulo p^e. The Chinese remainder theorem gives the product, and the offset c has n free choices. A placement determines its own slope vector and offset.

The excluded normals over the rationals form Kamiya, Takemura and Terao’s signed all-subset arrangement C in §3.4. It consists of one hyperplane for each nonzero {−1,0,1}^d vector up to sign. Over a prime field, the size of its complement follows by inclusion–exclusion on the hyperplanes, counting the common solutions for each subset of normal vectors as p^(d−rank). If reduction modulo p preserves the ranks, this gives their characteristic polynomial χ_C(p). A nonzero rank witness is a square minor whose determinant has absolute value at most d^(d/2) by Hadamard’s bound. Thus all of these ranks agree for p>d^(d/2). The last coordinate of any complement vector is nonzero, because the coordinate hyperplanes are included. Multiplication by its inverse makes the last coordinate 1, so F_d(p)=χ_C(p)/(p−1) when the ranks are preserved.

The characteristic polynomials used above are the published polynomials divided by (p−1). The application to affine queen counts needs the finite-field check, since substituting p into the rational characteristic polynomial can be wrong at small primes. At p=67 the rational quotient even gives −3,179,520, while the actual count is 23,040. [Kamiya, Takemura and Terao, §3.4](https://www.keisu.t.u-tokyo.ac.jp/data/2011/METR11-10.pdf#page=21)

## Exact small-prime checks

After normalizing the last weight to 1, each of the other weights can be put by sign in {2,…,(p−1)/2}. They have distinct representatives. Sort them increasingly. Every valid sorted tuple contributes exactly 2^(d−1)(d−1)! ordered signed tuples. Changing an individual sign only translates the subset-sum set. For a partial tuple with subset-sum set S, append a if S is disjoint from S+a. The new set is their disjoint union. The checker represents S by a p-bit integer, so this extension is a cyclic shift and an exact disjointness test.

I checked all admissible primes at most the Hadamard bound in dimensions four through six. There are none in dimension four, five in dimension five, and 29 in dimension six. The five in dimension five match the generic polynomial. Only the six displayed primes in dimension six differ. For those six I independently reran the exact enumeration with residue arrays and direct membership tests, and obtained the same counts. The implementation also matches the published polynomials at five six-dimensional primes beyond the bound, from 223 through 239. The optional full checker run repeats the complete finite-prime sweep. [Checker](./check-affine-queens-456.cjs). From the repository root, run `node ResearchNotes/check-affine-queens-456.cjs --full`.

## Exact counts at primes one or three above 2^d

For any d≥2 and prime p=2^d+1, there are exactly 2^(d−1)(d−1)! slopes. For any prime p=2^d+3, the count is d·2^(d−1)(d−1)!. Each prime case forms one class under coordinate permutations, sign changes and translations on the torus. The corresponding ordinary affine counts agree by the affine equivalence.

Cambie, Gao, Kim and Liu prove that a d-element set of weights with distinct subset sums modulo either of these two moduli is a unit multiple of {1,2,…,2^(d−1)}, with independent signs. For the prime queen count, normalize some chosen weight to 1. Up to sign and coordinate order, this gives the consecutive window of d powers of 2 shifted to put any of its d positions at exponent zero in the cyclic orbit in F_p^*/{±1}. Its orbit length is exactly d for p=2^d+1, since 2^d≡−1 and no smaller positive exponent gives ±1. The windows all coincide. For p=2^d+3 the orbit length is larger than d, since every 2^r for 1≤r≤d is strictly between 1 and p−1. A proper cyclic interval has a unique first position preceded by an omitted position, so the d shifted windows are distinct. After choosing a window there are independent signs and orderings on the d−1 remaining weights. This yields the two formulas. The unit scale cancels when normalizing the equation, and the offset is removable by a toroidal translation, which gives the one toroidal class. Prime-power sides follow by the lift formula above. [Cambie, Gao, Kim and Liu, Theorem 1.5](https://arxiv.org/pdf/2308.03748#page=2)

For example there are 42,255,360 labeled full affine placements for dimension seven and side 131, and 165,795,840 for dimension eight and side 257. These counts follow from the applied classification without enumeration. I verified the one-class patterns directly at (d,p)=(4,17) and (6,67). In dimension five at side 37 the computation gives three toroidal classes, represented by weights (1,2,4,8,16), (1,2,4,8,17) and (1,2,4,9,17), with 213,120 labeled placements in total. The characteristic polynomials and distinct-subset-sum classification are prior work. Priority for the arithmetic exceptions or queen-count application has not been established.

For unrestricted small sides, see [the exact counts at 11, 13, 17 and 19](./ToroidalQueensSmallPrimes.md).
