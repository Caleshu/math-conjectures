# Exact theta multiplier polynomials at 16 and 64

Plouffe's [polynomial supplement](https://plouffe.fr/articles/polynomials%20for%20%20theta_3.pdf) prints equations of degrees 16 and 64 for the theta ratios at $16i$ and $64i$. Both printed polynomials are exact primitive minimal polynomials. In contrast to the [odd-index audit](PlouffeOddThetaFactorization.md), this certificate works entirely in a triangular ring over the integers and does not require numerical error bounds.

Write $a_j=\theta_3(4^j i)/\theta_3(i)$, $b_j=\theta_4(4^j i)/\theta_3(i)$, where the arguments are in the upper half-plane. Splitting the defining series into even and odd indices gives $a_{j+1}=(a_j+b_j)/2$. The theta duplication identities give $\theta_3(2\tau)^2=(\theta_3(\tau)^2+\theta_4(\tau)^2)/2$ and $\theta_4(2\tau)^2=\theta_3(\tau)\theta_4(\tau)$. The first identity follows by writing every same-parity pair as $(r,s)=(x+y,x-y)$; the second is [DLMF 20.7.11](https://dlmf.nist.gov/20.7.E11) at zero. Applying the second identity twice, and the first once, yields $b_{j+1}^4=a_j b_j(a_j^2+b_j^2)/2$. At $i$, modular inversion together with the quartic identity gives $a_0=1$, $b_0^4=1/2$.

Now set $A_j=2^{j+1}a_j$, $B_j=2^{j+1}b_j$. Then
```
A_0 = 2          B_0^4 = 8
A_{j+1} = A_j + B_j
B_{j+1}^4 = 8 A_j B_j (A_j^2 + B_j^2)
```
In particular, $A_j$ is integral of degree at most $4^j$, since each adjoining of $B_k$ has degree at most four.

For $j=2,3$, let $F_j$ be Plouffe's polynomial and normalize $F_j(T/2^{j+1})$ to a monic polynomial $Q_j(T)$. All 82 signed coefficients of the two source polynomials were compared to the PDF. The checker substitutes $2+\sum_{k=0}^{j-1}B_k$ into $Q_j$, reducing exponents of each $B_k$ by its quartic relation. In each case the result is identically zero as a polynomial in the basis with every exponent below four. This proves vanishing at the actual theta ratio, since the theta values satisfy the relations; it does not rely on selecting a root by approximation.

Both $Q_j$ reduce to irreducible polynomials modulo 5 by the finite-field Frobenius test. It follows that their degrees are minimal over the rationals. The printed polynomials have constant 1, so both are primitive. This certifies two more even-index rows; the [36 and 100 certificates](PlouffeTheta36And100MinimalPolynomials.md) complete the audit of the remaining even rows. The duplication formulas are classical. No priority claim is made for the specific certificates.

[Standalone checker](check-plouffe-theta-duplication.cjs). Run `node ResearchNotes/check-plouffe-theta-duplication.cjs` from the repository root.

For a uniform description, see the [power-of-two degree theorem](PlouffeDyadicThetaDegrees.md).
