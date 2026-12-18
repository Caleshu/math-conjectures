# Cartesian products preserve actual-degree ultra-log-concavity

## Scope and prior work

For a nonnegative polynomial of degree \(d\), actual-degree ultra-log-concavity (ULC) means that the coefficients divided by \(\binom{d}{i}\) form a log-concave sequence without internal zeros. The actual degree can be much smaller than the dimension of a lattice polytope.

[Liu, Theorem 2.2(iii)](https://arxiv.org/html/2610.06338v3#S2) records preservation for **dimension** order and notes that this does not give the actual-degree conclusion. We give a Hessian proof of the stronger actual-degree statement. The application to direct sums is partial progress on [Zeng et al., §8.3(4)](https://hexagonmath.org/pdf/2612.00312v2#page=16), not a resolution for all positroids. The proof uses an AI-assisted derivation and a separate algebraic check.

## Theorem

Let \(P,Q\) be lattice polytopes of dimensions \(a,b\), with Ehrhart numerators \(\sum_{i=0}^D f_i z^i,\ \sum_{j=0}^E g_j z^j\), respectively. If both are ULC in their actual degrees, then so is \(h^*_{P\times Q}\), whose degree is \(F=\min(a+E,b+D)\).

### The coefficient transform

By multiplicativity of lattice-point counts, the product numerator has coefficients
\[
c_k=\sum_{i,j}f_i g_j\binom{a-i+j}{k-i}\binom{b-j+i}{k-j}.
\tag{1}
\]
Here out-of-range binomial coefficients are zero. For the term \((i,j)\), shift the count index \(n\) to \(m=n-i\) and extract \([u^b]\) in the second binomial. Multiplying the resulting series by \((1-z)^{a+b+1}\) and rescaling \(u=(1-z)v\) gives
\[
z^i[v^b]\frac{(1+(1-z)v)^{b+i-j}}{(1-zv)^{a+1}}.
\]
Expand \(1+(1-z)v=(1-zv)+v\) and use the binomial series to obtain (1). In particular, the summand vanishes above both \(a+j\) and \(b+i\), and \(i=D,j=E\) gives a positive contribution at \(F\).

### A Lorentzian lift

Swap factors if necessary so that \(s=a-D\ge b-E=t\), giving \(F=b+D\). For \(F\le1\) the conclusion is immediate. For \(F\ge2\) consider the homogeneous polynomial
\[
S(x,y,w,v)=\sum_{k+\ell+i+j=F}\binom Di\binom Ej
 \binom{F-i-j}{k}\binom{s+i+j}{a-k}x^ky^\ell w^iv^j,
\]
summing nonnegative exponents. Its support is exactly the integer vectors of sum \(F\) with coordinate caps \((a,b,D,E)\). This follows from the binomial ranges and \(F+s=a+b\). Such a support is M-convex: from a vector with an excess in one coordinate, transfer one unit to any coordinate with a deficit relative to the second vector; the reverse transfer works for the second vector.

For a nonzero derivative indexed by \((K,L,I,J)\) of total order \(F-2\), set \(U=a-K,V=b-L,C=D-I,B=E-J\), \(r=U+V=s+I+J+2\), \(R=C+B\), and \(h=K+L+2\). Thus \(R=h-t\le h\). Write \(p=(U,V)^T,q=(C,B)^T\). The Hessian, up to a positive scalar, is
\[
\begin{pmatrix}
\frac{h(h-1)}{r(r-1)}(pp^T-\operatorname{diag}p)&\frac{h-1}{r}pq^T\\
\frac{h-1}{r}qp^T&qq^T-\operatorname{diag}q
\end{pmatrix}.
\tag{2}
\]
Indeed, multiplying a coefficient of \(S\) by its four exponent factorials gives \((D)_i(E)_j(k+\ell)!\binom{s+i+j}{a-k}\), where \((D)_i\) is a falling factorial. At an entry of the Hessian the two added derivative indices distribute over the two blocks. Divide by \((D)_I(E)_J(h-2)!\binom{r}{U}\): two additions in the first block leave top \(r-2\) in the last binomial; one addition in each block leaves top \(r-1\); two in the second leave top \(r\). The corresponding binomial ratios, multiplied by the falling-factorial and ordinary-factorial ratios, are exactly (2).

For input vectors \(X,Y\in\mathbb R^2\), put \(\mu=p^TX/r\), and if \(R>0\), \(\nu=q^TY/R\). Weighted Cauchy–Schwarz bounds the form in (2) above by
\[
h(h-1)\mu^2+2(h-1)R\mu\nu+R(R-1)\nu^2.
\]
This two-dimensional form has determinant \((h-1)R(R-h)\le0\), so its pullback has at most one positive direction, and the same holds for (2). If \(R=0\), just use the first block and the same bound in \(\mu\). The Hessian criterion in [Brändén–Huh, *Lorentzian polynomials*](https://www.math.ias.edu/~junehuh/Lorentzian.pdf) now applies.

### Reweighting and specializing

Multiply the coefficient of \(w^iv^j\) by \(f_{D-i}/\binom Di\) and \(g_j/\binom Ej\), respectively. Each sequence of multipliers is positive and log-concave. For clarity, in a quadratic derivative with initial \(w\)-index \(I\), reweighting by a sequence \(\alpha\) first scales the whole Hessian by \(\alpha_I\), then applies diagonal congruence scaling its \(w\)-coordinate by \(\alpha_{I+1}/\alpha_I\). The only remaining change is a nonpositive correction to the \(ww\) entry, by log-concavity. If already at the support boundary, terms outside the support are zero and no unavailable ratio is needed. The same argument holds for \(v\). Hence reweighting preserves the Hessian condition and the support.

Now substitute \(w=y,v=x\), using the closure of Lorentzian polynomials under nonnegative linear substitutions (Brändén–Huh, Theorem 2.10). Relabel \(p_0=D-i,\ q_0=j,\ m=k+j\). Then the two binomial factors become \(\binom{a-p_0+q_0}{m-p_0}\) and \(\binom{b-q_0+p_0}{m-q_0}\): for the first use complementation of \(a-k\). Thus the resulting binary form is precisely \(\sum_m c_m x^m y^{F-m}\) by (1). Lorentzian binary forms have ULC coefficients in their homogeneous degree, completing the proof.

As a check, direct finite differences were compared against the binomial formula (1) in 13,392 instances with dimensions from zero through seven. The theorem follows from the argument above, not from this finite check.

## Matroid consequence

A matroid direct sum has base polytope the Cartesian product of its summands' base polytopes. Consequently a counterexample to the actual-degree ULC question for positroid base polytopes must have a connected component which is itself a counterexample.
