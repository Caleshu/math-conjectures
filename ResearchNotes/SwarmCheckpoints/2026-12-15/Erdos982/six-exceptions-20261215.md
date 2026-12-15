# Six exceptional distance identities suffice for a contradiction with a seventh

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft, 15 December 2026. This supersedes the entire sample reconstruction and Bézout step of audit-20261215.md, §1. It also shortens the comparison at the end of free_targets.md. It does not settle the finite range of Erdős #982.

## 1. Setup

Let \(S,T\) be irreducible complex varieties defined over the reals with Zariski dense smooth real loci. Write \(F=\mathbb C(S), K=\mathbb C(T), R=F\otimes_{\mathbb C}K\) and let \(*\) be the real-model conjugation on these rings. Complex motion coordinates are pairs \(x+iy,x-iy\). Suppose that for \(i=1,\dots,m\) we have
\[
 a_i,b_i=a_i^*\in F,\qquad u_i,v_i=u_i^*\in K,\qquad w,w^*\in R,\qquad
 (w-a_i)(w^*-b_i)=(u_i-a_i)(v_i-b_i).                         \tag{1}
\]
The first pair at each index is algebraically independent over \(\mathbb C\), and so is the second. The \(a_i\)'s are pairwise distinct as functions. There is a single \(w\) for the entire system. These are exactly the conditions on the dominant sublist in the moving distance argument after recovering the shared target from three noncollinear pins. The only denominator in that recovery is from \(F\).

Call an index exceptional if in the quotient \(R/(u_i-a_i,v_i-b_i)\) the two left factors of (1) are **not both zero elements**. The other indices are called ordinary. We prove the following alternatives.

1. Every index is exceptional and \(m\le6\).
2. Every index is ordinary. For some index there is a \(t\)-independent unit multiplier as in (5), giving a rigid motion for each pin tuple. Otherwise, if \(m\ge2\), two pins in the tuple differ by a nonzero constant translation.

The first case yields a uniform rank bound without any degree estimate or infinitesimal deformation. In the second case the two listed obstructions in the polygon application are handled just as in free_targets.md, §7, by the rich-motion and repeated-vector estimates.

## 2. The rank bound

Recall from tensor-separation-20261215.md, §§2–3 that the quotient at index \(i\) is \(F\otimes_{\mathbb C(a_i,b_i)}K\), identifying the named pair with \(u_i,v_i\). It is a finite product of domains. Conjugation descends to the quotient and exchanges the two left factors of (1). Hence for each exceptional \(i\), there is a field evaluation \(\rho_i:R\to\Omega\) with
\[
 \rho_i(a_i)=u_i,\quad \rho_i(b_i)=v_i,\quad
 \rho_i(w)=u_i,\qquad z_i:=\rho_i(w^*)\ne v_i .                  \tag{2}
\]
Indeed choose a domain factor on which \(w^*-b_i\ne0\), and embed its fraction field in a sufficiently large common algebraically closed extension \(\Omega\) of \(K\). Every \(\rho_i\) fixes \(K\) and is injective on \(F\) as a field map. These evaluations need not preserve the real structure.

Take two \(\mathbb C\)-derivations \(D_1,D_2\) of \(K\) such that \(Du_j,Dv_j\) are independent for every \(j\), with \(Df=(D_1f,D_2f)\) a row. They exist by generic linear combination of the coordinate derivations of a transcendence basis. Each nonvanishing determinant condition is attainable because \(u_j,v_j\) can be included in a transcendence basis, and the list is finite. Extend both derivations to \(R\) killing \(F\). For each \(j\) write \(d_j\in K^{2\times1}\) for the unique column satisfying
\[
 (Du_j)d_j=1,\qquad (Dv_j)d_j=0.
\]
Differentiate **before** applying any evaluation. Differentiating (1) for \(i\) and evaluating at (2) gives \(\rho_i(Dw)=0\), since \(z_i-v_i\ne0\). Put \(h_i=\rho_i(Dw^*)\).

At \(j\ne i\), set \(a=\rho_i(a_j), b=\rho_i(b_j)\). Use (1) at \(j\), then its derivative contracted with \(d_j\), to get
\[
 (u_i-a)(z_i-b)=(u_j-a)(v_j-b),\qquad
 (u_i-a)h_i d_j=v_j-b .
\]
Since \(a_j\ne a_i\) in \(F\), injectivity on \(F\) implies \(u_i-a\ne0\). Substitution and cancellation give
\[
 z_i-v_j-(u_j-u_i) h_i d_j=0 \qquad(i\ne j).                   \tag{3}
\]
No difference \(u_j-u_i\) was divided out. For \(j=i\), the left side is \(z_i-v_i\ne0\).

Restrict the rows and columns to exceptional indices. The resulting nonsingular diagonal matrix has a factorisation with inner dimension six,
\[
 \bigl(z_i-v_j-(u_j-u_i) h_i d_j\bigr)_{ij}
 =
 \begin{pmatrix}\cdots\\ z_i & -1 & u_i h_i & -h_i\\ \cdots\end{pmatrix}
 \begin{pmatrix}\cdots & 1 &\cdots\\ \cdots &v_j&\cdots\\
                 \cdots & d_j &\cdots\\ \cdots &u_j d_j&\cdots\end{pmatrix}.
                                                                    \tag{4}
\]
The last two blocks in each factor have size two. Thus there are at most six exceptional indices.

## 3. An ordinary index excludes all exceptional ones

For an ordinary index, the two factors on the left of (1) both vanish in the quotient identifying \(a_i=u_i,\ b_i=v_i\). By tensor-separation-20261215.md, §§3–5, this implies
\[
 w=a_i+A_i(s)B_i(t)(r_i-c_i),\qquad
 (r_i,c_i)=(u_i,a_i)\ \text{or}\ (v_i,b_i),\qquad
 A_i A_i^*=B_i B_i^*=1.                                         \tag{5}
\]
Only the vanishing in the quotient is needed there. In particular no deformation is required. The proof matches any one branch of \(a_i=u_i\) with any one of \(b_i=v_i\), uses a mixed derivative of (1) to forbid assigning both branches to one factor, and separates a unit of a field tensor product.

Suppose (2) also holds at an exceptional index \(k\). Applying \(\rho_k\) to the \(t\)-derivatives of (5) at the ordinary index \(i\) gives, since \(\rho_k(Dw)=0\),
\[
 Dr_i+(r_i-\rho_k(c_i))\, DB_i/B_i=0 .
\]
Here the derivations can and will be taken real, by using coordinate derivations of a transcendence basis of the real function field of \(T\) and generic real linear combinations. The determinant conditions still hold by the Zariski density of real coefficient vectors. If \(DB_i=0\) this gives \(Dr_i=0\), impossible. Otherwise \(Dr_i\) is proportional to \(DB_i/B_i\), a relation of dependence whose two rows have entries in \(K\). Their determinant therefore vanishes in \(K\). Since \((DB_i/B_i)^*=-DB_i/B_i\), conjugation **in \(K\)** proves \(Dr_i^*\) is also proportional to that same nonzero row. This contradicts the choice of \(D\). No conjugation of the field evaluations in (2) is used.

## 4. Comparing two ordinary indices

If any \(B_i\) is constant, (5) gives a rotation or reflection for fixed \(s\), after absorbing this constant in \(A_i\). This formula extends to the actual pin blocks where \(w\) is defined by the recovery from three pins. To see this, compute the multiplier by subtracting (5) at two fixed generic target samples and dividing by their distinct \(r_i\)-values. This is regular in \(s\) wherever the recovery is regular. The unit identity and (5) thus extend there. On an actual matched pair the motion takes the first target to the distinct second target and fixes the indicated pin.

Otherwise let \(E\subseteq K\) be the span of 1 and the coefficients of \(w\) on the \(T\) side, equivalently the span of 1 and its generic specialisations in \(s\). For each index,
\[
 E=\langle 1,B_i,B_i r_i\rangle_{\mathbb C},\qquad \dim E=3.
\]
Indeed \(A_i,A_i c_i\) are independent. A dependence among the displayed generators would make both \(r_i\) and \(r_i^*\) rational in \(B_i\), contrary to their independence. If two nonproportional nonconstant unit functions \(B_i,B_j\) occur, then \(1,B_i,B_j\) are independent. An affine nonconstant function \(\alpha+\beta B_i\) of unit norm can only have \(\alpha=0\), by expanding its norm and using that \(B_i\) is nonconstant. Write \(B_i r_i=\lambda+\mu B_i+\nu B_j\), with \(\nu\ne0\), and interchange \(i,j\) for the analogous identity. In the basis \(1,B_i,B_j\), the \(B_i\)-coefficient of \(w\) is \(A_i(\mu-c_i)\) from the first identity and \(A_j\nu'\) from the second. The latter has constant norm squared and the former does not, by independence of \(c_i,c_i^*\). Thus the two \(B\)'s must be proportional.

Use \(B_i=B_j=B\) by rescaling. Write \(B r_j=\lambda B r_i+\mu B+\nu\), with \(\lambda\ne0\). Comparing coefficients in (5) gives
\[
 A_i=\lambda A_j,\qquad c_j=\lambda c_i+\mu,\qquad a_i=a_j+\nu A_j .
\]
In particular \((a_i-a_j)(b_i-b_j)=|\nu|^2\). If the orientations in (5) differ, then \(a_j=\lambda' b_i+\mu'\) for \(\lambda'\ne0\), impossible because the coefficient of \(a_i^2\) in that product is \(-\overline{\lambda'}\) and \(a_i,b_i\) are independent. If they agree, \(a_j=\lambda' a_i+\mu'\), forcing \(\lambda'=1\) by the coefficient of \(a_i b_i\). The resulting constant shift is nonzero by distinctness. This proves the alternatives.

## 5. Use in the sparse-target proof

Seven dominant pin and first-target indices suffice in the first product argument. If the first targets are dominant and the pins are arbitrary nonlinear images, take eleven indices. With fewer than seven dominant pins there are at least five nondominant ones, so use moving-centres-20261215.md, §§2–3 and the rank-one conclusion there as in its §4. Otherwise use the seven dominant indices directly. The original larger constants can be retained unchanged. For a separate mixed case, ten curved first targets are treated by ten-centres-20261215.md. The bound here concerns the length of a recovered product identity and imposes no reduction on arbitrary small polygons without such identities.
