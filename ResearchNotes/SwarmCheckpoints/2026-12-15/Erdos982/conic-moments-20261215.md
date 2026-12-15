# Matching unequal distance lists by a conic and a moment matrix

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft of 15 December 2026 for [Erdős 982](https://www.erdosproblems.com/982). This is an all-order auxiliary estimate. It uses arithmetic hypotheses on a pair of target sets. Its application to the summed pinned-distance bound is given separately.

## 1. Statement

Let \(A,B\) have \(m+1,m\) points in the real plane, \(m\ge1\). Let \(H\) be a set of pins with no three collinear. At every \(u\in H\) suppose the list of squared distances to \(B\), **with multiplicity**, is contained in the list to \(A\). Write \(g=|H|\), \(N=2m+1\).

Use a field of characteristic zero containing the coordinates, with a nonarchimedean valuation of residue characteristic \(p>m+1\). It suffices to have the valuation on a subfield containing the coordinates and then extend it algebraically as necessary. Bars denote residues. After a common translation, rotation and scaling, suppose all targets have integral coordinates for this valuation and reduce to
\[
 \bar x=(1,0)\quad(x\in A),\qquad \bar x=(0,0)\quad(x\in B).
\]
Assume
\[
 M=\min(m+1,p-m-1)\ \ge\ 2 N^{1/4}. \tag{1}
\]
Then
\[
                         g\ \le\ 25 N^{3/4}. \tag{2}
\]
The result uses no convex order. The hypotheses hold for a pair of distinct primary labels in the unprojected ramified-prime model of centroid-primes-20261215.md, with their labels translated and scaled to \(1,0\). The field can contain the square root used to restore Cartesian coordinates. It is important here that the reductions are constant on the two sets before any projection to the prime field.

## 2. A harmonic moment identity

Assign weights \(\epsilon_x=1\) on \(A\) and \(-1\) on \(B\), and set
\[
 w=\sum\epsilon_x x,\qquad (X_x,Y_x)=x-w,\qquad
 \sigma=\sum\epsilon_x(X_x^2+Y_x^2),\qquad
 R_x=X_x^2+Y_x^2-\sigma .
\]
These variables satisfy the surface equation \(F=X^2+Y^2-R-\sigma=0\). The residues of \(X\) are \(J=-m\) on \(A\) and \(K=-m-1\) on \(B\). In both cases \(\bar Y=0\) and \(\bar R=(J+K)\bar X\) since \(\bar\sigma=-JK\). The residue labels \(J,K\) are both nonzero.

Write \(z_x=(X_x,Y_x,R_x)\) and use the linear functional \(\mathcal L(P)=\sum\epsilon_x P(z_x)\). At pin \(u\), the one leftover squared distance is the difference of the two sums, namely \(|u-w|^2+\sigma\). Relative to this value each squared distance is
\[
             (-2(u-w),1)\cdot z_x .
\]
Consequently, for \(j\ge1\), the homogeneous polynomial
\[
              P_j(s)=\mathcal L((s\cdot z)^j)
\]
vanishes on the \(g\) corresponding projective points \(s=(-2(u-w),1)\). Also \(P_1=0\) identically. Each leftover value is obtained from at least one target \(x\in A\). Its equation \(s\cdot z_x=0\) is a genuine line since \(\bar X_x=J\ne0\), so
\[
                              g\le 2m+2=N+1. \tag{3}
\]

Assume \(g\ge5\). The quadratic \(P_2\) is nonzero since the coefficient of \(s_1^2\) has residue \(-JK\). It is nonsingular, as a union of two lines over an algebraic closure cannot contain five of the pins. By Bézout, \(P_2\) divides \(P_j\) whenever \(2j<g\), including the zero polynomial. This also follows by parametrising the nonsingular projective conic and restricting a form of degree \(j\) to a binary form of degree \(2j\).

Let \(Q\) be the bilinear form on target linear functions \(f,h\) given by \(\mathcal L(fh)\), scaled by any nonzero constant. Thus its matrix, before scaling, represents \(P_2\). Write \(\mathcal D=\sum Q_{ij}\partial_i\partial_j\) in the target variables. For \(D=\lfloor(g-1)/2\rfloor\) the divisibility implies
\[
 \boxed{\quad \mathcal L(H)=H(0)\quad
          (\deg H\le D,\ \mathcal D H=0).\quad} \tag{4}
\]
Indeed apply \(H_j(\partial_s)\) to \(P_j(s)\) at zero for each positive homogeneous component. The value is \(j!\mathcal L(H_j)\), and multiplication by \(P_2\) is adjoint to its quadratic differential operator. The constant component uses \(\sum\epsilon_x=1\). This reasoning is in characteristic zero.

## 3. Integral coordinates for moments

Here it is crucial to control moments **even if the new individual coordinates are not integral**. We may work in an algebraic closure with an extended valuation. First diagonalise the \(X,Y\) block of \(Q\) by a rotation reducing to the identity. Its reduction already has diagonal entries \(-JK,0\) before any scaling and distinct roots. To see this explicitly, take the eigenvalue reducing to \(-JK\), use the second row to find its eigenvector with first coordinate 1 and second coordinate of positive valuation, and divide by the square root of its squared length reducing to 1. Complete it by its perpendicular. Continue to call the coordinates \(X,Y\). The surface equation is unchanged.

Normalise \(Q(X,X)=1\), write \(a=Q(X,R)\), and put \(Z=R-aX\). Then \(\bar a=J+K\), \(X\) is orthogonal to \(Y,Z\), and the form on their span has every entry of positive valuation. This binary form is nonsingular since \(Q\) is nonsingular. Choose null linear coordinates \(U,V\) on the span with \(Q(U,V)=1\). Rescale them inversely so the maximum absolute value of the coefficients of \(U\) in \(Y,Z\) is 1. At least one of \(Y,Z\) has a unit coefficient of \(U\). Its coefficient of \(V\) has positive valuation by its small self-pairing, and the other coefficient of \(V\) has positive valuation by the small cross-pairing. In these coordinates
\[
 \mathcal D=\partial_X^2+2\partial_U\partial_V,\qquad
 \bar F=(X-J)(X-K)+c U^2+bU \tag{5}
\]
for some residue constants \(b,c\). This way of choosing the null pair also covers a singular \(X,Y\) block.

For every polynomial \(P\) of degree at most \(D\) with integral coefficients in \(X,U,V\), write
\[
              P=H+F R_0,\qquad \mathcal D H=0,\qquad
              \deg R_0\le D-2 .
\]
This decomposition exists with integral coefficients and is unique. Indeed \(R_0\mapsto\mathcal D(FR_0)\) preserves the space of degree at most \(D-2\). Modulo the valuation ideal use the monomial basis \(X^i U^j V^k\), ordered by increasing \(k\) and then increasing \(i\). A term from \(2\partial_U\partial_V\) lowers \(k\), and \(\partial_X^2\) has diagonal coefficient \((i+2)(i+1)\) with all other terms lowering \(i\). The diagonal is invertible since (3) gives \(D\le m<p\). Thus the matrix is invertible over the valuation ring. Solve with right hand side \(\mathcal D P\).

By (4), \(\mathcal L(P)=H(0)\). The values are integral, and reduction gives exactly the corresponding functional for \(\bar F\) in (5), defined by taking the constant term of the harmonic remainder. Denote this reduced functional by \(\lambda\).

Assign charge \(j-k\) to \(X^i U^j V^k\). The differential operator preserves charge and multiplication by \(\bar F\) never decreases it. The same is true of the inverse in the preceding paragraph, since the map is invertible on every invariant subspace of charge at least a specified number. It follows that
* \(\lambda\) vanishes on positive charges,
* on charge zero, \(\lambda\) agrees with the functional for the simpler surface \(F_0=(X-J)(X-K)\), by passing to the quotient by strictly positive charge.

For \(F_0\) the decomposition preserves charge exactly. Write \(\lambda_0\) for that functional and set \(w_J=(X-K)/(J-K)\), \(w_K=1-w_J\).

## 4. The diagonal moments

Define, for \(2r+1\le D\),
\[
 h_r=\lambda_0(w_J U^r V^r),\qquad
 k_r=\lambda_0(w_K U^r V^r).
\]
For \(F_0\), any power of \(X\) can be replaced by its interpolation at \(J,K\) using \(w_J,w_K\). Take a formal harmonic exponential
\[
                 \exp(t(X+U-V/2))
\]
through degree \(D\). Each homogeneous coefficient is harmonic, so its functional is the constant term. Keeping only charge zero and then interpolating gives
\[
 e^{Jt}\sum h_r\,\frac{(-t^2/2)^r}{(r!)^2}
   +e^{Kt}\sum k_r\,\frac{(-t^2/2)^r}{(r!)^2}=1 .
\]
This equality and the one with \(t\) replaced by \(-t\) are used only through degree \(2r+1\le D\) to determine the terms through \(2r\) in the two sums. The interpolation needed for the top pure term \(U^r V^r\) is then within degree \(D\). Solving the two equations and using \(J-K=1,\ K=-m-1\) yields
\[
 h_r=(-2)^r(r!)^2 [t^{2r}]\frac{\sinh((m+1)t)}{\sinh t}. \tag{6}
\]
These coefficients can first be taken over the rationals. The quotient is a finite sum of exponentials for integer \(m+1\), and the needed factorials are units.

## 5. A rank upper bound

Put \(L=\lfloor(g-3)/12\rfloor\), so \(6L+1\le D\). For \(-L\le d\le L,\ 0\le i\le L\), form the monomials \(U^{i+d_+} V^{i+(-d)_+}\) of charge \(d\) for the rows, and those of charge \(-d\) for the columns. Take the matrix of \(\mathcal L(w_J\cdot \text{row}\cdot\text{column})\), lifting \(w_J\) with coefficients in the valuation ring. Its rank in characteristic zero is at most the number \(N\) of atoms. All entries are integral by §3, hence the reduced rank is also at most \(N\). In increasing order of \(d\) it is block upper triangular, with the diagonal blocks
\[
 H_{|d|}=(h_{|d|+i+j})_{0\le i,j\le L}.
\]
Choosing a maximal nonzero minor in each diagonal block gives
\[
             r_0+2\sum_{d=1}^L r_d\le N,\qquad r_d=\operatorname{rank}H_d . \tag{7}
\]
Deleting the first \(d\) rows of \(H_0\) leaves a submatrix of \(H_d\), so \(r_d\ge r_0-d\). Consequently \(r_0^2\le N\). Multiplying \(h_r\) by \((-2)^{-r}\) does not affect these ranks, and we use the resulting sequence \(s_r\) below.

## 6. A recurrence cannot persist

We record the calculation for the sequence
\[
     s_j=(j!)^2[t^{2j}]f(t),\quad
     f(t)=\sinh(Bt)/\sinh t,\qquad B=m+1 .
\]
Suppose \(0\le a,e\le L\) and \(c_0,\ldots,c_e\) in the residue field with \(c_e\ne0\) satisfy
\[
                \sum_{i=0}^e c_i s_{k+i}=0
                \qquad(a\le k\le L).
\]
Then the following two inequalities cannot both hold:
\[
         4e+1<M,\qquad (6e+4)(2e+2a+1)\le 2L . \tag{8}
\]

To prove this use \(\Theta=(\partial_t^2+t^{-1}\partial_t)/4\), so \(\Theta t^{2j}=j^2 t^{2j-2}\). For a polynomial \(R\) of degree below \(2a\), zero if \(a=0\), the series
\[
   \sum_{i=0}^e c_i\Theta^i f(t)-R(t)
\]
then vanishes through degree \(2L\). Only coefficients through degree \(2L+2e\le4L<p\) of \(f\) are needed. Multiply by \(t^{2e}(\sinh t)^{2e+1}\). The result is an exponential polynomial with polynomial coefficients of degree at most \(2e+2a\) and frequencies in
\[
       \{B+2j,-B+2j:-e\le j\le e\}
       \ \cup\ \{-(2e+1),-(2e-1),\ldots,2e+1\}.
\]
Indeed differentiating the exponential quotient up to \(2e\) times and clearing the common power of \(\sinh t\) leaves products of \(2e\) factors from \(\sinh t,\cosh t\) alongside \(e^{\pm Bt}\). The powers of \(t^{-1}\) are cleared by \(t^{2e}\). This computation can equivalently be done with a formal variable \(z=e^t\) and derivative \(\partial_t+z\partial_z\) on Laurent rational functions. No exponential in characteristic \(p\) beyond the indicated truncated degrees is used.

The first inequality in (8) separates all these frequencies modulo \(p\). There are at most \(6e+4\). The second inequality makes the total number of scalar coefficients at most \(2L<p\). Vanishing through degree \(2L\) therefore forces every polynomial coefficient to be zero, by the confluent Vandermonde determinant. Explicitly the jets on \(t^k e^{\alpha t}\) are the derivatives of the monomials in \(\alpha\), up to unit factorials. Interpolation at the distinct \(\alpha\) with the specified multiplicities is invertible by the Chinese remainder theorem.

But the coefficient at frequency \(B+2e\) is nonzero. In the Laurent expansion as \(z\) tends to infinity, \(f=(z^B-z^{-B})/(z-z^{-1})\) starts with \(z^{B-1}\). The highest frequency in the multiplied expression thus has coefficient
\[
       2^{-(2e+1)}t^{2e}
       \sum_{i=0}^e c_i\,\left[
       \frac{(\partial_t+B-1)^2+t^{-1}(\partial_t+B-1)}4\right]^i 1 .
\]
If \(e=0\) this is nonzero. If \(e\ge1\), the lowest Laurent power inside the sum is \(t^{1-2e}\) with coefficient
\[
       c_e (B-1)4^{-e}\prod_{j=1}^{e-1}(2j-1)^2 ,
\]
nonzero by (8) and \(2e<p\). This contradiction proves the assertion.

## 7. From the ranks to (2)

Put \(q=N^{1/4}\). If \(L\ge2q^3\), then (3) gives \(q>24\). By §5, \(r_0\le q^2\). Take a nonzero dependence among the first \(r_0+1\) columns of \(H_0\) with the normalised entries \(s_j\). Write its first and last nonzero indices as \(a,b\). It gives a recurrence at positions \(0,\ldots,L\) with initial index \(a\) and \(b\le q^2\).

By averaging (7) over \(|d|\le L-\lfloor q^2\rfloor\), some nonnegative \(d\) there has
\[
      r_d\le \frac{N}{2(L-\lfloor q^2\rfloor)+1}
          \le \frac{q}{4-2/q}<0.26q .
\]
A dependence among the first \(r_d+1\) columns gives \(y_k=\sum_{i=0}^e c_i s_{k+i}=0\) for \(d\le k\le d+L\), with \(c_e\ne0\) and \(e\le r_d\). It holds throughout \(a\le k\le L\). Indeed, if \(d>a\), apply the initial recurrence to each summand of \(y_k\) to propagate backwards from \(d-1\) down to \(a\). The initial recurrence is needed at positions \(k-a+i\) between \(0\) and \(d-1+e\le L\), and its coefficient at \(a\) is invertible. The forward terms used are within the given zero interval or have already been obtained.

Now \(4e+1<2q\le M\). Also
\[
 (6e+4)(2e+2a+1)\le(1.56q+4)(0.52q+2q^2+1)<4q^3\le 2L
\]
for \(q>24\). This contradicts §6. We conclude \(L<2q^3\), whence \(g<24q^3+15\). For \(q\ge 24\) this implies (2), and for \(q<24\) the bound (3) suffices. The cases \(g<5\) are immediate. \(\square\)

## Scope and checks

An independent elementary restriction at two pins that separate in the first coordinate is in prime-range-20261215.md. The proof here uses neither that restriction nor a finite enumeration. A useful check is to calculate the harmonic remainder directly on surfaces (5), compare its moments to (6), and test the recurrence and rank estimates over small prime fields. These checks are recorded in check_conic_moments.py. The main limitations are the constant primary reductions and the exceptional residues in (1). There is no claim about arbitrary matching problems for unrestricted real targets.
