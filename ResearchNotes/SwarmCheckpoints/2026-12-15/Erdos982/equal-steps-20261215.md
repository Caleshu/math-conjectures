# A finite test using distances at equal numbers of boundary steps

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private working proof, 15 December 2026. The test uses no arithmetic hypothesis on coordinates, no given circle and no large-order qualification. It proves a sufficient condition for [Erdős 982](https://www.erdosproblems.com/982). There is no claim that every hypothetical counterexample satisfies the condition.

Write \(w_j\), \(j\in\mathbb Z/n\), for the vertices of a strictly convex polygon, in counterclockwise order. Write \(D(p)\) for the count of distinct positive distances to its vertices at \(p\). Define
\[
 M=\#\{(i,j)\in(\mathbb Z/n)^2:
       |w_i-w_j|\ne |w_i-w_{2i-j}|\}.
\]
Thus each failed comparison is counted from both targets.

**Theorem.** If \(M\le n^2/200\), then
\[
 T=\sum_iD(w_i)\ \ge\ \binom n2 .
\]
Consequently any counterexample has more than \(n^2/200\) failures. Moreover, under the hypothesis, up to a similarity the vertices agree at all but \(e\le n/360\) of their original indices with a regular polygon for odd \(n\), or with a polygon on equally spaced rays of alternating radii for even \(n\). If \(e>0\), the inequality on the sum is strict.

The useful feature is that one short chain of matching distances determines a centre for a positive fraction of the vertices, by comparing **three** pinned distance sequences. An exact correction on a finite cyclic group then determines the grid. The concluding estimate is elementary and does not require a cyclotomic theorem.

## 1. Two elementary facts

**Short chains.** For a step \(d\) with \(2d\ne0\) modulo \(n\), take \(z_j=w_{x+jd}\) for an interval of integer indices. Suppose the comparisons with offsets \(d\) and \(2d\) succeed at every index where the required neighbours of that chain are present. The consecutive edges all have the same length. All signed turns lie in \((0,\pi)\) or all in \((-\pi,0)\), since the cyclic orientation of triples of consecutive terms depends only on \(d\). The length of a two-edge chord is twice the common edge length times the cosine of half the turn. The remaining comparisons force the turns two positions apart to agree. Thus on a chain long enough to have two turns there are \(O\in\mathbb C\) and \(\lambda\) of modulus one with
\[
 z_{j+2}=O+\lambda(z_j-O)
\]
whenever both terms occur. Indeed \(\lambda\) is the rotation by the sum of consecutive turns, nontrivial because the turns have the same sign and magnitude strictly below \(\pi\). Consecutive edge vectors two positions apart differ by this rotation, giving the formula by subtraction. If \(2d\) has order at least five and five consecutive terms of a parity progression occur, \(1,\lambda,\ldots,\lambda^4\) are distinct.

**Grid model.** The regular odd polygon has \(D=(n-1)/2\) throughout. For the even model let \(n=2m,\ \theta=2\pi/n\), with alternating radii \(1,s\) where \(1\ge s>\cos\theta=c\). The positive angular steps \(1,\ldots,m-1\) give \(m-1\) different distances, in strictly increasing order, at every pin. Indeed, for \(m\ge3\), write \(g_u(\alpha)=r^2+u^2-2ru\cos\alpha\) for the squared distance at pin radius \(r\) to target radius \(u\) at separation \(\alpha\). For \(\theta\le\alpha\le\pi-2\theta\),
\[
 g_s(\alpha)\le g_1(\alpha),\quad
 g_c(\alpha+\theta)-g_1(\alpha)
  =\sin\theta(2r\sin(\alpha+\theta)-\sin\theta)>0,
 \quad
 g_s(\alpha+\theta)\ge g_c(\alpha+\theta).
\]
Here \(r>c\ge1/2\), and \(s>c\). For \(m=2\) the one step is automatic. The antipode at the \(m\) pins facing radius 1 gives a further distance since it is strictly farther than all the other targets. Reflection gives \(D\le m\). Thus the model sum is at least \(\binom n2\), and every model pin has at most \(n/2\) positive distances.

## 2. Small orders

For \(n\le66\), fewer than \(n/6\) pins have any failure since each has at least two if it has one. Some six consecutive pins have all comparisons correct, using periodic indices. Take them as \(-2,\ldots,3\). The chain \(-3,\ldots,4\) is as in §1 for \(d=1\). Extend the equilateral alternating-turn chain doubly infinitely. It has all the bilateral equalities at every pin, since equal-length walks to opposite sides have reversed internal turn lists, and reflection followed by reversal yields the same chord length.

The extension equals the given periodic sequence. Given agreement on \([1-r,r]\) starting with \(r=4\), trilaterate \(w_{r+1}\) from pins \(1,2,3\). For each such \(k\), \(2k-r-1\) is in the known interval. Use pins \(0,-1,-2\) for \(w_{-r}\) in the same way. In each case the three pins are noncollinear, so the solution is unique. Thus all turns are two-periodic. At odd order this gives the regular polygon. At even order the two-step rotation has angle \(4\pi/n\) by the sum of the turns. Its centre is inside the polygon since it is the mean of the vertices of a nonconstant orbit, and in the case of a half-turn it is the intersection of the two orbit segments. The two orbits have angular separation \(\theta\) modulo \(2\theta\), since every vertex is equidistant from its two neighbours on the other orbit. For \(m=2\) this is the same perpendicular-bisector assertion. The smaller normalised radius exceeds \(\cos\theta\) by strict convexity at that orbit. This is exactly the grid model.

For the rest take \(n\ge67\) and \(\epsilon=M/n^2\le1/200\).

## 3. Finding concentric circles

Use one index class if \(n\) is odd, and the two parity classes if \(n\) is even. Let \(\epsilon_t\) be the failure probability for a uniform pin and an independent uniform target in class \(t\). Their average is \(\epsilon\).

Take \(x\) uniform modulo \(n\), and independently \(d\) uniform over all steps if \(n\) is odd, or over odd steps if \(n\) is even. For odd order take the chain \(w_{x+jd}\) on \(-6\le j\le6\). For even order take \(-6\le j\le7\). Call the seed good when \(2d\) has order at least five and all internal comparisons of §1 for \(d,2d\) succeed.

For odd \(n\) its probability is at least \(1-3/n-20\epsilon>.85\). There are at most three excluded steps of orders 1 or 3. The 11 and 9 tests sample a uniform pin and a uniform offset. For even \(n\) this probability exceeds \(.68\). To verify this, an excluded odd \(d\) has order in \(2,4,6,8\), with 2-part exactly the 2-part of \(n\). Thus at most four steps are excluded amongst \(n/2\). Amongst all ordered pin and offset pairs let \(\epsilon_o,\epsilon_e\) denote the proportions that fail and have odd, respectively even, offset, so \(\epsilon_o+\epsilon_e=\epsilon\). Each of the 12 step-\(d\) tests costs at most \(2\epsilon_o\), each of the 10 step-\(2d\) tests at most \(4\epsilon_e\) since doubling has at most two preimages. The union bound gives at least
\[
 1-8/n-24\epsilon_o-40\epsilon_e \ge 1-8/n-40\epsilon>.68 .
\]

For an anchor \(a=x\), and also \(a=x+d\) in the even case, a good seed gives
\[
 A_j=w_{a+2jd}=O+V\lambda^j\qquad(-3\le j\le3).
\]
The two anchors in the even case have the same centre \(O\) and step \(\lambda\), and one anchor lies in each class. The complex coefficient \(V\ne0\) may depend on the class.

For arbitrary \(b\in\mathbb Z/n\) put
\[
 B_j=w_{a+2b+2jd}\quad(-2\le j\le2),\qquad
 C_h=w_{a+b+hd}\quad(-1\le h\le1).
\]
Consider the 15 tests
\[
 |C_h-B_j|=|C_h-A_{h-j}|. \tag{1}
\]
If they all succeed, \(B_0\) is on the circle of centre \(O\) and radius \(|V|\). To see this translate \(O\) to zero and subtract the three squared equations at fixed \(j\) in pairs. The \(C_h\) are noncollinear, so the two real coordinates of \(B_j\) are linear combinations of \(1,\lambda^j,\lambda^{-j}\) with coefficients independent of \(j\). The same holds for \(|B_j|^2\) by one of the squared equations. In complex coordinates write \(B_j=U+W\lambda^j+Z\lambda^{-j}\). Independence of \(1,\lambda^{\pm j},\lambda^{\pm2j}\) on the five consecutive samples, by the Vandermonde determinant, implies \(W\bar Z=0\). Comparing constant terms in (1) now gives
\[
 |U-C_h|^2+|W|^2+|Z|^2=|C_h|^2+|V|^2
\]
at three noncollinear pins. Therefore \(U=0\) and all the \(B_j\) have the stated radius.

Take \(b\) uniform. Before conditioning on a good seed, for each anchor and test the pin index and target index form a uniform ordered pair. Indeed with \(d\) fixed the two expressions in \(x,b\) have linear parts \(x+b,\ x+2b\) of determinant one. The mean proportion of failed lists of 15 tests, averaging also over anchors, is at most \(15\epsilon\). Conditional on a good seed it is at most \(15\epsilon\) divided by the good-seed probability. Choose one good seed attaining that upper bound or better. For a fixed anchor, \(a+2b\) runs uniformly through its class. Consequently there is a common centre \(O\) and a positive radius for each class for which the proportion \(\delta_t\) of vertices in that class off its circle satisfies
\[
\begin{array}{lll}
 \text{odd:}& \delta_t<.089,\\
 \text{even:}&\operatorname{mean}_t\delta_t<.111,\qquad \delta_t<.221 .
\end{array}\tag{2}
\]
Here \(15/200\) divided by \(.85\) is below \(.089\), and twice \(15/200\) divided by \(.68\) is below \(.221\).

## 4. Recovering the angular grids

Translate \(O\) to zero. Within a fixed class take \(G=\mathbb Z/n\) in odd order with actual index \(j\), or \(G=\mathbb Z/m\) in even order with actual index \(2j+t\), for \(t=0,1\). Let \(F\subset G\) be the positions on the class circle, of density \(1-\delta=1-\delta_t\). Write \(f:F\to\mathbb S^1\) for the unit phases.

For \(h\in G\) consider \(F_h=\{x:x,x+h\in F\}\), with \(|F_h|\ge(1-2\delta)|G|\). We will omit the unique nonzero involution \(h_*=m/2\) only when \(n\) is even and \(m\) even. For every other \(h\) there is a phase \(\chi(h)\) for which
\[
 \#\{x\in F_h:f(x+h)/f(x)\ne\chi(h)\}
 \le \frac{2\eta}{1-2\delta}|G|,\quad
 \eta=
 \begin{cases}
  \epsilon+1/n & (n\text{ odd}),\\
  2\epsilon_t & (n\text{ even}).
 \end{cases} \tag{3}
\]
In particular \(\eta\le .020\).

To prove (3), for \(x,y\in F_h\) compare the target pairs \((x+h,y)\) and \((x,y+h)\) at a **common pin**. For two distinct points of a circle about zero the tie at a noncentral pin forces the product of their phases to equal the square of the pin's unit phase. This product comparison gives
\[
 f(x+h)/f(x)=f(y+h)/f(y).
\]
At odd order the pin index is \((x+y+h)/2\) modulo \(n\). If either target pair coincides, that pin is the target itself and the phase equation still works. On all of \(G^2\) each of the two tests samples a uniform ordered pin and target, since the pairs of target indices are uniform and determine those samples bijectively. Excluding a central pin costs at most \(1/n\) more. Thus the displayed ratios can disagree at at most \(2\eta |G|^2\) ordered pairs of \(F_h^2\).

At even order the two possible pin indices are congruent to \(x+y+h+t\) modulo \(m\). In each of the two tests, sampling both possible pins and all of \(G^2\) counts exactly \(2\epsilon_t|G|^2\) failed comparisons. By the union bound all tests at both pins succeed except for at most \(4\epsilon_t |G|^2\) pairs. When neither target pair coincides, at least one pin is noncentral. If exactly one pair coincides, select the pin which is that very target, hence noncentral since it belongs to \(F\). Coincidence of both pairs would imply \(2h=0\), which gives the excluded shift or \(h=0\), the latter trivial. This handles the automatic distance equalities without inferring an angular constraint from them.

In the distribution of the ratios on \(F_h\), the largest frequency is at least the sum of the squared frequencies. Hence some ratio has at most \(2\eta |G|^2/|F_h|\) exceptions, giving (3). For any nonexcluded \(h,l,h+l\), there exists \(x\) with \(x,x+h,x+h+l\in F\) at which all three ratio predictions hold, since
\[
 1-3\delta-\frac{6\eta}{1-2\delta}>0
 \qquad(\delta\le .221,\ \eta\le .020).
\]
Consequently \(\chi(h+l)=\chi(h)\chi(l)\) whenever defined. This extends to a character of \(G\). The only point to check is an excluded involution. With \(k=m/2\), write \(\gamma=\chi(1)\). For \(0\le j<k\), \(\chi(j)=\gamma^j\), and \(\chi(-j)=\gamma^{-j}\). The relation \((k-1)+(k-1)=-2\) in \(G\) gives \(\gamma^m=1\) since \(k\ge3\).

Now compare \(f(x)/\chi(x)\) over \(F\). Sum (3) over available shifts, and for the excluded one allow \(|G|\) errors. Again the largest frequency is at least the probability of agreement of two independent samples. Thus there exists a unit \(v\) for which \(f(x)=v\chi(x)\) on a fraction at least \(1-\xi_t\) of the **whole** class, where
\[
 \xi_t=\delta_t+\frac{2\eta}{(1-2\delta_t)(1-\delta_t)}
                +\frac{\mathbf1_{\{h_*\ {\rm excluded}\}}}{m(1-\delta_t)} .
 \tag{4}
\]
The last term is understood as zero for odd \(n\). At odd order (2) gives \(\xi_t<.15\). At even order the middle term is at most \(4\epsilon_t/(.558\cdot .779)\). Without an excluded shift, \(\xi_t<.314\). With one, \(\xi_t<.353\), since \(m\ge34\). In every case the mean of \(\xi_t\) over the classes is below \(1/5\). For even order use \(.111+4\epsilon/(.558\cdot.779)+1/(34\cdot .779)<1/5\).

The character must be injective, since it agrees up to a phase with distinct circle points at more than half the positions. Put \(q=|G|\) and write \(\chi(j)=\exp(2\pi\mathrm i a j/q)\), \(1\le a<q\) coprime to \(q\). On the \(L\ge(1-\xi_t)q\) matching positions the cyclic order is preserved because these vertices are on one circle and the polygon is strictly convex. At least \(2L-q\) of the \(L\) positive successive gaps in the index list equal one. Their image gaps each cost \(a\) and every other image gap at least one. Hence
\[
 q\ge L+(a-1)(2L-q).
\]
This forces \(a=1\) if \(L>2q/3\). In the excluded-shift case \(q\) is even and \(a\ne1\) would require \(a\ge3\), impossible since \(L>3q/5\). Thus every class agrees at its matching positions with the ordinary equally spaced grid in the given order.

## 5. Aligning the classes and counting exceptions

The models have centre zero, which is interior to the polygon since a class contains more than half of a complete regular grid, in fact over three fifths at these orders. In even order put \(\omega=\exp(2\pi\mathrm i/m)\) and write the two class phases as \(v_0\omega^j\), \(v_1\omega^j\). There is at least one successful comparison at a matched odd pin with two distinct matched even targets. Indeed among the \(m^2\) ordered choices of odd pin and even target, the unmatched fraction in the pin, target or reflected target roles is at most \(\xi_1+2\xi_0<.8\). Coincidences cost at most \(1/m\), and failures at most \(4\epsilon\). For pin \(2l+1\) the two even target indices \(2j,2k\) satisfy \(j+k=2l+1\) modulo \(m\), so the product comparison gives
\[
 v_1^2=v_0^2\omega .
\]
The positive half-step \(v_1/v_0=\exp(\pi\mathrm i/m)\) follows from angular order. At least one triple of consecutive indices even, odd, even is entirely matched, since at most twice the number of unmatched indices of the polygon can spoil such triples. In the opposite sign choice the odd ray is outside the interval from its preceding to its following even ray. A fully matched triple with larger-radius neighbours and smaller middle likewise shows that the radius ratio exceeds \(\cos(\pi/m)\) by strict convexity. The resulting model \(Q=(q_j)\) is exactly of the kind in §1.

Now use every index with \(w_j=q_j\) as matched. Write \(e\) for the remaining count, so \(e<n/5\). Fix any unmatched target \(j\). At least \(n-3e\) pins \(i\) are matched and also have \(2i-j\) matched, since doubling has at most two preimages. If a test succeeds there then
\[
 |w_i-w_j|=|q_i-q_{2i-j}|=|w_i-q_j|.
\]
At most two such pins lie on the perpendicular bisector of the distinct \(w_j,q_j\). Each failed comparison here is counted from both targets in \(M\), and its other target is matched, so these charges are disjoint. We obtain
\[
 2e(n-3e-2)\le M\le n^2/200. \tag{5}
\]
If \(e>0\), first \(2(1-3e/n-2/n)>.74\) using \(n\ge67\), so \(e/n<1/140\) and \(n>140\). Substituting these bounds back gives \(e/n<1/360\), hence \(n>360\).

## 6. The sum after inserting the exceptional vertices

Assume \(e>0\). Now match by **position as a point**, regardless of index. Let \(b=|P\setminus Q|=|Q\setminus P|\le e\) where \(P=\{w_i\}\). If \(b=0\), cyclic order and one matching index force all indices to match, contrary to \(e>0\). Thus \(b>0\). In this section an exceptional point means a point in \(P\setminus Q\), and retained pins are in \(P\cap Q\). Write \(\theta=2\pi/n\) also for odd \(n\), with largest radius normalised to 1. Let \(H=2(e+1)\theta<.070\). The angular gaps between retained radius-1 vertices are at most \(H\). Their convex hull contains the disk of radius \(\cos(H/2)>.999\). Every exceptional point \(X\) has radius \(u\) between \(.999\) and \(1.006\). For the upper bound take the nearest retained radius-1 ray preceding \(X\) in angle, and the previous retained radius-1 ray before that one. The chord between their points has \(X\) on the same side as the origin, by convexity and the angular order. Its outward normal makes angle at most \(3H/2\) with \(X\), so \(u\le1/\cos(3H/2)<1.006\). Model radii lie in the same bounds. These decimal estimates follow from \(\pi<22/7\) and \(\cos t\ge1-t^2/2\).

For each fixed \(X\), take the matched pins at unsigned angular separation \(\alpha\) from \(X\) in \([\pi/4,3\pi/4]\). There are at least \(n/2-2-e\) such pins. Suppose the distance from one of them, of radius \(r\), to \(X\) equals the distance to some model point of radius \(s\) at unsigned separation \(\beta\). Then
\[
 |\cos\beta-\cos\alpha|
 =\frac{|u-s|}{s}\left|\frac{u+s}{2r}-\cos\alpha\right|
 <.013 .
\]
Since \(|\cos\alpha|<.708\), the sine between these angles exceeds \(.69\). Consequently \(|\beta-\alpha|<.020\).

On each of the two angular sides of \(X\), the possible offsets \(c=\beta-\alpha\) lie in a single translate of \(\theta\mathbb Z\) because the pin angles and \(\beta\) are grid angles up to the common grid origin. There are at most \(.040/\theta+1\) offsets. For fixed side, offset, pin radius and model target radius the equation
\[
 u^2-s^2=2r\big(u\cos\alpha-s\cos(\alpha+c)\big)
\]
allows at most two pin angles, unless \(u=s,\ c=0\). In that exception \(X\) is the model target or its reflection in the line from the centre through the pin, also a model point. This is impossible by the choice of \(X\).

Counting both sides, both possible radii in each role and at most two roots gives at most
\(16(.040/\theta+1)\) of the selected pins with any such collision. Therefore more than \(n/3\) retained pins see \(X\) at a distance absent from their model lists, since
\[
 n/2-2-e-16(.040/\theta+1)>n/3
 \quad(n>360,\ e\le n/360).
\]
One may check the last inequality using just \(\pi>3\).

Remove the \(b\) missing model pins, losing at most \(bn/2\) from the model sum. Removing the same points as targets costs at most \(b+2\binom b2=b^2\) more at retained pins. A vanishing distance must have lost a unique antipode or an entire reflected pair, and any pair has at most two witnessing pins. Inserting the \(b\) exceptional targets gives at least \(bn/3-2\binom b2\) further values at retained pins, by the collision estimate and the same perpendicular-bisector bound for pairs of exceptional targets. Finally each exceptional pin sees at least \((n/2-b)/2\) distinct distances to the retained points on the larger model circle, since it is not the centre and its distance circles each meet that circle at most twice. Thus
\[
 T-\binom n2\ \ge\
 -bn/2-b^2+bn/3-b(b-1)+b(n/4-b/2)
 = b(n/12+1-5b/2)>0 .
\]
If \(e=0\), §1 applies directly. This proves the theorem. \(\square\)

## Scope

The theorem supplies a finite structural alternative at every order. The count \(M\) compares **prescribed** pairs of targets at each pin. A pin with few distance values may instead match many targets at different step counts. There is no bound \(M\le n^2/200\) deduced here from the hypothetical failure of Erdős 982. The proof is independent of the asymptotic incidence arguments and of the classification of longer matched arrays.
