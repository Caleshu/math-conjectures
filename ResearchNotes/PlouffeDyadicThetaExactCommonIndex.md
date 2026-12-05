# Exact common indices and their growth in the theta fields

For a number field L, let i(L) be the gcd of the indices [O_L:Z[α]] over its integral primitive generators. The earlier note determines which primes divide i(L) for the power-of-two theta fields. This note computes their exact exponents by a finite recurrence for unramified primes. It also gives the leading growth rate for the actual common index. The unramified-prime dependence on the decomposition type is classical, as in Nart's general index theory. The recurrence here is a direct digit calculation in the degrees needed by these fields. [Nart, On the index of a number field](https://doi.org/10.1090/S0002-9947-1985-0779058-2) · [Published common-index-prime theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/PlouffeDyadicThetaCommonIndex.md)

Let F_k=Q(r_k²) and M_k=Q(r_k) as in the companion notes. Explicit first values include i(F₄)=3⁷, i(F₆)=3¹⁹⁹·7¹⁵, i(M₅)=7¹⁵, and i(M₇)=3²⁸²·7⁵⁴⁵. The exceptional M₃ still has i(M₃)=1. This does not decide its monogeneity.

## Exact digit recurrence

At an unramified prime p, suppose the residue-field degree multiset contains g_d copies of d for d in {1,2,4}, as happens at all inert primes of interest. Complete locally and choose one element in each unramified factor. Their conjugates in a common unramified extension must be distinct. Then they give a local generator. The exponent of the index is half the exponent of its polynomial discriminant because the maximal order discriminant is a unit. By the Vandermonde formula it is the sum, over n≥1, of the number of unordered pairs of conjugates sharing a residue modulo p^n.

Use the unique Teichmüller digit expansions in the common unramified extension. Frobenius acts on each digit. At depth n, consider an orbit of prefixes with size e. Assign g_d whole conjugate orbits of final sizes d to this prefix orbit, with e dividing d. The number of conjugates per prefix is W/e, where W=Σ d g_d, so this node contributes e·binom(W/e,2). For the next digit, following one representative prefix through its orbit applies Frobenius^e to the digit. The children of size eh are therefore counted by I_(p^e)(h), the number of monic irreducibles of degree h over F_(p^e). The permitted h are 1, 2, and 4 when eh is at most the largest final degree. Distribute the g_d among these children, respecting divisibility by eh, and minimize the total child cost. Then add the current node contribution. The depth-zero root has no pair contribution.

This recursion is finite. Empty nodes or those holding just one orbit of size e can stop with zero future cost. For other nodes, an assignment which keeps every orbit in one child of the same prefix size can be discarded. In such an assignment the extra digit is fixed by Frobenius^e, so it can be removed and the following digits brought forward, strictly reducing the cost. Every other recursive call either assigns strictly fewer conjugates to a node or increases its prefix size. Feasible finite assignments exist by choosing enough distinct full-size prefix orbits at a sufficiently deep level. Thus the recurrence attains the optimum. An optimum realized by finitely many digits lifts by the Chinese remainder theorem to a global integer of the field, and distinct conjugate prefixes guarantee that the lifted element is primitive and has the same index exponent. Consequently the optimum is exactly v_p(i(L)).

Run `node ResearchNotes/check-plouffe-dyadic-theta-exact-index.cjs` from the repository root. The exact checker applies the recurrence to every common prime for the first seven levels. It gives these values for F_k and the extra odd multipliers:

| k | i(F_k) | i(M_k) for odd k |
|---:|---|---|
| 2 | 1 | |
| 3 | 3 | 1 |
| 4 | 3^7 | |
| 5 | 3^42 | 7^15 |
| 6 | 3^199 · 7^15 | |
| 7 | 3^894 · 7^109 · 11^9 | 3^282 · 7^545 |

As a simple check on the first nontrivial exponent 7, at p=3 the degree-16 squared field has eight quadratic factors. Three can take distinct quadratic residues at no cost; three rational prefix orbits can each fit one quadratic at a cost of one. The final two cost at least two each. The pattern can be separated completely by the next digit. [Checker](check-plouffe-dyadic-theta-exact-index.cjs)

## Leading asymptotic

For fixed odd inert p, let n=[L:Q]. All but at most four conjugates belong to factors of the same degree D. In a squared field D=2. In an odd-level multiplier field D=4 for p≡3 mod 8 and D=2 for p≡7 mod 8.

For each depth m, the n conjugates lie in at most p^(Dm) residue classes. Cauchy–Schwarz gives a pair-count lower bound n²/(2p^(Dm))−n/2. Sum over 1≤m≤floor(log_(p^D)(n)). This gives a lower bound n²/[2(p^D−1)]−O_(p,D)(n log n).

For an upper bound, choose independent uniform random elements in each local factor. Pairs from distinct factors with at least one of degree D collide modulo p^m with probability p^(−Dm). Pairs within one full-degree factor have collision probability p^(-m(D−gcd(D,a))) when the Frobenius displacement is a. The finitely many degree-one pairs contribute only O(1/(p−1)). Almost surely all conjugates are distinct, so the minimum is at most this expected cost. The upper bound is n²/[2(p^D−1)]+O(n/(p−1)), with an absolute implied constant since D is at most 4 and there are at most four linear conjugates. Therefore for fixed p,

v_p(i(L))/n² → 1/[2(p^D−1)].

The known classification gives zero at 2 and at split primes, and shows that a common prime is at most n. The expected-cost bound thus gives v_p(i(L))/n²=O(1/p²) uniformly on the nonzero support, so limit and sum can be interchanged against log p. It follows that

- For F_k, and hence for even-level M_k, log i(L)/[L:Q]² tends to C₂=½ Σ_(p≡3 mod 4) log(p)/(p²−1).
- For odd-level M_k, it tends to C_odd=½ Σ_(p≡3 mod 8) log(p)/(p⁴−1) + ½ Σ_(p≡7 mod 8) log(p)/(p²−1).

In fact the error in log i(L) from its leading term is O(n^(3/2) log n) for either family. For the lower bound at primes with degree D, truncate the prime sum at Y=n^(1/D). If q=p^D and m=⌊log_q n⌋, the omitted geometric tail in the collision bound is n² q^(−m)/[2(q−1)] = O(n), since q^(m+1)>n. Thus for each prime p≤Y the loss, multiplied by log p, is O(n log n). Summing over these primes costs at most O(n Y log n). The omitted main prime sum over p>Y is O(n² log(Y)/Y^(D−1)) by comparison with an integral, also O(n Y log n). The upper-bound error over p≤n is O(n log² n) using the sum of log(p)/(p−1) over all integers in that range. The largest of these errors occurs for D=2.

Sieve sums through 1,000,000 give approximately 0.11436793 and 0.03492304, respectively. Bounding both tails at cutoff H by the integral of log(x)/[2(x²−1)] over [H,∞) gives (log H+1)/[2H(1−H^(-2))], below 0.00000741 at H=1,000,000. The numerical values are only approximations; the Euler-prime expressions and limits are exact. Targeted searches did not establish priority for this application of the index minimum to the theta families.
