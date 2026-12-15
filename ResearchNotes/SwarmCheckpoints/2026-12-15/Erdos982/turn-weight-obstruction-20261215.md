# An obstruction to weighting the pins by exterior turn

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private draft of 15 December 2026 for [Erdős 982](https://www.erdosproblems.com/982). This gives exact examples at unbounded orders. They do not violate the conjecture.

Let \(\tau_P\) be the exterior turn of a vertex \(P\), in radians. A possible approach to the maximum would be a lower bound close to \(n/2\) on \(\sum_P \tau_P D(P)/(2\pi)\), the mean number of pinned distances at the support point in a random direction. This approach fails. For every even \(m\ge4\) there are strictly convex polygons with \(n=3m\) such that
\[
 \frac{1}{2\pi}\sum_P\tau_P D(P)
    < m+1+\frac{2}{m}\le\frac{n-1}{2}.
\]
The three vertices with the greatest turns each see precisely \(m+1\) distances, while a pin at the middle of each rounded side reaches the Erdős threshold. The leading \(n/3\) in the example is for the weighted mean, without any claim here of a sharp lower bound on that mean.

## 1. Construction

Take an equilateral triangle of side 1 with corners \(A=(0,0)\), \(B=(1,0)\), \(C=(1/2,\sqrt3/2)\). Let \(m=2s\) and \(0<e\le\min(1/100,1/m^2)\). Write \(v(t)=t(1-t)\). Replace each oriented side by a sample of the same outward parabolic arc, in the coordinates of \(A\to B\)
\[
                     P(t)=(t,-e v(t)).
\]
The other sides are obtained by rotations through \(120^\circ\) and \(240^\circ\) around the triangle centre. Forward chord slopes on the first arc are \(e(t+u-1)\) between parameters \(t<u\), strictly increasing on successive sampled segments and of absolute value below \(e\). At the corners the positive turns are within \(2\arctan e\) of \(2\pi/3\). Thus all edge directions turn strictly through a total of \(2\pi\), proving strict convexity. The sum of all turns away from the three corners is at most \(6\arctan e\).

Define \(a_0=1/2\), and inductively \(a_{j+1}=f(a_j)\) where \(a=f(t)\) is the unique solution in \((0,t)\) of
\[
       (1-a)^2+e^2v(a)^2=1-(1-\sqrt3 e)v(t)+e^2v(t)^2 . \tag{1}
\]
The left side decreases strictly for \(0\le a\le1/2\). At \(a=0\) it exceeds the right, and at \(a=t\) it is less by \(t+\sqrt3 e\,v(t)\). The right side is the squared distance from \(A\) to the parameter \(t\) on the opposite arc \(B\to C\). The left side is the squared distance from \(A\) to \(P(1-a)\). In particular \(a_1\le1-\sqrt3/2<0.14\), since the right side at \(1/2\) exceeds \(3/4+e^2v(a_1)^2\). More generally (1) gives
\[
     a_{j+1}(2-a_{j+1})\le v(a_j),
     \quad a_{j+1}\le a_j/2
\]
using that \(v\) increases up to \(1/2\).

On each side sample the \(m+1\) parameters
\[
       0,\ 1,\ 1/2,\quad a_j,\ 1-a_j\quad(1\le j<s).
\]
The corners are shared, giving \(3m\) vertices in total.

## 2. At the corners

The two adjacent arcs give the same \(m\) distances from \(A\), strictly increasing with parameter directed away from \(A\). On the opposite arc \(t,1-t\) give equal distances. The \(s\) interior levels are precisely those for \(a_0,\ldots,a_{s-1}\). By (1) they are the distances on the first side for \(1-a_1,\ldots,1-a_s\), of which only the last is absent. Thus \(D(A)=m+1\), as at the other two corners. Bounding all remaining \(D\)'s by \(3m-1\) gives the asserted weighted mean, since \(3\arctan e/\pi<1/m^2\).

## 3. A pin attaining the floor

Take \(Q=P(1/2)\). Write \(D_0=|Q-A|^2=1/4+e^2/16\). On its own arc the pin has \(s\) distinct positive distances. The deficit of the squared distance at parameter \(t\) from \(D_0\) is
\[
       H(t)=v(t)\big(1+e^2(1/2-v(t))\big).
\]
Indeed \(|P(t)-Q|^2=(1/2-t)^2+e^2(1/2-t)^4\).

On the arc \(A\to C\) the coordinates are
\[
       (t/2-\sqrt3 e\,v(t)/2,\ \sqrt3 t/2+e\,v(t)/2).
\]
The corresponding deficit from \(D_0\) equals
\[
 G(t)= t(1/2-t)-\sqrt3 e(3t/4-t^2/2)-e^2(v(t)/4+v(t)^2).
\]
For \(1/2\le t\le1\), \(G(t)\) is negative and strictly decreasing. This follows by differentiation, since \(1/2-2t\le-1/2\) and all the other derivative terms have total magnitude below \(0.02\). Thus the \(s+1\) levels on this portion lie above every squared distance on the first arc.

For \(0<t<0.14\), \(G(t)>0.33t\) and \(G\) is strictly increasing, by the same estimates. In particular all \(s-1\) values at \(a_1,\ldots,a_{s-1}\) are distinct. They also avoid every own-arc level. In fact with \(a=f(t)\) and \(b=f(a)\) we have
\[
                   H(a)>G(t)>H(b).
\]
For the first inequality expand (1) to get
\[
 v(a)-G(t)=
 (t^2-a^2)/2+\sqrt3 e t/4
       +e^2\big(v(t)/4+v(t)^2/2+v(a)^2/2\big)>0 .
\]
For the second use \(H(b)\le(1+e^2/2)t/4\). Since \(H\) increases on \([0,1/2]\), this strictly interlaces the indicated deficits, also allowing the unsampled continuation of the decreasing sequence. All of them lie strictly above zero.

Hence the two arcs already supply \(s+(s+1)+(s-1)=3s=n/2\) distances, and reflection interchanges the remaining two side arcs at \(Q\). Thus \(D(Q)=n/2\). The construction is an exact obstruction only to the weighted approach. It is independent of the other drafts and does not address every unweighted pin count.
