# A finite stability inequality for the maximum and its equality cases

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof, 15 December 2026. In this note the input includes closeness to an exact model, measured by the number of differing points. No asymptotic incidence theorem is used for the inequality. The question of forcing this input for an arbitrary extremal polygon is separate.

## 1. Models and inequality

Let \(Q\) consist of \(q\ge10^5\) equally spaced rays from the origin, with exactly one point on each. The radii either are all 1, or alternate between 1 and \(s\) for \(q\) even, with
\[
 \cos(2\pi/q)<s\le1 .
\]
A similarity of any such model is allowed. Let \(P\) be a strictly convex polygon with \(n\) vertices, \(f=|Q\setminus P|\), \(g=|P\setminus Q|\), \(d=f+g\le10^{-6}q\). Thus \(n=q-f+g\). Write \(M(P)\) for the largest number of distinct positive distances seen from any of its vertices.

**Theorem.** We have
\[
 M(P)\ \ge\
 \lfloor q/2\rfloor+g
 -\frac{f^2+g(g-1)+336(f+1)g}{q/2-f}
 \ \ge\ \lfloor q/2\rfloor+g-675\,d^2/q .                         \tag{1}
\]
In particular \(M(P)\ge\lfloor n/2\rfloor\). If \(\Delta=M(P)-\lfloor n/2\rfloor\) and \(\epsilon_j=j\bmod 2\), then
\[
 (1-0.00135)d\le 2\Delta+\epsilon_q-\epsilon_n .
\]
For \(675d^2<q\), integrality sharpens this to \(d\le 2\Delta+\epsilon_q-\epsilon_n\).

## 2. Proof

Put \(\psi=2\pi/q\), \(c=\cos\psi\), and \(h_u(\alpha)=r^2+u^2-2ru\cos\alpha\) at a pin of radius \(r\). For positive angular steps through \(\pi-\psi\), consecutive distinct angles give distinct distances in increasing order. Indeed \(h_u\) increases with \(u\in[c,1]\) there, and
\[
 h_c(\alpha+\psi)-h_1(\alpha)
 =\sin\psi(2r\sin(\alpha+\psi)-\sin\psi)>0
 \qquad(\psi\le\alpha\le\pi-2\psi).
\]
Every step other than an antipode gives a reflected pair. If an antipode is present and has radius 1, it gives a further value. Therefore at least \(q/2\) model pins attain \(\lfloor q/2\rfloor\) values, and none exceeds that number. These facts also follow from equal-steps-20261215.md, §1.

Retain those high pins which belong to \(P\), numbering at least \(q/2-f\). Removing the \(f\) targets costs at most \(f+2\binom f2=f^2\) values in total at them. Indeed a lost value either had its antipode removed, or a pair of its reflected targets removed. Each possible pair can witness at most two losses by its perpendicular bisector and strict convexity.

**Cost of a new target.** For a fixed \(X\in P\setminus Q\) we count pins at which its distance coincides with any complete-model value. Set \(G=2(f+1)\psi<.01\). The retained radius-1 points have gaps at most \(G\), so the polygon contains the disk of radius \(\cos(G/2)\). An outward supporting normal at any retained unit point differs by at most \(G/2\) from the radial direction, by this inner disk. Any ray is within \(G/2\) of such a point's direction, so its intersection with the polygon is within radius \(\sec G\) by that supporting half-plane. In particular all vertices of \(P\) and \(Q\) have radii in \([\cos(G/2),\sec G]\).

At a pin of radius \(r\), write \(u\) for the radius of \(X\) and \(v\) for a model target radius. For a match with unsigned angular separations \(\alpha,\beta\) respectively,
\[
 |\cos\beta-\cos\alpha|
 =\frac{|u-v|}{v}\left|\frac{u+v}{2r}-\cos\alpha\right|\le4G^2 .
\]
Here \(\sec G-\cos(G/2)\le G^2\) for \(G<.01\), by \(1-\cos t\le t^2/2\). For two angles in \([0,\pi]\), the difference of cosines in absolute value is at least \(2(\alpha-\beta)^2/\pi^2\), by the product identity and the chord lower bound for sine. Thus \(|\alpha-\beta|<5G\).

For pins on either fixed angular side of \(X\), the offset \(e=\beta-\alpha\) lies in one translate of \(\psi\mathbb Z\). There are at most \(1+10G/\psi\le21(f+1)\) possibilities on each side. Holding \(e,r,v\) fixed, the equation
\[
 u^2-v^2=2r\big(u\cos\alpha-v\cos(\alpha+e)\big)
\]
has at most two solutions in \([0,\pi]\), unless \(u=v\) and \(e=0\). The latter would make \(X\) a model point by reflection in the pin's radial line, impossible. Each angle on the chosen side identifies at most one pin. There are two sides, at most two choices each for the pin and target radii, and at most two solutions. This gives at most \(336(f+1)\) collision pins in total.

At retained high pins the new targets contribute \(g\) additional values apiece before these collisions and the mutual coincidences of new targets. The latter cost at most \(2\binom g2\) across all pins, again by the perpendicular bisector bound. Averaging yields the first inequality of (1). For integer \(g\ge1\), \((f+1)g\le d^2\), and the term vanishes at \(g=0\). Thus the total cost is at most \(337d^2\), giving the second inequality.

## 3. Exact classification of equality in this regime

Subtraction in (1) gives \(2\Delta\ge d+\epsilon_n-\epsilon_q-1350d^2/q\). Even without assuming \(\Delta\ge0\), this excludes \(\Delta<0\) since \(\Delta\) is an integer. At \(\Delta=0\) the possibilities are exactly as follows.

* If \(n\) is odd, \(P\) is a regular \(n\)-gon.
* If \(n\) is even, \(P\) is a complete model of order \(n\), a regular \((n+1)\)-gon with any one vertex removed, or a regular \((n-1)\)-gon with a single vertex added on a ray halfway between adjacent vertex rays.

Indeed \(d\le1\), and a single change forces \(q\) odd and \(n\) even. The complete models attain the target by §2. For deletion from an odd regular polygon no paired distance disappears at any retained pin. For addition, every original pin automatically has at most \((q+1)/2\) distances. The new vertex is not the centre. Its distances to the \(q\) points are all different unless its radial line is a reflection axis of the regular polygon. At such an axis there is one fixed vertex and \((q-1)/2\) reflected pairs. Strict convexity and the presence of the centre in the interior rule out an occupied ray. For odd \(q\), the remaining axis rays are exactly the half-step rays. The addition is, as always, subject to strict convexity. More explicitly for an original circumradius 1 its radius \(u\) must obey
\[
 \cos(\pi/q)<u<\cos(\pi/q)/\cos(2\pi/q).
\]
In coordinates where the new ray has argument zero, crossing the edge between the neighbours at arguments \(\pm\pi/q\) gives the first inequality. Keeping those neighbours strictly extreme against the adjacent original edges of normal arguments \(\pm2\pi/q\) gives the second. All other original edge half-planes are weaker at that ray. Thus the listed cases are sufficient as well as necessary.

For \(d<\sqrt{q/675}\) the exact integer lower bound in (1) reads \(M(P)\ge\lfloor q/2\rfloor+g\). This also quantifies the obstruction for a bounded number of changes to a model.
