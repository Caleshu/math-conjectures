# Evnin: a nonquadratic continuum Gaussian obstruction
Source: Evnin, Section 5, https://arxiv.org/html/2611.34114#S5 asks which finite-dimensional holonomic perturbation results extend to realistic functional integrals. This is one negative nonlocal interacting model, not a resolution for local quartic theories or arbitrary observables.

Let Q=(1/2) sum_j lambda_j X_j^2 for independent standard real Gaussians, with lambda_j≥0 summable and infinitely many nonzero. For every integer r≥1, the formal series Z_r(t)=sum_{n≥0} E[Q^(rn)] t^n/n! is not D-finite and the perturbative coefficients are not P-recursive. Compactness implies infinitely many distinct nonzero lambda. The moment generating function M(z)=E exp(zQ)=prod_j(1−lambda_j z)^(−1/2) near 0, by Gaussian integration and integrability for small |z|. The product determinant is entire and has exactly the positive real zeros z=1/lambda_j with multiplicity. The analytic continuations of M have a pole or genuine algebraic singularity at every one of those points.

If Z_r were D-finite, its coefficients would be P-recursive (Stanley 1980; see Evnin's citation). Multiplying each by n!/(rn)! preserves P-recursiveness: the multiplier is nonzero hypergeometric, so in a recurrence the ratios of shifted multipliers are rational in n, and denominators can be cleared. Thus T(w)=sum E[Q^(rn)] w^n/(rn)! would be D-finite, and so would T(z^r), by polynomial substitution. But T(z^r) is (1/r) sum_{j=0}^{r-1} M(zeta^j z) with zeta=e^(2pi i/r), by filtering Taylor coefficients near 0. At each positive real point z=1/lambda_j only the unrotated summand is singular; all the others are analytic in a small neighborhood after continuing from the origin along a path avoiding the locally finite union of rotated singular rays' marked points. The unrotated term cannot cancel. Hence T(z^r) has infinitely many genuine finite singularities, impossible for a germ annihilated by a polynomial-coefficient ODE. The argument is valid even when Z_r itself has zero radius of convergence; the reweighted series used to prove the contradiction has positive radius.

Example: a massive free Gaussian field on a circle has positive trace-class covariance, with Fourier eigenvalues (m^2+j^2)^(-1), j in Z, m>0. Q=(1/2) integral phi(x)^2 dx. Then r=2 gives a genuinely quartic but nonlocal interaction (integral phi^2)^2/4. Its formal vacuum expansion has no fixed-width recurrence with polynomial coefficients. The local quartic integral of phi^4 is not covered. Priority has not been established.

Quadratic audit: for self-adjoint Schatten class B in integer class S_p, the same finite-rank equivalence holds for the regularized Z=det_p(I+tB)^(-1/2) and log Z. The canonical regularizing exponential in each factor is nonvanishing, so it changes none of the determinant zeros. In finite rank, logarithmic derivative is a rational function (simple poles plus polynomial from subtractions); the distinct zero count is the minimum leading degree of any polynomial ODE for Z. For log Z use its rational derivative or D-finite closure under integration; the minimum degree sentence for log Z is not asserted here. In a compact massive torus of dimension d, the free covariance belongs to S_p when 2p>d by the lattice eigenvalue sum, and B=C^(1/2) V C^(1/2) is S_p for bounded multiplication V by Schatten Hölder. Such B has infinite rank for nonzero V because C^(1/2) is injective with dense range and multiplication by a nonzero bounded function on the torus has infinite rank. For p=2, the positive quadratic series can be Wick centered in L2, and its MGF is the appropriately signed det_2; the same root-of-unity proof extends to powers of that centered Q because all determinant zeros remain on the same real ray for positive B. Determinant reference: https://doi.org/10.1098/rspa.2014.0597.

## Gaussian functional integrals are holonomic in a quadratic coupling exactly at finite rank

This classifies Gaussian quadratic deformations. Evnin's broader question about recovering holonomic equations for higher-order interacting Feynman integrals from an underlying functional integral remains open here. The determinant formula is classical. Priority for drawing this consequence in Evnin's setting has not been established.

## Exact criterion

Let B be self-adjoint trace class on a real separable Hilbert space, with nonzero eigenvalues λ_j counted with multiplicity. Let ξ_j be independent real standard Gaussian variables. For t near zero, define

Z_B(t) = E exp[−(t/2) Σ_j λ_j ξ_j²] = ∏_j(1+tλ_j)^(−1/2), with Z_B(0)=1.

The random sum converges absolutely almost surely because Σ_j |λ_j| is finite and E ξ_j²=1. For sufficiently small |t|, the Gaussian exponential with |λ_j| in the exponent is integrable. Its expectation is the finite limit of the corresponding nonnegative finite products, because Σ_j |λ_j| converges. Dominated convergence and the one-dimensional Gaussian integral give the displayed product, including if B has eigenvalues of both signs. Equivalently this is the normalized Gaussian quadratic deformation det(I+tB)^(−1/2).

The following are equivalent.

1. B has finite rank.
2. Z_B is D-finite in t.
3. The connected generating function log Z_B is D-finite in t.
4. The Taylor coefficients of log Z_B satisfy a polynomial-coefficient linear recurrence.

For finite rank, let a_1,…,a_d be the distinct nonzero eigenvalues, with multiplicities m_i, and put P(t)=∏(1+ta_i). The logarithmic derivative is
R(t)=Z_B'(t)/Z_B(t)=−(1/2)Σ_i m_i a_i/(1+ta_i).
The first-order homogeneous equation P Z_B'−P R Z_B=0 has polynomial coefficients. Since (log Z_B)'=R is rational and integration preserves D-finiteness, the connected function is D-finite too. In fact d is the minimum possible degree of the leading polynomial of an annihilator of Z_B, regardless of order. Each of the d points −1/a_i is a genuine singularity because the local form is (1+t a_i)^(−m_i/2) times a nonzero analytic factor. Each such point must be a root of the leading coefficient of any polynomial ODE, since its solutions extend holomorphically at ordinary points. P attains the bound. Rank zero uses P=1 and Z_B=1.

For infinite rank, compactness and self-adjointness imply infinitely many distinct nonzero eigenvalues with finite multiplicity. The determinant's product converges locally uniformly as an entire function, and its zero at each −1/a_i has exactly multiplicity m_i. Nonvanishing of the other factors follows from absolute convergence of the product after discarding finitely many factors. The local singularity argument applies to the germ continued along paths avoiding this discrete set. Thus Z_B has infinitely many singularities. The derivative of log Z_B has a genuine simple pole of residue −m_i/2 at each −1/a_i. A D-finite analytic germ has only finitely many possible finite singularities, and differentiation preserves D-finiteness. This proves the assertions for both generating functions. The last equivalence is the usual D-finite / P-recursive correspondence.

Near zero, [t^n] log Z_B(t)=(-1)^n Tr(B^n)/(2n) for n≥1. This follows by summing the absolutely convergent log series for |t|·||B||<1. For the free-field mass perturbation these are the connected vacuum diagrams with n quadratic insertions, or equivalently their finite trace formula. The Taylor coefficient sequence therefore fails to be P-recursive for an infinite-rank mass perturbation. Multiplying the coefficients by n! to match the exponential-generating convention does not change that conclusion, since multiplication or division by n! preserves P-recursiveness.

## On the continuum circle

On a circle of length L, take C=(−d²/dx²+s₀)⁻¹ with s₀>0. For a real bounded multiplication operator V, the relative quadratic perturbation is B=C^(1/2)VC^(1/2). The eigenvalues of C are (s₀+(2πj/L)²)⁻¹ for j∈Z, so C^(1/2) is Hilbert–Schmidt and B is trace class. If V is nonzero on a set of positive measure, V has infinite rank by applying it to indicator functions of pairwise disjoint subsets on which it is nonzero. The range of C^(1/2) is dense and C^(1/2) is injective. If B had finite rank, V C^(1/2) would have finite rank by injectivity. Denseness and continuity would then force V itself to have finite rank. Thus every nonzero bounded real local quadratic perturbation on the continuum circle is non-D-finite in its coupling, for both Z and log Z. A finite-rank perturbation of the same infinite-dimensional field gives the positive case of the criterion.

For V=1 and s=s₀+t, direct Gaussian integration through the two real modes at each positive frequency gives
Z_N(s)/Z_N(s₀)=sqrt(s₀/s) ∏_{j=1}^N ((2πj/L)²+s₀)/((2πj/L)²+s).
The least leading-coefficient degree is exactly N+1. The NIST product for sinh gives the limit sinh(L sqrt(s₀)/2)/sinh(L sqrt(s)/2). Its nonzero-frequency poles are s=−(2πj/L)², j≥1. I separately checked the finite-cutoff logarithmic derivative identity by exact polynomial arithmetic for cutoffs 0 through 50 after choosing L=2π. The proof holds for every cutoff and every positive L.

A related exact condition holds for a normalized two-point observable. For a real source vector f in the relative Gaussian coordinates, the normalized covariance is G_f(t)=⟨f,(I+tB)⁻¹ f⟩. In the spectral decomposition it is a sum of terms ||P_a f||²/(1+ta), with a running over distinct eigenvalues, including zero if needed. The residues at nonzero a with positive weight cannot cancel. Thus G_f is D-finite exactly when f has support in finitely many nonzero eigenspaces. This shows why some single-mode correlators can obey finite equations even when the full partition function does not.

## Sources

- [Oleg Evnin, Section 5](https://arxiv.org/html/2611.34114#S5)
- [Latest verified MathResearchLab entry](https://github.com/Caleshu/math-conjectures/blob/0cc2008e7fb4acb12fcb605ed82653f2b1a386ff/Conjectures/CanHolonomicEquationsFeynman/README.md)
- [Barry Simon, Notes on infinite determinants of Hilbert space operators](https://www.sciencedirect.com/science/article/pii/0001870877900573)
- [Fredholm product formula, Section 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4309126/)
- [NIST DLMF, sinh product](https://dlmf.nist.gov/4.36.E1)
