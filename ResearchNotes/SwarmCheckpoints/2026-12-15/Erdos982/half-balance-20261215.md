# Half-distance balance forces an asymptotically circular order

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026, related to [Erdős #982](https://www.erdosproblems.com/982). The main stability argument below uses no incidence theorem, algebraic-curve classification or finite exclusions. Only its last application uses the separate ordered-density draft.

## 1. Statement

For the vertices of a strictly convex \(n\)-gon in counterclockwise boundary order, compare the lists of distances at each pin \(p\) to the first \(m=\lfloor n/2\rfloor\) targets in either direction. Let
\[
      W_p=\sum_{r>0}\big|a_p(r)-b_p(r)\big|,\qquad W=\sum_p W_p ,
\]
where \(a_p(r),b_p(r)\) are their multiplicities. The sum ranges only over the finitely many distances in the row. At even orders the opposite-index vertex cancels. Write \(B\) for the number of triples \((p,x,y)\) in which \(x\) is strictly more unsigned steps from \(p\) than \(y\) is, yet \(d(p,x)\le d(p,y)\).

**Stability theorem.** Along any sequence with \(n\to\infty\), if \(W=o(n^2)\), then \(B=o(n^3)\). More precisely, every subsequence has a further subsequence on which, after similarities, the vertex at index \(\lfloor nt\rfloor\) converges to \((\cos 2\pi t,\sin 2\pi t)\) for almost every \(t\) modulo 1.

The similarities are important. Rescaling to diameter 1 from the outset might leave just one point as a limit of all but a vanishing fraction of the vertices. Sections 2–5 treat the weak limit of any chosen normalization. Section 6 uses the actual matching of distances to find a nonconstant limit, even if the configurations initially appear to collapse at many successive scales.

## 2. Limits and half balance

Write \(\mathbb T=\mathbb R/\mathbb Z\) with normalized length measure \(dt\). For each \(n\) and any chosen translation and positive rescaling, put \(z_n(t)=v_{\lfloor nt\rfloor}\) for the transformed vertices. After taking a subsequence there is a pointwise almost-everywhere limit \(z(t)\) in the plane with one additional point \(\infty\). Indeed, each of the two coordinates is cyclically monotone on each of two complementary intervals. Take convergent subsequences of the endpoints and apply the monotone selection principle to a bounded strictly increasing transform such as arctangent on the interior of each limiting interval. For this elementary principle, convergence on a countable dense set suffices, by squeezing on both sides at all but the countably many discontinuity points of a monotone function. A coordinate tending to either infinity puts the point at \(\infty\).

Let \(F=\{t:z(t)\ne\infty\}\). Up to null sets \(F\) and its complement are finite unions of intervals, since the finite part of each limiting monotone coordinate on each interval is itself an interval. Choose the subsequence to have \(W_{\lfloor nt\rfloor}/n\to0\) almost everywhere, possible by the assumed integrated bound. Use the sign
\[
 \epsilon_t(s)=
 \begin{cases}
 +1 &0<s-t<1/2\pmod 1,\\
 -1 &1/2<s-t<1\pmod 1.
 \end{cases}
\]
Endpoint conventions do not affect integrals. For almost every \(t\in F\) and every bounded Borel function \(\phi\) of distance on \([0,\infty]\),
\[
               \int_{\mathbb T}\epsilon_t(s)\,
                   \phi(|z(s)-z(t)|)\,ds=0 .                       \tag{1}
\]
Here distance from a finite point to \(\infty\) is \(\infty\). For continuous \(\phi\) the finite integral with \(z_n\) is bounded in absolute value by \((W_{\lfloor nt\rfloor}+O(1))\|\phi\|_\infty/n\), allowing the split index cells. Pass to the limit by dominated convergence. Equality of the two finite Borel measures follows, giving the assertion for arbitrary Borel tests. The same full-measure set of pins works for all the tests.

For any measurable \(A\subseteq\mathbb T\) the function
\[
       g_A(t)=\int_A\epsilon_t(s)\,ds
                =2\int_t^{t+1/2}1_A(s)\,ds-|A|
\]
is absolutely continuous with derivative \(2(1_A(t+1/2)-1_A(t))\) almost everywhere. An absolutely continuous function has derivative zero almost everywhere on its zero set, by differentiation at accumulation points of the zero set. Taking the finite-distance test in (1) gives \(g_F=0\) almost everywhere on \(F\). Consequently
\[
                            F+1/2=F\quad\text{modulo null sets}.     \tag{2}
\]
The same argument applied to the zero-distance test shows that the preimage of **any finite atom** of the distribution of \(z\) is half-periodic modulo null sets.

We will prove the following dichotomy when \(|F|>0\). Either \(z\) is essentially constant on \(F\), or \(F\) has full measure and \(z\) is a uniformly traversed circle up to a null set.

## 3. One or two lines and possible escape to infinity

### A single line

If the finite points lie almost everywhere on one line, use a real coordinate \(x\) on that line. For almost every \(t\in F\) the two pins \(t,t+1/2\) are finite and satisfy (1). Define a finite signed measure
\[
                    \mu_t=\int_F\epsilon_t(s)\,\delta_{x(s)}\,ds.
\]
Its distributions of absolute distances from \(x(t)\) and \(x(t+1/2)\) both vanish, since the signs at the second pin are reversed. Equivalently each reflection about these centers sends \(\mu_t\) to \(-\mu_t\), by taking even parts of test functions. If the centers differ, the composition is a nonzero translation preserving \(\mu_t\), forcing \(\mu_t=0\). Indeed its finite total variation would have to be periodic.

Now set \(f(s)=1_F(s)\arctan x(s)\), defining it to be zero off \(F\). The absolutely continuous function \(G(t)=\int\epsilon_t(s)f(s)\,ds\) therefore vanishes almost everywhere on the set of \(t\in F\) with different centers. On this set its derivative \(2(f(t+1/2)-f(t))\) would be nonzero almost everywhere. The zero-set derivative observation shows this set is null. Thus \(z(t+1/2)=z(t)\) almost everywhere on \(F\).

This forces one single value on \(F\). Otherwise take two different values attained on the full-measure convergence and half-periodicity set. In cyclic order the two antipodal pairs alternate. A fixed linear projection distinguishing the values then alternates strictly above and below an intermediate level at the four corresponding vertices for all large \(n\), impossible for a convex polygon.

### If some positive mass escapes

Suppose \(0<|F|<1\). By (2), the essential interval components of \(F\) and of its complement each number at least two, after discarding isolated null gaps. Choose two complementary-region parameters \(u,v\) in distinct components so that each path from \(u\) to \(v\) meets \(F\) in positive measure. Use parameters where pointwise convergence holds. For any two finite limiting labels \(a,b\) in the two different open arcs they cut out, the chords \(z_n(u)z_n(v)\) and \(z_n(a)z_n(b)\) cross. The former thus meets a bounded set. Both endpoints diverge, so along a further subsequence their unit directions tend to opposite vectors \(e,-e\). This reasoning applies to every pair of escape components. Three such components would require three pairwise opposite directions by using one representative from each, which is impossible. Hence there are exactly two of each type. Every divergent label in either escape component has the same limiting direction as its representative, by pairing with the other representative. We use this fact again in §6.

The two finite intervals are translates by \(1/2\), each of length less than \(1/2\). The points of each lie almost everywhere on a line parallel to \(e\). To see this, choose two finite labels \(a,b\) on the same arc in cyclic order \(u,a,b,v\). Divide the nonnegative oriented area of the triple \(u,a,b\) by \(|z_n(u)|\) and that of \(a,b,v\) by \(|z_n(v)|\), and pass to the limit. The two signs give
\[
                  \det(e,z(b)-z(a))=0 .
\]
The opposite arc works identically. A common line has already been treated.

For distinct lines of separation \(w>0\), write \(I\) for the first finite interval and choose the coordinate \(x\) along it to be nondecreasing in the parameter. Such a choice follows by the weak orientation of two labels in \(I\) and a label on the other parallel line. No atom on \(I\) is possible, since its full preimage would be confined to this interval of length less than \(1/2\), contrary to (2) applied to that atom. For \(t\in I\) the test of distances less than \(w\) in (1) thus yields, after multiplying by \(\arctan x(t)\) and integrating,
\[
   0=\int_{\substack{t<s\ \text{in }I\\x(s)-x(t)<w}}
                     (\arctan x(t)-\arctan x(s))\,dt\,ds <0 .
\]
The strict inequality holds since some real interval of length \(w/2\) carries positive mass and equal coordinates have product measure zero. This excludes two distinct lines.

## 4. The finite noncollinear case

We now have \(|F|=1\) and may assume the distribution is not supported on a line. Choose three finite convergence labels with noncollinear limits. After a fixed translation the convex hulls \(K_n\) contain a common disk of radius \(d>0\) about 0 for all large \(n\), by the interior of their limiting triangle.

For unit vectors \(e\), use the reciprocal radial distances
\[
                 q_n(e)=\inf\{\lambda>0:e\in \lambda K_n\}.
\]
These are bounded by \(1/d\) and Lipschitz with constant \(1/d\). This follows from subadditivity of the positively homogeneous gauge, directly from convexity. Pass to a uniform limit \(q\), and use the nondecreasing lifts \(\theta_n(t)\) of the arguments of \(z_n(t)\), with increment \(2\pi\) per period and bounded initial value. Pass also to a monotone limit \(\theta\) at its continuity points. Writing \(e(\alpha)=(\cos\alpha,\sin\alpha)\), we have at almost every \(t\)
\[
                         z(t)=\frac{e(\theta(t))}{q(e(\theta(t)))} .
                                                                         \tag{3}
\]
At a direction with \(q=0\) the limit would be infinite. The extension of \(q\) by homogeneity is convex and its closed unit sublevel set \(K\) is a possibly unbounded convex set containing the disk. Formula (3) at positive \(q\) parameterizes its finite boundary.

There are no intervals of constant angle. Indeed the preimage of an atom would be a single cyclic interval, by monotonicity and (3). A single cyclic interval of length strictly between 0 and 1 cannot be invariant under a half-period, and a full interval would violate noncollinearity. Thus the angle lift is strictly increasing apart from choices at jumps. Use the one-sided limits at every jump.

**No jump can have a finite endpoint.** Suppose first that the value approached from the right is a finite point \(x\) at a jump parameter \(a\). Strict increase and the angular gap on its left imply that, for any sufficiently small \(\eta\in(0,1/4)\), labels outside \((a,a+\eta)\) stay uniformly away from \(x\), up to null sets. In fact their directions are separated from the direction of \(x\), and all radii are at least \(d\). Choose a fixed radius \(r>0\) smaller than a third of this separation in the plane. A whole right-hand subinterval of positive length has its points within \(r/3\) of \(x\). For a good pin \(t\downarrow a\) in that subinterval, the forward targets at distance less than \(r\) have mass bounded below, while the backward ones have mass at most \(t-a\). This contradicts (1). The case of a finite left limit is symmetric.

There is therefore an open full-measure set of parameters where (3) is finite, continuous and locally an injective traversal of the convex boundary. To be precise, at a continuity point of \(\theta\) with \(q(e(\theta))>0\), a whole neighbourhood has all one-sided directions in this positive region, so there are no jumps there. Work on each component of this open set. On these components equality (1) extends to every pin by continuity for continuous tests and then equality of measures. The signs in (1) also vary continuously in \(L^1\).

### Local rigid arcs

Except possibly for at most four points of these components, each parameter has a neighbourhood on which the directed chords in increasing parameter order lie in a cone of angle strictly less than \(\pi/2\). Here are details of the elementary convexity fact used. A boundary point has a closed interval of outward normal directions, the normals of its supporting lines. The interiors of such intervals for different points are disjoint, since support at two points forces the normal to be perpendicular to the segment joining them and thus on the boundary of both normal intervals. Each interval has length less than \(\pi\) by the interior disk. Hence at most four have length at least \(\pi/2\). At a point with shorter interval, nearby normals all belong to a slightly larger interval still shorter than \(\pi/2\), since limits of supporting normals there are supporting normals at the point. Every chord on a sufficiently small oriented subarc has direction between the two supporting tangent directions at its ends. Indeed the two endpoint support half-planes put the chord on the left of the oriented first tangent and on the right of the last, with the tangents in increasing angular order along the convex boundary. This gives the stated cone.

In such a neighbourhood every distance along one side of a pin increases strictly as the target moves farther along the arc, by positive dot products of consecutive chords. For a small compact parameter interval \(L\) interior to that neighbourhood, all labels outside the neighbourhood have uniformly positive distance from \(z(L)\) by angular separation. Take the neighbourhood smaller than half a period. Uniform continuity now gives, for all \(t\in L\) and all sufficiently small \(h>0\),
\[
                       |z(t+h)-z(t)|=|z(t)-z(t-h)|.                \tag{4}
\]
Indeed at radius \(|z(t+h)-z(t)|\) the forward mass inside the ball is exactly \(h\). The backward mass must be the same. Strict monotonicity, continuity and exclusion of the other labels give (4).

For any compact nontrivial subinterval \([a,b]\) of \(L\), divide it into \(2N\) equal steps for every sufficiently large even \(N\). By (4) the successive chord lengths are all equal. The two-step chord lengths repeat with period two, by the same equation at twice the mesh size. Consequently the turns of successive steps repeat with period dividing two, since a two-step chord has length twice the common side times the cosine of half the intervening turn. The chain of every other point thus has constant step length and constant turn, the latter being the sum of successive original turns. This also follows by adding each pair of successive equal-length step vectors. The resulting chain is equally spaced on a line or equally spaced in angle on a circle, in boundary order. A nonzero constant turn gives the circular assertion by the geometric-series formula for step vectors. There is no full winding, since all the step directions stay in the short cone.

All these coarser chains contain the endpoints and midpoint. These determine the same line or circle each time, with the same subarc and constant speed, since the arc has turn less than \(\pi/2\). Passing to the dense meshes proves that the entire subinterval is straight or circular and is traversed with constant positive speed. Overlap shows this on each connected patch after deleting the exceptional parameters.

## 5. Endpoints, corners and closure

There were at most four exceptional parameters. A component of finite, continuous traversal therefore has finite arclength, being a union of finitely many constant-speed pieces on bounded parameter intervals. At any end it has a finite limit. Such an end could not be a jump by §4, and at a continuity point the finite limit implies \(q(e(\theta))>0\), so the component would continue. Thus the finite, continuous traversal is the entire parameter circle.

At a possible exceptional point, set its parameter equal to 0. By (1) at this point the masses within radius \(r\) on its two sides are equal for all sufficiently small \(r\). Their first-order terms as \(r\downarrow0\) are \(r/v_-\) and \(r/v_+\) for the left and right speeds. All distant parameters are excluded by injectivity and compactness. Hence the speeds are the same \(v>0\).

Suppose the two outgoing rays there make an interior angle \(\gamma<\pi\). For small \(t>0\) take the radius \(r_t=|z(3t)-z(t)|\), asymptotic to \(2vt\). The forward mass inside that radius at \(t\) is exactly \(2t\), by monotonicity on the right arc near zero. The whole segment of parameters \([-t,t]\) lies strictly within the ball. Indeed on \([0,t]\) distances are at most \(vt\), and on \([-t,0]\) the supremum divided by \(vt\) tends to
\[
            \max_{0\le s\le1}\sqrt{1+s^2-2s\cos\gamma}
                      =\max(1,2\sin(\gamma/2))<2 ,
\]
by the two one-sided tangent expansions, uniformly for \(s\in[0,1]\). A further positive interval beyond \(-t\) is then included by continuity. The backward mass exceeds \(2t\), contradicting (1). In particular none of the large-normal-interval exceptions can occur.

The local circular or straight pieces now agree by overlap everywhere. A nonconstant straight piece cannot continue with uniform directed speed around the whole parameter circle. The only possibility is a circle with uniform speed and exactly one traversal, by the angular order. This proves the dichotomy.

## 6. Ruling out collapse at every scale

Return to an arbitrary subsequence. In each polygon translate by the two coordinate medians so that both medians become zero, and let
\[
              0\le r_1\le\cdots\le r_n
\]
be the resulting lengths of the position vectors, breaking ties in the ranks arbitrarily. For fixed \(1/2<a<1\) use the scale \(R(a)=r_{\lceil an\rceil}\), positive for all large \(n\).

If on some further subsequence and at some one of these scales the limit of §2 is nonconstant on the finite part, §§3–5 prove the theorem for that further subsequence. Suppose therefore that every such limit is constant on its finite part. At least \(a\) of the limit mass is finite, since a closed unit disk contains that proportion before the limit. With strictly more than half the mass at a single point, that point has to be 0 by the two median conditions. At least \(1-a\) of the mass has limiting radius at least 1 or is infinite, since this also describes a closed set in the one-point compactification. It follows that
\[
               |F|=a,\qquad z=0\text{ on }F,\quad
                            z=\infty\text{ off }F\quad\text{a.e.}   \tag{5}
\]
In particular, for every fixed \(1/2<a<b<1\),
\[
                             R(a)/R(b)\longrightarrow0 .           \tag{6}
\]
Otherwise a subsequence would have positive limiting mass in a closed annulus bounded away from zero and infinity on the scale \(R(a)\), by considering ranks between \(\lceil an\rceil\) and \(\lceil bn\rceil\).

Take \(a=0.60\) in (5). By the escape argument of §3, after passage to a subsequence every vertex of rank above \(\lceil0.60 n\rceil\) except \(o(n)\) lies in one of two narrow opposite cones about a common axis. More explicitly, for almost every parameter in the escape set the direction converges to one of two opposite vectors. For almost every parameter in the finite set the rank is eventually below the threshold because the normalized length tends to zero. Dominated convergence thus proves the stated count for any fixed positive cone aperture. Choose the apertures small enough that any two good directions have absolute dot product at least \(0.9\).

Also, among points whose ranks are both larger than \(\lceil0.60 n\rceil\), there are only \(o(n^2)\) ordered pairs with lengths within a factor of 3 of one another. For a direct proof, discard the top \(\eta n\) ranks, divide \([0.60,1-\eta]\) into fixed intervals of length at most \(\eta\), and apply (6) to the endpoints. Only equal or adjoining intervals can contribute at large \(n\). Count \(O(\eta n^2+n)\) pairs including the discarded ranks and let \(\eta\) tend to zero.

**Exact matching.** At each pin match equal values one-to-one between its two half-lists, doing this separately for each distance. At even order first remove the shared opposite-index vertex from both lists. Then all matches use different targets and each target is used at most once at this pin. Apart from \(O(n)+W=o(n^2)\) ordered pairs of pin and target, every pair \((p,x)\) has a matching target \(y\). A fixed \(x,y\) can serve at most two pins since their perpendicular bisector meets the strictly convex vertex set in at most two points. A fixed \(p,y\) serves at most one \(x\) by the matching rule.

Consider pin ranks in \([0.85n,0.90n]\) and target ranks in \([0.70n,0.75n]\). There are \(\Omega(n^2)\) pairs and we may discard the unmatched ones and any using an exceptional direction at \(p,x\), or at \(y\) if it has rank above \(\lceil0.60n\rceil\). These discards cost \(o(n^2)\) by one-to-one matching. Write \(P=|p|,X=|x|,Y=|y|\). For all large \(n\), \(X\le P/10\) by (6), and
\[
     |2p\cdot x-X^2|=|2p\cdot y-Y^2|,
       \qquad 1.7PX\le |2p\cdot x-X^2|\le2.1PX .                 \tag{7}
\]
If \(Y\ge P/2\), then \(Y\le 2P+X\) by the triangle inequality, so \(Y\) and \(P\) are within a factor of 3. If \(Y<P/2\), the right side in the equality of (7) is at most \(2.5PY\), giving \(Y\ge0.68X\). In particular in either case \(y\) has rank above \(\lceil0.60n\rceil\) by (6). In the second case the good direction therefore gives a lower bound \(1.3PY\), hence \(Y\le (2.1/1.3)X\). Here \(Y\) and \(X\) are within a factor of 3.

The first case uses only \(o(n^2)\) pairs \(p,y\), each at most once. The second uses only \(o(n^2)\) pairs \(x,y\), each at most twice. This contradicts the number of retained pairs. The supposition of collapse at every scale is false.

After a similarity the circle given by the dichotomy has the asserted parameterization. Almost every triple of independent parameters has unequal unsigned circular steps, with corresponding strictly ordered chord lengths on that circle. The normalized count \(B/n^3\) therefore tends to zero along the selected subsequence by dominated convergence. As this works inside every subsequence, it proves the stated stability theorem.

## 7. Consequences and remaining gap

Let \(J\) be the total number of within-half links joining consecutive equal occurrences in each half-list as in short-singleton-20261215.md, and \(M_p\) the number of classes present on exactly one side. Then \(J_p=2(m-D_p)+M_p\) counts the links at \(p\), and
\[
                   W_p\le J_p+M_p .
\]
Indeed a class of multiplicities \(a,b\) on the two sides contributes \(a+b-2\) links if both are positive, at least \(|a-b|\). A class on only one side costs one more than its link count. If \(D_p\le m\) for all \(p\), it follows that \(W\le2J\).

By comparison-bands-20261215.md, \(B=o(n^3)\) implies that the total number of deletions to make all the rows strictly rise then strictly fall is \(o(n^2)\). This implication uses just the elementary estimate with any positive integer \(a\), choosing for instance \(a=\lceil1+\sqrt{B/n}\rceil\). Thus the proposed ordered-density theorem gives the following further conclusion, contingent on its own proof and inputs.

**Conditional application.** There is an absolute \(c>0\) such that any failure of the floor bound satisfies \(J\ge c n^2\). Otherwise take failures with \(J/n^2\to0\). Both half-lists must repeat at every pin, so \(J\ge2n\) and \(n\to\infty\). Their total imbalance is \(o(n^2)\), contradicting ordered-density by the preceding paragraph. At most \(n\) links have any given span, so at least \(cn^2/2\) links have span at least \(cn/2\).

This argument yields no numerical value of \(c\). It does not exclude configurations with many long same-side links, nor does a weak limiting circle by itself prove any exact distance equalities in a finite polygon. The full conjecture remains open in this draft.
