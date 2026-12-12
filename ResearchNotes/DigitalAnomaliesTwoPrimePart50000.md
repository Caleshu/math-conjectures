# Three-digit anomalies in two-prime bases: small full prime-power part through 50,000

**Result.** If B=P Q where P<Q are powers of distinct primes and P≤50,000, there is no three-digit digital anomaly. This only extends the two-prime family. The [existing all-factor-parts theorem](https://github.com/Caleshu/math-conjectures/blob/main/ResearchNotes/DigitalAnomaliesSmallPrimePowerPart.md) still applies with threshold 183 and any number of primes. The [semiprime-specific scan](./DigitalAnomalySemiprimeBases.md) already covers the squarefree subfamily for smaller prime through $10^7$; the extension here also allows higher prime powers. The unrestricted problem in [Seraj](https://arxiv.org/html/2512.06056v1) remains open.

## Exact bounds

Let B=P Q, P=p^alpha<Q=q^beta, N=B^3, d=N-y; the defining equality gives xd=N y^2, with B^2≤x<N. Thus 0<y<sqrt(N), d|N^3 (since d|N y^2 and y≡N mod d), and we have d/N=A/C=p^u/q^v in lowest terms, with 0≤u≤6alpha and 1≤v≤3beta. For completeness: at least one prime dividing N has valuation in x smaller than in N. At that prime v_p(d)>2v_p(y); this forces v_p(y)=v_p(N), since otherwise v_p(N-y)=min(v_p(N),v_p(y)). It cannot be q, because Q^3>sqrt(N)>y. Therefore v_p(d)>v_p(N), and v_q(d)=v_q(y)<v_q(N). Thus u≥1, and p and q are coprime.

With e=C-A>0, y/N=e/C<1/sqrt(N). This gives C>sqrt(N), C<2A, and A=C(1-y/N)>sqrt(N)-1. Therefore sqrt(N)<P^6+1. If Q≥P^3+1, sqrt(N)≥P^6(1+1/P^3)^(3/2)>P^6+1, by the tangent inequality, so Q≤P^3. If v≤2beta then C≤Q²≤(P Q)^(3/2)=sqrt(N), contrary to C>sqrt(N). Thus **2beta<v≤3beta**, in particular v≥3.

For given A and v, at most the least integer q with q^v>A need be considered, not all primes q. If q is any larger integer, then (q−1)^v>A, so e>q^v−(q−1)^v≥q^(v−1)≥sqrt(C). But e<C/sqrt(N)≤sqrt(C) since C=q^v|N. This is incompatible. The same gap argument shows that gcd(u,v)=1 is necessary (not used by the checker), since if gcd(u,v)>1 then A and C are both perfect powers of the same exponent ≥2 and the gap is at least sqrt(C).

## Reproduction

For each prime power P≤50,000 and each 1≤u≤6alpha, set A=p^u. The necessary C<2A implies v≤bit_length(A), since q≥2. Find the least q with q^v>A using an exact integer floor root. No primality test on q is necessary: the scan rejects every candidate even allowing composite q coprime to p. The smallest possible Q is q^ceil(v/3). Reject if either Q>P³ or e²(PQ)^3≥C², since larger Q cannot restore either necessary condition. Zero candidates survive these tests. The script includes a final exact reconstruction check for use if the limit is raised.

The [checker](./check-two-prime-part-50000.cjs) was replayed once with BigInt binary-search roots and once with a floating seed corrected by exact neighbor checks. Each replay checked 5,217 full prime-power parts, 32,682 numerator powers, and 1,524,932 exponent/root pairs; each found zero surviving gaps. This is an exact computational proof for the stated family, not a Lean formalization or an all-base result.

```sh
node ResearchNotes/check-two-prime-part-50000.cjs 50000 binary
node ResearchNotes/check-two-prime-part-50000.cjs 50000 float
```
