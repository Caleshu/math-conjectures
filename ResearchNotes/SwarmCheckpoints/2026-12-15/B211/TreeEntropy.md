# A two-choice graph and an entropy bound for arbitrary colorings

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let T be the exponent labels of 1 through 211 in L=Z^47. Let N≥15
and let M_N be the number of proper colorings of the box [1,N]^47
using a fixed palette with 212 elements. It suffices even to test
rainbowness of every translate of T and −T contained in the box.

If M_N>0, then

    log₂ M_N ≤ (N−14)^47 log₂(33)/113
                  + (N^47−(N−14)^47) log₂(212).

In particular the entropy per site has limsup less than 0.045 bits
for any sequence of larger colorable boxes. Here entropy per site
means log₂ M_N divided by N^47. This necessary condition does not
prove nonexistence. A periodic example could have zero entropy.

## Lists giving a graph

Choose a prime p with 105<p≤211 and put e=t_p and S=T∖{e}.
Only e has a nonzero coordinate on this axis. Write C for a coloring,
F(y)=C(y+e), and L(y) for the pair of colors absent from y+S.
Then F(y) is one of this pair, and the other color is the one
missing from y+T, written H_+(y).

At a point x, consider the 210 edges

    L(x−s),      s∈S,

of a multigraph on the 211 colors other than C(x). Indeed x is in
every x−s+S. These edges have no loops. Parallel copies are treated
as distinct. Orient each edge towards the endpoint F(x−s). All
chosen endpoints are different since x+e−T is rainbow. This also
shows the one unchosen vertex is precisely H_−(x+e), where H_−(z)
denotes the missing color on z−T. All tests used here are contained
in x+S−S and x+e−S, including x itself.

The graph is thus a disjoint union of one tree (possibly an isolated
vertex) and some connected components with one cycle each. Indeed
each component has at most as many edges as vertices and the total
deficit is one. On a tree the orientation is uniquely determined by
the unchosen vertex, called the root. All arrows point away from the
root. On a component with one cycle the arrows run around the cycle
in one of its two directions and outwards elsewhere, as is seen by
successively stripping the leaves. A pair of parallel edges is a
cycle of length two.

This is an exact description of the orientations at one x subject
to the distinct endpoint requirement. It does not guarantee that the
orientations can be chosen consistently across different x. The
opposite endpoints H_+(x−s) are distinct precisely if the outdegrees
are at most one. Thus the tree must be a path rooted at an end or
a single vertex, and all other components must be bare cycles, for
the opposite endpoints to be distinct. In particular the local
orientation argument alone does not give properness of H_+.

## Conditional entropy on a tree

In any random orientation of such a graph with the distinct endpoint
requirement, write D_i for the choice at edge i. Fix a set I of k≥1
edges. With H denoting entropy in bits,

    Σ_(i∈I) H(D_i | all D_j with j≠i) ≤ log₂(1/r),
    where 0<r<1 and (1−r)^k=r.                             (1)

The graph is fixed for this assertion. There need be no independence
among the choices. Edges outside the tree have conditional entropy
zero, since their orientations are determined by the others in the
same component. Two root choices in the tree can differ in just
one oriented edge only when the roots are the two ends of that edge.
This follows by considering the path between the roots.

For every tree vertex v let p_v be its marginal probability of being
the root. For a selected tree edge uv, its conditional entropy is at
most

    f(p_u,p_v) = (p_u+p_v) H₂(p_u/(p_u+p_v)),

with value zero at (0,0), where H₂ is binary entropy. In fact,
conditioning on all the other choices also determines whether the
root lies in {u,v}. The conditional entropy outside this event
vanishes, and inside it dropping the other conditioning gives the
bound.

The selected tree edges form a forest. On a component with l≤k
edges, l≥1, define r_l by (1−r_l)^l=r_l, so r_l≥r. Put
q_(v,i)=(1−r_l)^a for each vertex v and incident edge i, where
a is the number of vertices cut off from v on deleting i from this
component. At any vertex the sum of these exponents is l, so
the product of the q's is (1−r_l)^l=r_l.
At the two ends u,v of any edge i the exponents add to l+1 and
both lie between 1 and l. By convexity,

    q_(u,i)+q_(v,i) ≤ (1−r_l)+(1−r_l)^l=1.

The entropy bound by cross entropy, or concavity of the logarithm,
gives

    f(p_u,p_v) ≤ −p_u log₂ q_(u,i) − p_v log₂ q_(v,i).

Summing over i charges each nonisolated vertex v at most
p_v log₂(1/r_l)≤p_v log₂(1/r). This proves (1).

## Ordering a finite box

Use the uniform distribution on the M_N valid colorings. Denote
the values of C on x+S−S by B_x and let D_(x,s)=F(x−s). Conditional
on B_x the graph is fixed. The conclusion (1) is valid under further
conditioning on B_x, by applying it separately for every value of B_x.

Let I be a subset of k points of S, each of which is the unique
minimum of some real linear form on S. For any s in I choose such
a form, and order the box by increasing p-coordinate and within
each layer by increasing value of this form, breaking ties arbitrarily.
For every x with all coordinates between 8 and N−7, the site
x+e−s appears after B_x, since B_x is in the preceding layer.
It also appears after all the other x+e−t with t∈S, since s is
the unique minimizer. All these sites are in the box.

Use the entropy chain rule in this ordering. The term for x+e−s
is bounded above by the entropy of D_(x,s) conditioned on B_x and
all D_(x,t) with t≠s. Every remaining term is at most log₂(212).
For the chosen s the indicated sites are distinct as x varies.
Sum the resulting inequality for log₂ M_N over s in I. The orders
were different but the conditional entropies on the right use
the same random coloring. Applying (1) for every interior x yields

    k log₂ M_N ≤ (N−14)^47 log₂(1/r)
                     + k (N^47−(N−14)^47) log₂(212).

## A choice of 113 exposed labels

The following witnesses use maxima, which give minima on negating
the linear forms. A weight at a prime is applied linearly to its
exponent. When weights are unspecified they can be taken to be
large negative numbers, excluding labels involving those primes.

For every prime q from 17 to 103, give its axis a sufficiently
large positive weight so only its own block competes. As q²>211,
we may choose any exposed cofactor among 1 through b=floor(211/q).
Use the following lists.

    b     number of q    exposed cofactors used
    2          8         1 2
    3          4         1 2 3
    4          2         1 3 4
    5          2         1 3 4 5
    6          1         1 3 4 5 6
    7          1         1 3 4 5 6 7
    9          1         1 5 7 8 9
    11         1         1 5 7 8 9 10 11
    12         1         1 5 7 8 9 10 11 12

The label 1 and the largest powers of each prime are exposed by
using negative weights or just one positive weight. For 6 in the
listed rows give 2,3 weights 1,2. For 10 give 2,5 weights 1,4.
For 12 give 2,3 weights 1,3/2. This supplies 73 labels. Each of the
19 singleton primes left in S is exposed by its own axis.

For the remaining 21 labels, here are explicit maximizing weights.
Use the listed primes in the order indicated.

* 1 is exposed as before. For 128 and 81 use the axes 2 and 3.
  For 192 and 162 use weights (1,3/2) and (1,2) on 2,3.
* 125 uses the axis 5. For 200 use (1,5/2) on 2,5, and for 135
  use (1,5/4) on 3,5.
* For 49,147,196 use a large weight on 7 and expose respectively
  1,3,4 among its square cofactors. For 7·25 and 7·27 give 5 or
  3 respectively weight 1 and 7 weight 3/2. For 7·30 give 2,3,5
  their natural logarithms and give 7 the weight log(29/4).
* For q=11 and q=13 use the q axis for q². To expose q·15 give
  3,5 weights 2,3 and q weight 19/4. To expose q·16 give 2 weight
  1 and q weight 15/4. For 11·18 give 2,3 weights 1,2 and 11
  weight 19/4.

Thus k=113. The positive root r satisfies r>1/33 because
32^113>33^112. This proves the stated bound.
