# The mean number of components in a nested cycle partition

**Theorem.** For a uniformly random nested cycle partition on n labeled elements, let K_n be the number of components. Then E[K_n] ~ e^(−γ/2) sqrt(n), where γ is Euler’s constant and e^(−γ/2)=0.749306001288449…. In fact K_n/sqrt(n) converges to that constant in probability and in every positive fixed moment, with a probability at most exp(−c_ε sqrt(n)) of deviating by a fixed ε>0 for all large n. This proves the asymptotic equivalent asked in [Marko Riedel’s January 2026 note, p. 3](https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf#page=3), linked from [OEIS A392471](https://oeis.org/A392471), and replaces the numerical guess 0.7719351399. The latter was an estimate, not a separate conjecture of an exact value. Here a component has cycles of different lengths, canonically nested in decreasing order, and all components form an unordered set.

## Component coefficients

The EGF of nonempty components is A(z)=∏_{j≥1}(1+z^j/j)−1. Each possible length j contributes either nothing or one labeled j-cycle, of EGF z^j/j. Therefore F(z,u)=exp(u A(z)) marks the number of components. Define B(z)=Σ_{j≥1}(log(1+z^j/j)−z^j/j). Since Σ z^j/j=−log(1−z), we have A(z)+1=exp(B(z))/(1−z). Work in the Banach algebra of absolutely summable coefficient sequences with the convolution norm. The j≥2 summands have total coefficient norm bounded by Σ_{j≥2} Σ_{ell≥2} 1/(ell j^ell)<∞. For j=1, log(1+z) itself is not absolutely summable: keep its factor separate. Thus write (1−z)(A(z)+1)=(1+z)e^(−z) exp(Σ_{j≥2}(log(1+z^j/j)−z^j/j)); the right side has absolutely summable coefficients by the exponential series. The coefficient of z^m in A(z) for m≥1 is a partial sum of these coefficients and tends to their sum at 1. Telescoping gives that sum as lim_{J→∞}(J+1)exp(−Σ_{j≤J}1/j)=e^(−γ)=C>0.

## A positive-coefficient estimate

This step applies to any power series A with nonnegative coefficients, zero constant term, and [z^m]A→C>0. Put f_n(u)=[z^n]exp(u A(z)), for fixed u>0. Then log(f_n(u))/sqrt(n)→2 sqrt(uC).

Upper bound: take r=1−sqrt(uC/n). Positivity gives f_n(u)≤r^(−n) exp(u A(r)); as r→1, (1−r)A(r)→C by coefficient convergence. Both terms in the log bound are sqrt(uCn)+o(sqrt(n)).

Lower bound: fix 0<δ<C and let all component sizes be at least m0 such that the component coefficient is at least C−δ at those sizes. Let k=floor(sqrt(u(C−δ)n)) and N'=n−(m0−1)k. The kth exponential term alone gives f_n(u)≥(u(C−δ))^k binomial(N'−1,k−1)/k!. The log binomial equals (k−1)log n−log((k−1)!)+O(1) at fixed m0,u,δ, because each numerator factor is n−O(k) and k²/n is bounded. Stirling gives log lower bound 2k+k log(u(C−δ)n/k²)+O(log n)=2 sqrt(u(C−δ)n)+o(sqrt(n)). Let δ decrease to zero.

## Mean and concentration

Set L_n(t)=log E[e^(t K_n)]/sqrt(n)=[log f_n(e^t)−log f_n(1)]/sqrt(n). Then L_n(t)→2 sqrt(C)(e^(t/2)−1). The functions L_n are convex and L_n(0)=0. Their derivatives at zero lie between the difference quotients at −h and +h for each h>0, so letting n→∞ then h→0 gives E[K_n]/sqrt(n)→sqrt(C). For upper and lower tails, apply exponential Markov with respectively a fixed small positive and negative t. The linear term in the limit is sqrt(C)t, so for each fixed ε>0 the resulting exponent is at most −c_ε sqrt(n) for all large n. As 0≤K_n≤n, the contribution of these tails to every positive fixed moment of K_n/sqrt(n) vanishes. The same generating-function estimate gives log(total/n!) ~ 2 e^(−γ/2) sqrt(n).

## Checks and scope

Independent integer counts use the distinct-cycle-size knapsack (add a j-cycle on chosen labels in (j−1)! ways) and the recurrence selecting the component containing a specified label. These matched Riedel's published first ten totals and were computed to n=44. A separate floating coefficient recurrence to n=6,000 gave E[K_n]/sqrt(n) ≈ 0.82195, 0.78647, 0.76979 at n=100, 1,000, 6,000 respectively: slow convergence makes the original estimate plausible. These checks are illustrative; the proof is not asymptotic fitting. No exact variance or CLT is claimed. A scoped search of the author page, OEIS, arXiv and current problem trackers did not surface a resolution under this name; that is not a priority claim.

## Independent replay

The following exact recurrence counts components, assemblies, and their summed component counts on labeled sets. At n=40 it gives mean approximately 5.3206894246. The first ten totals are the row sums of the table in Riedel’s note. This check is independent of the asymptotic argument.

```js
const N=40, f=[1n];
for(let n=1;n<=N;n++) f.push(f.at(-1)*BigInt(n));
const choose=(n,k)=>f[n]/(f[k]*f[n-k]);
const a=Array(N+1).fill(0n); a[0]=1n;
for(let j=1;j<=N;j++) for(let n=N;n>=j;n--)
  a[n]+=a[n-j]*choose(n,j)*f[j-1];
const A=[1n], K=[0n];
for(let n=1;n<=N;n++){
  let count=0n, marked=0n;
  for(let j=1;j<=n;j++){
    const factor=choose(n-1,j-1)*a[j];
    count+=factor*A[n-j];
    marked+=factor*(A[n-j]+K[n-j]);
  }
  A.push(count); K.push(marked);
}
const expected=[1n,2n,9n,44n,270n,2064n,17682n,171296n,1867968n,22470840n];
if(expected.some((x,i)=>A[i+1]!==x)) throw Error("published row sums");
console.log(Number(K[N])/Number(A[N]));
```
