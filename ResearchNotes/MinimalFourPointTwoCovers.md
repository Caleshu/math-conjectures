# Sharp asymptotic number of four-point 2-covers with transversal number three

**Scope:** Bai–Gu–Patkós–Zang, [Maximum number of minimal covers of a family](https://arxiv.org/html/2612.27071v1#S2), Conjecture 2.1, in the parameter slice \(p=i=2\). This AI-assisted argument proves this entire asymptotic slice, and an exact bound for every even uniformity. The full conjecture with arbitrary parameters remains open; no human review, Lean verification or priority claim is made.

**Theorem.** If \(\mathcal F\) is a finite \(k\)-uniform family with transversal number three, the number of four-element sets meeting every edge in at least two points is at most \(k^4/16\). In the notation of the source,
\[
\lfloor k/2\rfloor^4\le \phi_3(k,2,2)\le k^4/16,\qquad
\lim_{k\to\infty}\phi_3(k,2,2)/k^4=1/16.
\]
The even-\(k\) bounds coincide. All such four-sets are minimal: a three-set meeting each edge in at least two points would have every one of its two-subsets a transversal.

## 1. Weighted disjoint-triple inequality

For \(m\ge2\), give every nonempty subset \(S\subseteq[m]\) two nonnegative weights \(w_{S,c}\), where \(c\) is red or blue. Impose
\[
\sum_{S\not\ni j,c}w_{S,c}\le1\quad(j\in[m]).
\]
Write \(h_r=0,8,16/3,4\) for \(r=0,1,2,3\), respectively. Let \(P(w)\) be the sum of \(h_r\prod_{u\in T}w_u\) over unordered triples \(T\) of types \((S,c)\) whose underlying sets are pairwise disjoint; \(r\) counts red types. Then \(P(w)\le1\).

Suppose otherwise, and take the least dimension \(m\) with a violation. The full set contributes neither to capacities nor to triples, so discard it. All proper-set weights are bounded by 1 and a maximizing vector exists; write \(M=P(w)>1\). Necessarily \(m\ge3\).

Let \(a_j\) be the total singleton weight at \(j\). Delete \(j\), discarding its singleton types and projecting all other sets onto the remaining coordinates (aggregate weights of identical types). Each surviving capacity decreases by at least \(a_j\). Disjoint triples not using a singleton at \(j\) remain disjoint and their contributions survive aggregation: distinct original disjoint sets with nonempty projections cannot project to the same nonempty set. By minimality of \(m\), the projected value is at most \((1-a_j)^3\), after rescaling; when \(a_j=1\) all projected proper-set weights vanish. In particular \(a_j>0\) for each \(j\), since otherwise projection would retain \(M>1\).

Each singleton can be made monochromatic without changing its total weight or decreasing \(P\): its two color weights occur only linearly and never together in a triple. This preserves all nonsingleton weights and optimality. Write \(e_j\) for its chosen type, \(D_{S,c}\) for the partial derivative of \(P\), \(D_j=D_{e_j}\), and \(\lambda_j=3M-D_j\). Deleting \(j\) loses exactly \(a_jD_j\) among original triples. Hence
\[
M-a_jD_j\le(1-a_j)^3\le M(1-a_j)^3.
\]
Expanding and dividing by \(a_j>0\) gives \(\lambda_j\le M(3a_j-a_j^2)<3Ma_j\).

For a nonempty proper \(S\) of size \(s\), use the feasible perturbation
\[
w(t)=\frac{w+t(e_{S,c}-\sum_{j\in S}e_j)}{1-(s-1)t}.
\]
The numerator changes every capacity by exactly \(-(s-1)t\); weights remain nonnegative for sufficiently small positive \(t\), and also for negative \(t\) if \(w_{S,c}>0\) (for \(s=1\) it is simply a color change). Differentiation at the maximum, using cubic homogeneity, gives
\[
D_{S,c}\le 3M-\sum_{j\in S}\lambda_j,
\]
with equality for a positive type.

Suppose a proper nonsingleton type \((S,c)\) has positive weight. Put \(b=\sum_{j\in S}a_j\); a coordinate outside \(S\) includes all these singleton weights and the positive weight of \((S,c)\) in its capacity, so \(b<1\). The equality above implies \(D_{S,c}>3M(1-b)\). Fix \(i\in S\). For colors \(c,d,e\), write \(h(c,d,e)=h_r\) with \(r\) red colors. Set
\[
H_i=\sum_{T\cap S=\varnothing,d}h(c,c_i,d)w_{T,d},
\]
where \(c_i\) is the singleton color at \(i\). The terms for disjoint pairs consisting of the singleton \(i\) and a type outside \(S\) newly occur in \(D_{S-\{i\},c}\), while all terms of \(D_{S,c}\) remain. Consequently,
\[
a_iH_i\le D_{S-\{i\},c}-D_{S,c}\le\lambda_i<3Ma_i,
\]
so \(H_i<3M\).

For every four color choices,
\[
h(c,d,e)\le h(c,c_i,d)+h(c,c_i,e).
\]
Indeed if \(c\) is red, the right side is at least 8 and the left at most 8. If \(c\) is blue and \(c_i\) red, the two summands are each at least \(16/3\). If both are blue, the right side equals 8 times the number of red choices among \(d,e\), which bounds the left side.

Apply this inequality to the unordered disjoint pairs defining \(D_{S,c}\), and charge each summand to its corresponding endpoint. For each type \(T\) outside \(S\), choose \(j\in T\). All types disjoint from \(S\cup T\) are counted in capacity \(j\), as are the singleton types of \(S\), with disjoint contributions. Their total weight is at most \(1-b\). Thus \(D_{S,c}\le(1-b)H_i<3M(1-b)\), a contradiction. The minimal-dimensional maximizing violation therefore uses only singletons.

## 2. Singleton optimization

Let \(r,d\) be the counts of red and blue singleton types, respectively. Average two weights of the same color: their sum is preserved, their affected capacities become their average, and their contribution to \(P\) has form \(A+B(u+v)+Cuv\) with \(C\ge0\). At a maximizing vector minimizing the sum of squared singleton weights, the weights within each color are equal; the averaging remains feasible and would strictly decrease the squared sum if unequal.

If \(r=0\) then \(P=0\); for \(d=0\), fewer than three red types also give zero, otherwise \(P\le4\binom r3/(r-1)^3=2r(r-2)/(3(r-1)^2)<1\).

Now \(r,d\ge1\). Let \(x,y\) be total red and blue weights and \(q=1/r\). Capacities give \(0\le x\le1\), \(y\le1-x+qx\) and \((1-1/d)y\le1-x\). Counting triples by their red multiplicity,
\[
P=4(1-1/d)xy^2+(8/3)(1-q)x^2y+(2/3)(1-q)(1-2q)x^3.
\]
For \(r=1\) the repeated-red terms vanish; for \(r\ge2\) they have nonnegative coefficients. Substitution of the two bounds on \(y\) yields
\[
P\le F(x,q)=4x(1-x)^2+(4/3)(2+q)x^2(1-x)+(2/3)(1+q-2q^2)x^3.
\]
For \(r=1\), \(F=4x(1-x)\le1\). For \(r\ge3\), use \(q\le1/3\) and \(1+q-2q^2\le9/8\) to bound \(F\le Q=4x-(44/9)x^2+(59/36)x^3\). Set \(z=7x-4\le3\). Then
\[
36\cdot343(1-Q)=60-32z+(524-59z)z^2\ge60-32z+347z^2>0
\]
by the negative discriminant.

For \(r=2\),
\[
3(1-F(x,1/2))=(1-2x)(2x^2-6x+3).
\]
This is nonnegative on \([0,1/2]\cup[2/3,1]\). On the remaining interval, if \(d\ge3\), the blue capacity gives \(y\le \frac32(1-x)\). Substituting into the original expression (first using \((1-1/d)y\le1-x\)) yields \(P\le2x(1-x)(3-2x)\le1\) since \(x\ge1/2\) and \(x(1-x)\le1/4\). If \(d\le2\), use \(1-1/d\le1/2\) and \(y\le1-x/2\), giving \(P\le2x-(2/3)x^2-x^3/6\). This polynomial is increasing on \([0,1]\) and equals \(80/81\) at \(x=2/3\). This exhausts the singleton cases, contradicting \(M>1\) and proving the weighted inequality.

## 3. Application to the set family

Fix one edge \(E\in\mathcal F\) and charge each valid four-set equally to its members in \(E\). Fix \(x\in E\); enumerate the edges avoiding \(x\) as \(F_1,\dots,F_m\). Their intersection is empty by transversal number three, and there are at least two. For each vertex \(y\ne x\) let \(S_y=\{j:y\notin F_j\}\ne\varnothing\), color red when \(y\in E\), blue otherwise, give it weight \(1/k\), and aggregate equal types. Each capacity is at most 1 since the vertices counted there lie in \(F_j\). If \(\{x,y,z,u\}\) is valid, each \(F_j\) contains at least two among \(y,z,u\); hence their omitted-edge sets are pairwise disjoint. At least one of these three vertices is red. If there are \(r\) red vertices among them, the charge to \(x\) is \(1/(1+r)=h_r/16\). Every valid triple is counted in the weighted polynomial times \(k^3/16\); extra triples may only increase it. Thus the charge to \(x\) is at most \(k^3/16\). Summing over \(k\) vertices gives \(k^4/16\).

For a lower bound take four disjoint clusters of size \(\lfloor k/2\rfloor\) and six edges given by their pairwise unions; if \(k\) is odd, add a separate private point to each edge. Any two vertices miss some edge: two cluster vertices cover at most five edges; a cluster vertex and a private point at most four; two private points at most two. Three points from different clusters meet every edge. The transversal number is exactly three, and every choice of one point from each cluster is a valid four-set, giving the lower bound. Finally the conjectured coefficient \(\binom{h+2}4/h^4=(1+2/h)(1-1/h^2)/24\) equals \(1/16\) at \(h=2\), \(5/81<1/16\) at \(h=3\), and decreases thereafter (derivative sign \(-2h^2+2h+6\)). The result therefore establishes the asserted asymptotic coefficient for \(p=i=2\).

## 4. Reusable observation

For weighted blow-ups of a base family of transversal number \(i+1\), any valid \((p,i)\)-cover uses distinct cluster labels. Indeed if the support has at most \(i\) labels an edge avoids all of them. Otherwise if any label repeats, choose \(i\) distinct labels including that one. Their total multiplicity is at least \(i+1\); an edge avoiding all \(i\) labels meets the multiset in at most \(p-1\) elements. This observation applies when edges consist of full clusters; if edges are padded by private points, treat each padding point as its own base label. The general weighted problem with arbitrary \(p,i\) remains unresolved.
