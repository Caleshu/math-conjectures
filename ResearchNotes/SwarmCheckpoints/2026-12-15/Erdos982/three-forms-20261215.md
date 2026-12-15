# The two possible fields in rational dimension three

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This follows relation-spans-20261215.md. It imposes additional necessary conditions and does not settle the unrestricted problem.

Let \(S\) be a minimal failure of the sum inequality, with no three collinear and with rational span \(L\) of its differences of dimension three. Translate by one point. All following changes of scale refer to squared distances. By the previous note the rational span of squared distances has dimension two. In particular the span of the formal tie relations equals the entire four-dimensional kernel of the inner product on \(\operatorname{Sym}^2_\mathbb Q L\).

## 1. Singular members

In a rational basis of \(L\), after scaling, the Euclidean Gram matrix is
\[
                  G=H+\lambda J
\]
for two rational symmetric \(3\)-by-\(3\) matrices and a real irrational \(\lambda\). It has real rank two and is positive semidefinite. It has no nonzero rational vector in its kernel.

The cubic \(P(t)=\det(H+tJ)\) is not identically zero. To see this, diagonalize \(G\) over the reals as \(\operatorname{diag}(a,b,0)\) with \(a,b>0\). If \(\det(G+sJ)\) vanished identically, its linear coefficient would give \(J_{33}=0\). The quadratic coefficient would then give \(aJ_{23}^2+bJ_{13}^2=0\). Hence \(J\) and \(H\) would share a kernel vector. Since both original matrices are rational, they would share a nonzero rational kernel vector, impossible.

Thus \(P(\lambda)=0\) has degree two or three over \(\mathbb Q\) in the sense that \([\mathbb Q(\lambda):\mathbb Q]\) is two or three. Its root is simple by irrationality and the degree bound. There is a positive definite member of the pencil on one side of \(G\), by continuity of the two positive eigenvalues and the sign change of the determinant. Use a rational positive definite member for \(J\), choosing a new rational basis of the pencil and normalizing \(G\) by a positive factor. This makes a rational fractional linear change of \(\lambda\) and preserves its field. The operator \(-J^{-1}H\) is self-adjoint for \(J\), so all three roots of the new pencil determinant are real. They are distinct, as the irrational conjugates have multiplicity one.

In a simultaneous real diagonalization, the two extreme singular members of the pencil can each be given a sign making them positive semidefinite, the middle one is indefinite. Thus one can write the three forms, respectively and up to scale, as
\[
                   X^2+Y^2,\qquad Y^2+Z^2,\qquad X^2-Z^2
\]
on real linear coordinates, with the first the physical squared length. Indeed the first two have different one-dimensional radicals and coincide in scale on their common nonzero axis after rescaling. Equal legs in \(L\) agree in all forms in the pencil since \(\lambda\) is irrational. Equality in any irrational member also implies equality in the physical form. This makes no assertion that the second plane projection preserves convexity.

## 2. Quadratic field

If \(F=\mathbb Q(\lambda)\) has degree two, the self-adjoint operator above splits \(L\) over \(\mathbb Q\) into a rational eigenline \(U\) for the remaining root and the complementary rational plane \(V\) for the quadratic factor. These spaces are orthogonal for both \(H\) and \(J\). On \(U\), after normalization, the physical form is \(h^2\) with \(h\in\mathbb Q\). On \(V\) it has real rank one, no rational null vector, and coefficients in \(F\). Completing a square there gives \(\rho(x+\alpha y)^2\), with \(\rho>0\) in \(F\), \(\alpha\in F\setminus\mathbb Q,\ x,y\in\mathbb Q\). In particular after similarity the points have coordinates
\[
                    (h,\sqrt{\rho}\,z),\qquad h\in\mathbb Q,\quad z\in F .
\]
Both \(h^2+\rho z^2\) and its field conjugate \(h^2+\rho' (z')^2\) are constant across any class of equal legs.

Write \(F=\mathbb Q(\sqrt D)\) with \(D>1\) a squarefree integer. With \(z=x+\sqrt D y,\ \rho=a+\sqrt D b\), a rational member on \(V\) preserving the ties is the coefficient of \(\sqrt D\),
\[
 R(x,y)=b(x^2+D y^2)+2axy,\qquad \det R=-N_{F/\mathbb Q}(\rho)\ne0.
\]
It is definite up to sign when \(\rho'<0\) and indefinite when \(\rho'>0\).

Here is a necessary parity test even for the indefinite case. Write the determinant up to rational squares as \(2^k u\) with \(u\) a 2-adic unit. Then connectedness forces \(k\) even and \(u\equiv3\bmod4\). To verify this, diagonalize the form rationally, up to a nonzero rational scale, as \(A^2+dB^2\) with \(d\) in the determinant square class. If \(v_2(d)\) is odd, a unique term has the minimum valuation in each nonzero vector. If \(v_2(d)=2l\) and \(2^{-2l}d\equiv1\bmod4\), replace \(A\) by \(A-2^l B\) as a coordinate. The new \(B^2\) coefficient has valuation \(2l+1\) and the mixed term has strictly higher valuation than the mean of the two pure terms. In both cases, for the minimum valuation of the form on the projected differences of all pairs, its parity specifies the same coordinate. Divide that coordinate by a difference of minimum valuation for the coordinate and reduce modulo 2, after translating by a common point. The resulting labels are nonconstant. The similarly normalized form on every difference reduces to the squared label difference. Tied targets therefore have the same label, contradicting connectivity. This argument also allows zero projected differences since the projected points are not all equal.

For example, in the square case \(\rho=1\) the determinant is \(-1\) and this test leaves the case open. This is a necessary condition only.

## 3. Cubic field

Now \(F=\mathbb Q(\lambda)\) is totally real of degree three. Regard \(L\) as \(F\), identifying the operator \(-J^{-1}H\) with multiplication by \(\lambda\). Indeed the irreducible cubic gives a field action and \(L\) has dimension one over that field. The form with matrix \(J\) then has the expression \(J(u,v)=\ell(uv)\) for a nonzero rational linear functional \(\ell\) on \(F\). This follows by moving any polynomial in the operator from either slot to the other and using \(\ell(w)=J(w,1)\). Also \(H(u,v)=-\ell(\lambda uv)\). The two functionals \(\ell,\ell(\lambda\,\cdot)\) are independent, since multiplication by \(\lambda-r\) for any rational \(r\) is invertible.

Let \(c\ne0\) generate the common rational kernel line of those functionals. For the physical metric the following equivalences hold for arbitrary \(u,v\in F\):
\[
         u\perp v\ \Longleftrightarrow\ uv\in c\mathbb Q,\qquad
         |u|=|v|\ \Longleftrightarrow\ u^2-v^2\in c\mathbb Q .       \tag{1}
\]
In particular every perpendicular to a given nonzero direction \(u\) in the rational span is a rational multiple of \(c/u\).

The three eigen-coordinates used in §1 are proportional to the three real embeddings of \(F\), since multiplication by \(\lambda\) has those distinct eigenvalues. Two nonzero vectors project to parallel vectors in any of the three coordinate planes if and only if their quotient is rational. Indeed two equal conjugates of an element of a separable degree-three field force that element to be rational. Therefore all three planar projections have distinct points and no three collinear.

**Restrictions within any rational plane \(W\le L\).** The physical inner products on \(W\) span both rational dimensions. Otherwise choose a rational basis \(u,v\) with \(u\perp v\) there, using a rational Gram–Schmidt subtraction. One would have \(v^2-r u^2\in c\mathbb Q\) for some rational \(r>0\), as well as \(uv\in c\mathbb Q\). Hence \((v/u)^2-s(v/u)-r=0\) for some rational \(s\), forcing \(v/u\in\mathbb Q\) by the cubic degree. This is impossible.

It follows that only one unordered pair of perpendicular rational directions can occur in \(W\), if any. Indeed the kernel on \(\operatorname{Sym}^2 W\) has dimension one and factorization is unique. In particular no equal-leg triangle has rational apex cosine. Its two legs are a basis of \(W\) and the two lengths together with a rational cosine would make the Gram matrix rational up to scale. No three distinct leg directions of the same length can belong to \(W\), since the equality for a third rational combination of two equal legs with both coefficients nonzero would also give a rational cosine.

Every subset of \(S\) in one affine rational plane thus meets the maximum bound, as each class there has at most two targets. If a base \(xy\) has two witnesses \(p,q\), then \(p,q\) lie on the same rational affine line through \((x+y)/2\) by (1), so all four points lie in such a plane. Among the four, the only additional ties can have base \(pq\). Indeed the other four chords are parallel to neither \(x-y\) nor \(p-q\), excluding any other perpendicular direction pair. A tie on \(pq\) requires the midpoints of \(pq\) and \(xy\) to coincide and gives a rhombus. These are exact restrictions on individual configurations. They do not bound the total number of ties from many different rational planes.

## 4. Scope

The field classification used the minimal-failure hypothesis via the relation-span theorem. It does not reduce arbitrary real coordinates to rational ones. A positive solution must also handle dimension two and dimensions above three, or give a separate global argument. The calculations in this note can be checked with check_three_forms.py.
