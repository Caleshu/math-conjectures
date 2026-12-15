# Shared images of rotations and a real-label criterion

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. This proves a geometric restriction for every finite strictly convex polygon and uses it for a conditional proof of the maximum bound. There is no assumption about the order of the polygon. The unrestricted problem remains open here.

## 1. A geometric lemma on the original polygon

Write \(P\) as a set of complex numbers in strictly convex position. Fix **any nonreal complex number** \(u\), not necessarily of modulus one. Put
\[
                 A_p=\{x\in P\setminus\{p\}:p+u(x-p)\in P\}.
\]
Then for any two distinct pins \(p,q\):

* \(|A_p\cap A_q|\le2\). If it is two, the two points lie on opposite open boundary arcs between the pins.
* If \(p,q,r,s\) are four vertices with \(q-p=s-r\), the two numbers \(|A_p\cap A_q|\) and \(|A_r\cap A_s|\) **cannot both be two**.

The proof uses strict convexity of the whole vertex set, with no regularity or number-theoretic restriction.

**Parallel copies.** A given nonzero vector occurs as an ordered chord at most twice. Indeed in coordinates making the vector horizontal the two ends have to be the left and right endpoints of the horizontal section of the hull. If there were three copies, at the height of the middle one the corresponding convex combinations of the other two copies already give a segment of the same length. Both ends of the middle one would be convex combinations, impossible. The two copies if present are disjoint and form opposite sides of a parallelogram.

**The order at one common point.** We can assume \(\operatorname{Im}u>0\) by reflecting the whole configuration. Use counterclockwise open boundary arcs, writing \((p,q)\) for the arc starting at \(p\). For \(x\in A_p\cap A_q\) put
\[
                        y=p+u(x-p),\qquad z=q+u(x-q).
\]
The ordered triples \(p,x,y\) and \(q,x,z\) are positive. Also \(x,y,z\) has the orientation of \(x,p,q\), by the direct similarity of multiplier \(1-u\) centered at \(x\). Consequently
\[
 \begin{array}{c|cc}
      &\text{first location}&\text{second location}\\ \hline
 x\in(p,q)& z\in(x,q) & y\in(z,p)\\
 x\in(q,p)& y\in(x,p) & z\in(y,q).
 \end{array}                                                     \tag{1}
\]
For instance in the first line \(z\) follows \(x\) before \(q\) and \(y\) follows \(x\) before \(p\). The negative sign of \(x,y,z\) puts \(z\) first. This allows \(y=q\) in the first line or \(z=p\) in the second.

**Two common points.** The vector \(y-z=(u-1)(q-p)\) is fixed. Different \(x\)'s give distinct copies, so there are at most two. Suppose both are on \((p,q)\), with \(x_1\) before \(x_2\). The orientations of \(p,y_1,y_2\) and \(q,z_1,z_2\) agree respectively with those of \(p,x_1,x_2\) and \(q,x_1,x_2\). Thus in the list cut at \(p\), \(z_1\) precedes \(z_2\) and \(y_1\) precedes \(y_2\). Also \(z_i\) precedes \(y_i\) by (1). Neither possible order, \(z_1,z_2,y_1,y_2\) or \(z_1,y_1,z_2,y_2\), is the order of opposite equal directed sides \(z_i y_i\) of a parallelogram. Exchanging \(p,q\) handles the other arc. This proves the first assertion.

**Two translated pin pairs.** Suppose both pairs attain two. By exchanging the two pairs if necessary take the cyclic order \(p,q,s,r\). Both use the same two ordered chords \(z_j y_j\), \(j=1,2\), since the vector is fixed and occurs at most twice. For multiplier \(1/u\), both \(y_j\)'s are common points for pins \(p,r\), and both \(z_j\)'s are common points for pins \(q,s\). Indeed the inverse maps send them back to the original common points. None equals its inverse pin. The first assertion gives a \(y_j\) on \((r,p)\) and a \(z_k\) on \((q,s)\).

For the pair \(r,s\), some common point lies on \((s,r)\), so (1) gives a \(y_j\) on \((s,r)\). Thus the two \(y\)'s are on \((r,p)\) and \((s,r)\). But \(z_k\in(q,s)\) cannot come from a common point on \((p,q)\) for pins \(p,q\), by (1). It must come from the second line, which requires the corresponding \(y_k\) between \(q\) and \(z_k\), inside \((q,s)\). This is a contradiction.

One consequence for the incidence relation \(x\in A_p\) is that the number \(N\) of two-by-two all-present rectangles is at most \(\binom n2/2\). If \(J\) counts vector classes up to sign represented by two unordered chords, at most one chord in each such class can be a pin pair of a rectangle. Thus \(N\le\binom n2-J\). Mapping the pin chord to the vector class of its two output copies gives an injection into those \(J\) classes, since multiplication by \(u-1\) is invertible and the pin pairs do not repeat a vector up to sign. So \(N\le J\) as well. Transposing the relation amounts to replacing \(u\) by \(1-u\), for which the same geometric lemma holds.

## 2. Real labels

Give the vertices distinct real labels \(t_p\). They need not be ordered as the polygon. For each actual equal-leg pair \(x,y\) at \(p\), require unequal absolute label differences and order the two targets so that
\[
               \lambda=\frac{t_y-t_p}{t_x-t_p},\qquad |\lambda|>1.
\]
Assume that \(1<R<2\), \(Q>R,\ H\ge1\), and one nonreal unit complex number \(u\) work as follows:

* A positive \(\lambda\) is either \(R\), in which case \(y=p+u(x-p)\), or is at least \(Q\).
* A negative \(\lambda\) has magnitude at least \(H\).
* The numerical inequalities
\[
            D=R-1>\frac1R,\qquad
            D>\frac1R+\frac{D}{Q},\qquad
            D>\frac1R+\frac{1-D}{H}                                \tag{2}
\]
hold.

Then at least one pin sees \(\lfloor n/2\rfloor\) distinct distances.

**Proof.** Rescale labels into \([0,1]\) with both endpoints attained. At each pin call a target small when it has a strictly larger absolute label difference in the same actual distance class. This gives exactly \(n-1-D_P(p)\) small targets at \(p\), where \(D_P(p)\) counts distinct distances. Suppose every pin fails the floor bound.

Take any pins \(p,q\) with \(t_p=a<t_q=b\) and \(d=b-a\ge D\). Any small target at \(p\) has label difference of magnitude at most \(1/R\). Indeed a larger target on the same side gives this at once, and with opposite sides one of them lies within the left margin of length \(a\le1-D<1/R\). Similarly at \(q\). Thus \(p,q\) are not small at one another, and a target small at both must lie strictly between the two labels.

For such a common small target the two label differences add to \(d\). If at either pin a larger partner is on the opposite side, then the sum is at most \(1/R+(1-d)/H<d\). If a larger partner at \(p\) is on the same side with ratio at least \(Q\), then the sum is at most
\[
             \frac{1-a}{Q}+\frac{b}{R}
                 \ \le\ \frac{d}{Q}+\frac1R\ <\ d ,
\]
where the maximum at fixed \(d\) is at \(b=1\). The case at \(q\) follows by reversal of labels. So every common small target supplies the very same multiplier \(u\) at the two pins.

By inclusion-exclusion on the \(n-2\) remaining targets, the number small at both is at least
\[
      (n-1-D_P(p))+(n-1-D_P(q))-(n-2)
                     =n-D_P(p)-D_P(q)\ \ge\ 2 .
\]
It is at least three for odd \(n\). By §1 we must have exactly two, and \(|A_p\cap A_q|=2\) for every pair with label separation at least \(D\).

Apply this to labels 0 and 1. The two common points give two parallel translated chords \(z_j y_j\) of the same vector as in §1. Each has label difference \(R-1=D\), because the label differences from the corresponding pins are multiplied by \(R\). Both translated pin pairs must now attain two as well, contrary to §1. This proves the assertion.

For odd \(n\), just the first pair of pins suffices in the last argument. One can then replace (2) by \(1/R+1/Q<1\) since opposite-side partners at the endpoints are impossible.

## 3. Field consequences

Use a field containing the complex coordinates after any direct similarity. Suppose it admits an embedding \(\sigma\) into \(\mathbb R\). Take \(t_p=\sigma(p)\). A ratio of equal legs has image different from \(\pm1\) by injectivity and noncollinearity, and has a unique preimage. Thus all occurrences of a positive label ratio \(R\) use the same actual complex rotation.

Suppose all positive embedded equal-leg ratios are powers with integer exponents of a common real \(B\ge 2\cos(\pi/7)\). Then the floor bound holds. To check this, take \(R\) the least positive ratio exceeding 1 among the ties, unless this list is empty. If it is empty or \(R\ge2\), use the two extreme pins and the observation below. Otherwise \(R\) is at least the stated constant and all other larger ratios are at least \(R^2\) if \(R=B\). If \(R\) is a higher power then \(R\ge B^2>2\). Hence take \(Q=R^2,\ H=1\). The middle inequality of (2) is precisely
\[
                         R^3-R^2-2R+1>0 .
\]
The greatest root is \(2\cos(\pi/7)\), and equality cannot occur. Indeed all three roots of the cubic are real, whereas \(R\) is the image of a nonreal element under a field embedding. The other inequalities of (2) follow from \(R>9/5\), as \(2R^2-3R-1>0\) in this range. The same observation about real roots allows the odd-order threshold \(B\ge(1+\sqrt5)/2\), by using \(1/R+1/R^2<1\).

**Diameter observation.** For a real embedding, if every positive ratio of magnitude above 1 has value at least 2, the two extreme pins suffice. More generally for an embedding into \(\mathbb C\), suppose every ratio of tied legs has modulus at least 2 or at most \(1/2\). Take the two endpoints of an embedded diameter of length \(L\). At either endpoint all targets strictly farther than \(L/2\) have distinct physical distances to that pin. Every third point is strictly farther than \(L/2\) at one of the two pins, since a midpoint after embedding would have been a midpoint before embedding. Including each other, the two pins see at least \(n\) distances in total. For the real case only positive ratios enter at the extreme pins.

The hypothesis is on a **single embedding**, or on a single common set of real labels in §2. Existence of such labels for all polygons is not asserted. The equal-angle case or the presence of many different small positive ratios can defeat the test. All counting is for the actual distances in the original polygon.

## 4. Independent checks

Run `python3 -B check_shared_images.py` for a finite check of the order implications and numerical thresholds. That check enumerates cyclic orders separately from the geometric proof. No search result is needed for the theorem.
