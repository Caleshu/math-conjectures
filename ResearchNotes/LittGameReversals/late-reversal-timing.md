# Quantitative timing of the last reversal in Litt's game

**Scope (December 21, 2026).** This AI-assisted addendum refines the late-reversal phenomenon in §14 of [Vaios Laschos, arXiv:2612.29309v2](https://arxiv.org/html/2612.29309v2#S14). The author supplied the word pair, generating-function identities and the original qualitative results. We derive a quantitative asymptotic for this particular pair. No claim of first resolution of Laschos's original question, human peer review, or formal verification.

## Theorem

Let Alice count overlapping occurrences of HTTTTH and Bob of TTHHTT in the same sequence of independent coin tosses, with head probability \(h\). Define \(d_n(h)=\Pr(B>A)-\Pr(A>B)\), and count a change of leader after discarding zeros of \(d_n\); its index is the later nonzero term. Set
\[
h_* = 1-1/\sqrt2,\qquad \delta=h-h_*.
\]
For all sufficiently small positive \(\delta\), a last reversal exists, and its index satisfies
\[
N_{\rm last}(h)=\frac{\sqrt2-1}{8\delta}+O(1)\qquad(\delta\downarrow0).
\]
Thus if the excess head probability over the critical bias is halved, the last reversal takes approximately twice as many tosses. The estimate is asymptotic, not a specified finite error bound.

## Proof

Write \(t=1-h\), \(p=h^2t^4\) and use the weighted overlap conventions of Laschos. Directly inspecting the proper borders gives the difference of the two self-overlap polynomials
\[
b_0(z,h)=a(z,h)-b(z,h)
   =-h^2t^2 z^4+ht^3(t-h)z^5.
\]
In particular,
\[
b_0(1,h)=ht^2(1-4h+2h^2),\quad
b_0(1,h_*+\delta)=-v\delta+O(\delta^2),\quad
\partial_z b_0(1,h_*)=u,
\]
where \(v=\sqrt2\,h_*>0\) and \(u=h_*^2/2>0\). The polynomials \(a,b\) are unequal throughout a small closed interval \(I\) about \(h_*\), since their fourth-degree coefficients differ.

**A common analytic domain.** Put \(L=1-z,S=pz^6,R=1+a+b-u_c-v_c,G=1+a+b+2ab-2u_cv_c\), where \(u_c,v_c\) are the cross-overlap polynomials. In the notation of Laschos, define
\[
Q_+=L(2G-1+b_0^2)+4SR,\quad Q=\sqrt{1-z}\sqrt{Q_+},\quad C_0=LG+2SR.
\]
Here the square roots are normalized by their values at zero. The unnormalized lead generating function, from the ordering identity and (14.1), is
\[
F(z,h)=\sum_{n\ge0}d_n(h)z^n=\frac{2SRb_0}{Q(C_0+Q)}.
\]
The source's Lemmas 31–33 show that \(Q_+\) has no zeros on the closed unit disk, and that \(Q_+(1)=4pR(1)>0\). The source also proves the absence of zeros of \(C_0+Q\) there (including \(z=1\); see the argument preceding (14.4)). For clarity, away from 1 the strict inequality of Lemma 32 gives \(|UV|^{1/2}+|Z|^{1/2}<1\). In its notation \(C_0/D=1+UV-Z\) has positive real part, and \(Q/D\) has positive real part by factoring its square into \(1-(\sqrt{UV}+\sqrt Z)^2\) and \(1-(\sqrt{UV}-\sqrt Z)^2\). Each factor has positive real part, so the branch fixed at zero is their product of principal square roots. At 1, \(C_0(1)=2pR(1)>0\).

All polynomial coefficients vary continuously with \(h\). At \(h_*\), compactness and continuity give a radius \(r>1\) such that \(Q_+\) is nonzero on \(|z|\le r\); shrink \(I\) so the same holds for all \(h\in I\). Its holomorphic square root is jointly continuous (choose the logarithm by integrating \(Q_+' / Q_+\) from zero). On either side of a slit along the real axis from 1 to \(r\), \(Q\) extends continuously up to the slit, tending to zero at 1. The lower bound on \(|C_0+Q|\) on the closed unit disk therefore persists in a slightly larger common slit disk: first take a small fixed neighborhood of 1, where \(C_0\) stays near its nonzero value and \(Q=O(|1-z|^{1/2})\) uniformly; then use compactness on the rest of the disk, where the factor \(\sqrt{1-z}\) is analytic. Shrink \(r\) and \(I\) if needed. This proves a common dented disk about 1 on which \(F\) is analytic and bounded on compact subsets uniformly in \(h\).

**Two-term transfer.** Set \(P=a+ab-u_cv_c\), \(P'=b+ab-u_cv_c\), and \(E_A=LP+SR,E_B=LP'+SR\). The identity \(C_0^2-Q^2=4E_AE_B\) rationalizes \(F\) near 1 as
\[
F(z,h)=T(z,h)+(1-z)^{-1/2} b_0(z,h) C(z,h),\quad
C=\frac{SR C_0}{2E_AE_B\sqrt{Q_+}},\qquad
T=-\frac{SRb_0}{2E_AE_B}.
\]
The factors \(E_A,E_B\) are nonzero on a fixed neighborhood of 1 since both equal \(pR(1)>0\) there. In particular \(T,C\) are holomorphic there with uniform derivative bounds, and \(C(1,h)=1/(2\sqrt{pR(1)})>0\). If \(f=b_0C\), its Taylor expansion at 1 gives, after subtracting the degree-one Taylor polynomial of \(T\),
\[
F = f(1,h)(1-z)^{-1/2} - f_z(1,h)(1-z)^{1/2} + O(|1-z|^{3/2})
\]
with a uniform bound (the subtracted polynomial has no coefficients beyond degree one). This is an expansion on the common dented disk just established. Singularity transfer gives a uniform \(O(n^{-5/2})\) error: the coefficient contour may be taken the same for every \(h\), with a circle of radius \(1/n\) around 1 and rays from 1 at fixed angles \(\pm\phi\), \(0<\phi<\pi/2\), out to a fixed larger circle. On the rays, the bound on the remainder times \(|z|^{-n-1}\) integrates to \(O(\int_{1/n}^\epsilon x^{3/2}e^{-c n x}\,dx)\); the small circle contributes \(O(n^{-5/2})\) and the outer part is exponentially small. All bounds are uniform by the common domain and Taylor estimates above.

The coefficients of \((1-z)^{-1/2}\) are \(n^{-1/2}/\sqrt{\pi}\,(1-1/(8n)+O(n^{-2}))\); those of \((1-z)^{1/2}\) are \(-n^{-3/2}/(2\sqrt\pi)+O(n^{-5/2})\). Consequently
\[
n^{3/2}d_n(h)=\frac{1}{\sqrt\pi}\left(nf(1,h)-\frac18f(1,h)+\frac12 f_z(1,h)+O(n^{-1})\right).
\]
Let \(C_*=C(1,h_*)>0\). Because \(b_0(1,h_*)=0\), we obtain uniformly as \(\delta\downarrow0\) and \(n\to\infty\)
\[
\frac{\sqrt\pi\,n^{3/2}}{C_*}d_n(h_*+\delta)
= -v n\delta + u/2 + O(n\delta^2+\delta+1/n).
\]

**Final, not just some, reversal.** Write \(c=u/(2v)=(\sqrt2-1)/8\). For \(c/(2\delta)\le n\le 2c/\delta\), the error is bounded by a constant times \(\delta\). Choose a fixed \(K\) larger than that constant divided by \(v\), plus two. Then for sufficiently small \(\delta>0\), the sign at \(\lfloor c/\delta-K\rfloor\) is positive, and every sign from \(\lceil c/\delta+K\rceil\) through \(2c/\delta\) is negative. Beyond \(2c/\delta\), the main term is at most \(-vn\delta/2\) and the uniform error is \(O(\delta\,n\delta)\), which it dominates for small \(\delta\). Hence at least one reversal occurs between the witnesses, and no later reversal is possible beyond them. This establishes the stated \(O(1)\) bound, without assuming exactly two reversals at each bias. \(\square\)

## Exact illustration

At \(h=293/1000\), the leading-order prediction is approximately 485 tosses. The [integer prefix-automaton checker](check-late-reversal.js) verifies that through 500 tosses there are exactly two changes of leader, from Alice to Bob at 50 and back from Bob to Alice at 469 (zeros before the first nonzero term are ignored). This finite check does not establish there are no further changes after 500 for this particular bias; the theorem is an asymptotic result for sufficiently small positive excess bias.
