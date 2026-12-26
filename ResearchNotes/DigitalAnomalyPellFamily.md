# An elementary Pell family for every nonsquare rational fractional part

This is a shorter verification of the existing [November 30, 2026 result](./DigitalAnomalyFractions.md), not a new resolution or claim of priority. For the definition, see [Samer Seraj, Diophantine Analysis of a Digital Anomaly](https://arxiv.org/html/2512.06056v1#S4). Credit [Shivam Patel's earlier special case at fractional part 1/2](https://mathdb.com/p/d3f63a2e1844/the-conjecture-on-digital-anomalies-with-exponent-two).

**Theorem.** Given a rational $r=p/q$ in lowest terms with $0<p<q$, the equation $x/y=y+x/B^2$ with $B\le x<B^2$ has solutions with $x/B^2=r$ if and only if $r$ is not a rational square. Every such nonsquare occurs in infinitely many bases.

Proof. If $x=rB^2$ were a rational square, the positive integer $x$ would be an integer square; but $y^2<x=y^2+ry<(y+1)^2$, impossible.

Conversely, $pq^3=q^4r$ is a nonsquare positive integer. For any positive Pell solution $u^2-pq^3v^2=1$, set
$$
B=pquv,\quad y=(pqv)^2,\quad x=pB^2/q.
$$
Then $x/B=p^2uv\ge1$, $x/B^2=p/q<1$, and $x/y=(p/q)u^2=y+p/q$. All numbers are integers since $q\mid B$. Pell's theorem gives infinitely many positive solutions with increasing $B$. For instance, with $p=1,q=3,u=26,v=5$ this yields $50700/225=225+1/3$ in base 390. The base-204 anomaly is the $r=1/2$ case.

AI-assisted, independently checked mathematical proof; no claim of priority or external refereeing. The global higher-digit question is not resolved.
