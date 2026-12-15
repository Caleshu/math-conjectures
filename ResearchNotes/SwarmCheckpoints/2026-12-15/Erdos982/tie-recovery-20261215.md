# Exact recovery from a small subset of vertices

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private extension of tie-jacobian-20261215.md for [Erdős 982](https://www.erdosproblems.com/982), 15 December 2026. The statement uses the actual tie pattern as data.

## 1. Statement

Take either set \(S\) of size \(s\) in §1 of tie-jacobian-20261215.md. In particular the set selected in case 2 must maximize the potential in §3 of that note.

There is a set of at most \(14\sqrt s\) vertices from which all other coordinates are recovered in **two rounds by rational operations**. In each round the only rules are as follows.
* Two nonparallel perpendicular bisectors of known pairs determine an unknown pin.
* Three different known pins and, for each of them, a known target tied with the unknown one determine the unknown target.

Consequently after normalizing two chosen vertices to \((0,0),(1,0)\), all real coordinates are defined over a field of degree at most
\[
                  162^{28\sqrt s}<2^{206\sqrt s}                     \tag{1}
\]
over a field generated over \(\mathbb Q\) by at most **18 individual normalized real coordinates**. One may take the minimum with the earlier \(2^{2s-4}\) bound. There is no assertion here that those generators are rational, or that every prescribed tie pattern has a realization.

## 2. Many independent pairs for each vertex

We can take all vertices for the recovery claim when \(s\le196\). Otherwise fix \(u\in S\). Let \(a=s-1-D_S(u)\) be the weight at \(u\) as pin, with the weights \(2/m\) of the preceding draft. Let \(c\) count other pins where \(u\) is a member of a nonsingleton class. Then
\[
              a+c=R(S)-R(S\setminus\{u\})>3s/4 .
\]
Indeed deleting \(u\) removes exactly one repetition at each such pin. In case 1 use minimality to get at least \(s\). In case 2 apply (5) of the previous draft at \(b=s-1\), giving a strict lower bound of \(ds/2+(s-1)/2+2\) with \(1/2\le d\le2/3\).

**If \(c\ge5s/28\)**, take for each such pin \(i\) one partner \(j\ne u\) of \(u\) and form the pair \(\{i,j\}\), oriented from \(i\). The graph on \(S\setminus\{u\}\) has outdegree at most one and indegree at most two, the latter by the perpendicular bisector of \(u,j\). There can be opposite orientations on the same underlying pair. Each component of the resulting multigraph has at most one cycle, possibly a cycle of length two, and maximum degree at most three. It has an edge colouring with three colours. Colour a cycle first and then the trees hanging from it, or start at any vertex of a tree component, always giving child edges different unused colours at their parent. The largest colour class is a matching of size at least \(5s/84\). Any three sampled edges in it give the second recovery rule at \(u\). The three different centres are noncollinear. Solving three linear equations for \((x_u,y_u,q_u)\), where \(q_u=x_u^2+y_u^2\), is sufficient.

**If \(c<5s/28\)**, then \(a>4s/7\). Group the bases at pin \(u\) according to parallelism. Each direction has total weight at most \((s-1)/2\) by reflection as in (4) of the preceding draft. Split the directions into two groups, each of weight at least \(s/14\). Indeed if one direction is this heavy, take it alone and all the rest on the other side. If none is that heavy, stop adding directions just when reaching \(s/14\).

In each group there is a matching of size at least \(s/28\). Within any one \(m\)-target class the bases in this group form a subgraph of the complete graph. Number its available vertices by distinct residues modulo \(m\) and partition the edges by the sum of the endpoint residues. Each sum gives a matching, so a largest matching has size at least the total number of those edges divided by \(m\), half their weight. Take the union of these choices across the disjoint classes. One fully sampled edge in each of the two groups suffices to apply the first rule. The two matchings do not have to be disjoint from one another.

## 3. Sampling and the second round

Independently select each vertex with probability \(\rho=12/\sqrt{s}<1\), giving an initial set \(A\). An edge is sampled if both endpoints are selected. For each fixed matching these events are independent with probability \(\rho^2\). We bound the probability that a particular vertex cannot be recovered from \(A\) in the first round.

In the first case of §2, the mean number of sampled matching edges is \(\mu\ge60/7\). For a binomial variable of parameters \(k,z\) with \(\mu=kz\ge6\), the probability of at most two hits is at most
\[
                          e^{-\mu}(1+\mu+\mu^2/2).
\]
For \(j=0,1,2\), bound the \(j\)-term using \(\binom kjz^j\le\mu^j/j!\) and \((1-z)^{k-j}\le e^{-\mu}\). The latter follows from \(\log(1-z)\le-z-z^2/2\) and \(j(1+z/2)\le3\le\mu/2\). The resulting bound decreases with \(\mu\), and is below \(1/80\) at \(60/7\). In the second case of §2, a union bound for the two matchings gives at most
\[
                             2e^{-36/7}<1/80 .
\]
These numerical comparisons can for instance use the first 21 terms of the exponential series at positive arguments.

The expected number of vertices left unknown after one round is at most \(s/80\). The probability of at least \(s/28\) unknown vertices is at most \(28/80\). On the other hand, \(|A|\) has mean \(12\sqrt s\) and variance at most that much. The probability it exceeds \(14\sqrt s\) is at most \(3/\sqrt s\) by Chebyshev. The two bounds sum to less than 1.

Take a sample with neither failure. If \(b<s/28\) vertices remain unknown, the first case of §2 at any such vertex retains more than \(5s/28-3s/28=s/14\) pairs with both ends known, using the maximum degree three. These pairs have distinct pins by construction, hence at least three different known centres. In the second case each group retains an edge of its matching, because each unknown vertex can destroy at most one edge of that matching. This proves the two-round claim.

## 4. Field degree

Enlarge the initial set by the two vertices used for normalization, if necessary. The number of unfixed initial scalar coordinates is at most \(28\sqrt s\). All reconstructions are rational over these coordinates, with denominators nonzero at the given point.

Here are degree details. In the first round, the two coordinates of each new point have a common denominator of degree at most two and numerators of degree at most three. For the first rule this follows by Cramer's rule with two linear coefficient rows and quadratic right sides. For the second rule use the three equations
\[
       q_u-2p_i\cdot p_u=|p_j|^2-2p_i\cdot p_j .
\]
The column of \(q_u\) consists of ones, so the same degree bounds hold for the two position coordinates.

If inputs have pairs of numerators and a common denominator of degree at most \(D\), the first rule uses two equations of degree at most \(4D\) in the coefficients and right sides after clearing the squared denominators of two known points. Thus outputs have degrees at most \(8D\). For the second rule each of the three equations above can be cleared by a first power of the denominator of \(p_i\) and the square of that of \(p_j\), giving degrees at most \(3D\) for the entries and \(9D\) for the determinants. Hence after the second round all outputs have degree at most 27. Clear the squares of the three point denominators in each original tie equation. The resulting polynomials on the initial coordinates have degree at most \(6\cdot27=162\).

The normalized Jacobian nullity on the initial variables after substitution is the same as before elimination. In each reconstruction the relevant linear system is nonsingular, and its differential uniquely determines the two output variations from the inputs, using the differential of \(q_u\) as well in the second rule. Every motion of the full system therefore equals the derivative of the reconstruction applied to its initial coordinates. Conversely a motion annihilating all the substituted equations extends by that derivative to a motion of the full system by the chain rule. Clearing the denominators does not affect these kernels at the specified zero.

Consequently the remaining nullity is at most 18. Freeze as many further scalar coordinates as this nullity, and take a nonsingular square minor on the others. The same derivation and isolated-root argument as in §6 of tie-jacobian-20261215.md gives (1), since \(28\log_2(162)<206\). All equalities needed for the reconstruction are exact. No continuity under approximation of the original field of coordinates is assumed.
