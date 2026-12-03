# Propp’s exact Aztec-diamond periods on the tail at every precision

Let F be either L₀(m)=L(2m)/2^(2m−1) or L₁(m)=L(2m−1)/2^(m−1) in Propp’s Conjecture 4. For every k≥2, both sequences have least eventual period 2^k modulo 2^k. More precisely,

    F(m+2^(k−1))−F(m) ≡ 2^(k−1) (mod 2^k)
    for every m≥28(k−1)+6.

At k=1 the sequences are odd, so their period is one. The theorem determines the exact period at every precision on a tail. Propp asks for periodicity from the first index. The unchecked initialization for general k is quantified below. [Propp’s Conjecture 4](https://math.colgate.edu/~integers/x30/x30.pdf#page=8) · [Linear certificate and finite base cases](ProppAztecConjecture4LinearCertificate.md)

## Compatible tail polynomials

Fix e∈{0,1} and write a(x)=F(2x+e) at the indices where it is defined. The linear certificate shows that for every k≥1, a(x) agrees modulo 2^k with an integer-valued Newton polynomial P_k(x) of degree at most 7(k−1) for x≥14(k−1)+3. These are the polynomials with integral coefficients in the binomial basis binom(x,j). They can be translated to origin zero with integral coefficients, by Vandermonde’s identity also at negative integer shifts.

The reductions of P_(k+1) and P_k agree at every sufficiently large integer. Taking forward differences at a large integer shows that all translated binomial coefficients in their difference vanish modulo 2^k. Translating back shows the same at zero. Consequently these polynomials define a compatible system at all x∈Z₂ and can be written

    P(x)=Σ_(j≥0) c_j binom(x,j),      v₂(c_j)≥ceil(j/7) for j≥1.

Indeed, the coefficient of degree j has vanished modulo 2^k whenever j>7(k−1), and the largest such k is ceil(j/7). Binomial polynomials are 2-adic integer-valued by continuity from nonnegative integers. The series therefore converges uniformly and defines a continuous function. These are the usual Mahler coordinates, although this construction directly provides the coefficients and their bounds. [Mahler, An Interpolation Series for Continuous Functions of a p-adic Variable](https://doi.org/10.1515/crll.1958.199.23)

## The coefficients at small indices

For each s=0,…,6, the existing full period certificates with k=s+2 give

    P(x+2^s)−P(x) ≡ 2^(s+1) (mod 2^(s+2)).

To pass from F to P, first use the eventual agreement at all large integers and then apply continuity to extend to all of Z₂. The base k=2,3,4 uses the published small-modulus formulas. The linear certificate gives k=5 through 8.

These checks imply v₂(c_j)≥floor(log₂ j)+1 for 1≤j≤42. Use induction on j and put r=floor(log₂ j), H=2^r. In the binomial basis the coefficient of binom(x,j−H) in P(x+H)−P(x) is

    c_j + Σ_(i=1)^(H−1) binom(H,i)c_(j−H+i).

This follows by Vandermonde, with higher j excluded because the shift is the nonnegative integer H. The coefficient of a function taking values in 2^(r+1)Z₂ is itself in 2^(r+1)Z₂ by finite differences at zero. By induction the terms with i<H have valuation at least r+1, since v₂(binom(H,i))=r−v₂(i) and j−H+i≥i. Hence c_j also has that valuation. The binomial valuation follows from binom(H,i)=(H/i)binom(H−1,i−1), whose second factor is odd.

## The shift at all higher precisions

For all j≥43, the degree bound gives ceil(j/7)≥floor(log₂ j)+2. This is immediate up to j=63 and follows on each higher dyadic interval by checking its smallest j. For any h=2^s, the normalized difference of a basis term is

    [binom(x+h,j)−binom(x,j)]/h
        = Σ_(i=1)^min(j,h) [binom(h,i)/h] binom(x,j−i).

Since v₂(binom(h,i)/h)=−v₂(i), all terms with j≥43, multiplied by c_j, vanish modulo four. For j≤42 and s≥6, all the terms have i≤h and

    binom(h,i)/h = ((−1)^(i−1)/i) ∏_(u=1)^(i−1) (1−h/u).

The last product is 1 modulo two because u<42<2^s. By the low-index coefficient bound, c_j/i is even. Thus after multiplying by c_j, the quotient is congruent to c_j(−1)^(i−1)/i modulo four. This is independent of s. The case s=6 has normalized difference 2 modulo four from k=8. Hence P(x+2^s)−P(x) is 2^(s+1) modulo 2^(s+2) for every s≥6 and all x. Combined with the base certificates this gives every s≥0.

## Return to the two sequences

At precision k use s=k−2. If m≥28(k−1)+6, both indices m and m+2^(k−1) agree with their corresponding polynomial on the same parity. The half-shift congruence follows. Two such shifts give eventual period 2^k. Any two eventual periods have their greatest common divisor as an eventual period, by the Euclidean algorithm far enough along the tail. Its half is excluded at every sufficiently large m, so the least eventual period is exactly 2^k. In fact for either parity the function (P(x)−P(0))/2 preserves all 2-adic distances on Z₂. For nonnegative integer arguments whose difference is 2^s times an odd integer, telescope the congruence over that odd number of steps. Extend to 2-adic arguments by continuity.

For k≥9 the half shift itself exceeds the initialization threshold 28(k−1)+6. Therefore the initial half-shift comparisons at precision k are equivalent to the agreements F(m)≡P(floor(m/2)) modulo 2^k for the appropriate parity at 1≤m<28(k−1)+6. The same agreements characterize periodicity from the start with shift 2^k, since the shifted value always lies in the proved tail. This identifies the entire remaining obstruction. The polynomials used here describe both tails at every precision and do not automatically describe the small indices.

There is an equivalent generating-function target. Multiply the actual parity series modulo 2^k by (1−z)^(D+1), where D=7(k−1). The resulting numerator must have degree at most D for e=1, and at most D+1 for e=0, where x=0 is the artificial index m=0. A binomial polynomial of degree at most D has numerator degree at most D, and changing one initial coefficient adds a constant multiple of (1−z)^(D+1). Conversely a numerator of degree at most D gives an integer-valued binomial polynomial at every nonnegative x. In the even case its term at degree D+1 can be removed by changing only x=0. The existing proof gives the general bound 3(D+1). Thus one concrete all-precision target is cancellation of the high numerator coefficients modulo 2^k.

## Verification

The proof of the infinite lifting step uses only the already checked k≤8. The supplemental checker starts with direct boundary Gram residues modulo 256, reconstructs the four binomial expansions at the origin, checks the coefficient bounds and evaluates the limiting divided difference modulo four in the binomial basis. The replay passed 196 coefficient divisibility checks and 168 limiting-difference coefficient checks, in addition to 1,904 half-shift checks. [Supplemental checker](check-propp-tail-period.cjs)

Run the supplemental checker from the repository root:

```sh
node ResearchNotes/check-propp-tail-period.cjs
```

**Follow-up:** The [full proof](ProppAztecConjecture4FullProof.md) establishes periodicity from the first board at every power of two.
