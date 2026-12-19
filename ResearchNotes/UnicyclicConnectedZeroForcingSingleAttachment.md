# Unicyclic connected zero forcing at a single attachment vertex

[Problem 6.6 of Mukherjee and Ray, arXiv:2611.10985v4](https://arxiv.org/html/2611.10985v4#S6) asks whether connected zero forcing polynomials of unicyclic graphs are always unimodal. Here is a full result for one class, and a sharp counterexample to the stronger log-concavity property asked about in v2.

**Theorem.** Attach a rooted tree to a cycle of length $c$ by identifying its root with one cycle vertex $v$. The connected zero forcing polynomial is unimodal. It is log-concave except exactly when the attachment is a path rooted at an endpoint, with $L\ge2$ vertices off the cycle and $c\ge5$. Among all connected simple unicyclic graphs, the smallest order of a non-log-concave example is seven.

A zero forcing set starts blue and repeatedly colors the unique white neighbor of a blue vertex until all vertices are blue. It is a *connected* zero forcing set when its initial induced subgraph is connected. Write $Z(x)$ for the generating polynomial of these sets by cardinality.

## Which cycle vertices can start blue?

There must be at least two initially blue cycle vertices. If only one is blue (possibly after a force from the attachment), it cannot force onto the cycle because both of its cycle neighbors are white, and no other part of the attachment can reach the cycle. The initially blue cycle vertices form either the whole cycle or one proper arc. A proper arc containing $v$ has at least one endpoint other than $v$; that endpoint can force around the missing arc, which has no attachments. If a proper arc omits $v$, nothing in the attachment starts blue. Both endpoints can fill the bare cycle vertices on their respective sides of $v$, and then one can force $v$. Once $v$ is blue, the attachment with no other initial seeds is forced precisely when the attachment is an endpoint-rooted path (including the trivial path): a first branching vertex would have two white children and no other means to reach them.

## Path attachments

Let $A_c=\sum_{k=2}^{c-1}kx^k+x^c$. There are exactly $k$ arcs of order $k<c$ containing $v$ and $c-k$ missing it. With $v$ selected, any initial prefix of the pendant path is allowed; otherwise the prefix is empty. Thus
$$
Z(x)= (1+x+\cdots+x^L)A_c(x)+\sum_{k=2}^{c-1}(c-k)x^k.
$$
For $a_j=[x^j]A_c$ (zero outside its support), the coefficient differences $[x^k]Z-[x^{k-1}]Z$ are $k-1-a_{k-L-1}$ for $3\le k<c$ and $-a_{k-L-1}$ for $k\ge c$. The former are nonnegative because $a_j\le j$ for $j\ge0$ and $k-L-1\le k-1$. So $c-1$ is a mode.

When $c\ge5$ and $L\ge2$, the coefficients in degrees $2,3,4$ are $c,c+2,c+5$, and $(c+2)^2-c(c+5)=4-c<0$. In the remaining cases log-concavity follows from the coefficient lists: for $L=0$ they are the constant $c$ through degree $c-1$, then $1$; for $L=1$ and $c\ge4$ they are $c$, then the consecutive integers $c+2$ through $2c-2$, then $c,1$. For $c=3$ the nonzero coefficients are a plateau of $3$ followed by $1$; for $c=4$ and $L\ge2$ they are $4$, a plateau of $6$, then $4,1$. In the list for $L=1$, the only joins that need checking apart from consecutive integers and the end are at $c+2$ and $2c-2$; the first satisfies $(c+2)^2\ge c(c+3)$ when there is a next integer, and the last satisfies $(2c-2)^2\ge (2c-3)c$ (for $c=4$ it is the sole middle coefficient). At the following $c$, one has $c^2\ge2c-2$.

## Other rooted attachments

Now every valid arc contains $v$. Let $F_v(x)$ count the connected selections in the attachment that contain $v$, including its weight $x$, and can force the rest of the attachment with the cycle already blue. Coloring the cycle first is legitimate by the arc argument; conversely any successful combined forcing must allow the attachment to be forced with the cycle already blue. Hence $Z=A_cF_v/x$.

The selected set must contain every vertex whose descendant subtree is not an endpoint-rooted path, as well as $v$. Indeed, if a whole descendant subtree is initially omitted, its only possible source of blue vertices is its parent edge; starting down that edge cannot pass a branch with two white children. Connectedness implies that if its root is omitted, so is its entire subtree. These mandatory vertices form a connected core, and the remaining subtrees are pendant path arms. At each core vertex independently, choose a prefix of each arm, with at most one prefix empty. Two empty prefixes block any force into either, while colored prefixes can extend independently and the core vertex can then initiate its single remaining arm. This describes $F_v$ as a monomial times the product of local arm polynomials.

For zero or one arm the local factor is $1$ or a string of ones. For two arms it is the connected forcing polynomial of a path with the interior vertex required, divided by $x$; see [Lemma 4.3](https://arxiv.org/html/2611.10985v4#S4). For three or more it is the connected forcing polynomial of a starlike tree, divided by $x$; the center is mandatory, so the usual polynomial already counts precisely the required sets. Its log-concavity is proved in the same section of Mukherjee and Ray. Thus all local factors, and $A_c$, are log-concave without internal zeros. Convolution preserves this property (equivalently, multiply their nonnegative order-two Toeplitz matrices and apply Cauchy–Binet). So $Z$ is log-concave in this case.

## Smallest counterexample to log-concavity

Take $c=5$, $L=2$. The formula gives $(5,7,10,8,5,1)$ in degrees $2$ through $7$, and $7^2<5\cdot10$. To certify minimal order, [the companion checker](check_unicyclic_connected_zero_forcing.py) enumerates every $n$-edge subset of the complete graph for each $3\le n\le6$, keeps the connected graphs, and tries every nonempty starting set. A connected $n$-vertex graph with $n$ edges is unicyclic, so this search covers the full smaller-order domain. The respective labeled graph counts are $1,15,222,3660$; none fails log-concavity. The checker also independently verifies the seven-vertex polynomial.

## One leaf: all coefficientwise extrema

**Theorem.** Fix an order $n\ge4$. Among connected unicyclic graphs with exactly one leaf, the triangle with a pendant path has the unique least polynomial in coefficientwise order. The maximal polynomials are precisely the cycle-with-path graphs whose cycle lengths run from $\min(n-1,\lfloor(n+2)/2\rfloor+1)$ to $n-1$, inclusive. In particular there is a greatest polynomial exactly for $4\le n\le6$.

Indeed, exactly one path can leave the unique cycle, and there is no branching off the cycle, since each off-cycle branch terminates in a leaf. Let $c$ be the cycle length, $L=n-c$, and $a_d(c)$ the coefficient of $x^d$. The path formula above gives
$$
a_d(c)=\begin{cases}
c+\displaystyle\sum_{j=\max(2,d-L)}^{d-1}j,&2\le d<c,\\
1+\displaystyle\sum_{j=\max(2,d-L)}^{c-1}j,&c\le d\le n,
\end{cases}
$$
where empty sums are zero. For $c=3$ this gives $3$ for $2\le d<n$ and $1$ for $d=n$. Every $c\ge4$ has $a_d(c)\ge c$ for $2\le d<n$: in the second line the summation includes $c-1$. This proves the least claim.

If $c<n-1$, increasing $c$ by one decreases $L$ by one. For $2\le d<c$, the difference is $1$ when $d-L<2$ and $1-(d-L)$ otherwise. For $c\le d\le n$, it is $c$ when $d-L<2$ and $c-(d-L)$ otherwise: at $d=c$ the constant increases by $c$; above $c$ the upper summation limit adds the term $c$. Hence when $c\le L+2$, the larger cycle strictly dominates (the degree-two coefficient increases).

If $c\ge L+3$, choose $d=L+2<c$. For any larger cycle $c+u\le n-1$, the coefficient difference at this degree is $u-(2+3+\cdots+(u+1))<0$: since $u\le L-1$, each removed term lies in the original sum. Smaller cycles cannot dominate either, since $a_2(c)=c$. This proves the maximal list including the endpoint $c=n-1$. The list has just one element exactly for $n\le6$.

## Triangle with a path at each vertex

Attach a path with $L_i$ off-cycle vertices to vertex $i$ of a triangle for $i=1,2,3$; trivial paths are allowed. Let $A_i=1+x+\cdots+x^{L_i}$ and let $k$ count the nontrivial paths. If all three cycle vertices are selected, every choice of three prefixes works. If just two are selected, any prefixes work unless both selected vertices have nontrivial paths with empty prefixes. In that excluded case neither endpoint can force into the cycle or start its own path. Otherwise an endpoint with no remaining uncolored path neighbor (after extending any colored prefix) forces the third vertex; the paths then finish. Consequently
$$
Z(x)/x^2=x A_1A_2A_3+A_1A_2+A_1A_3+A_2A_3-\binom{k}{2}.
$$
The positive part is the connected forcing polynomial of the starlike tree with three leg lengths $L_i+1$, divided by $x^3$: the center is mandatory, and one chooses positive prefixes on at least two legs. By [Mukherjee and Ray, §4](https://arxiv.org/html/2611.10985v4#S4), it is log-concave with no internal zeros. Subtracting $\binom{k}{2}$ from the constant coefficient weakens the only affected log-concavity inequality and leaves the constant positive or zero. Thus $Z$ is log-concave. This does not cover arbitrary rooted trees at the three vertices.

Direct forcing agrees with these formulas for all 55 one-leaf graphs through order 13 and all 53 unordered triangle path-length triples with total off-cycle order at most nine. Direct polynomial comparison also agrees with the one-leaf maximal list through order 150. The arguments above are independent of these finite checks.

## Relation to prior work

[True Turing's general polynomial formula](https://www.trureturing.org/research/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial/) and [nine-vertex log-concavity counterexample](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Graph/ZeroForcing/UnicyclicLogConcavityRefutation.html) predate this note. This note gives a unimodality and log-concavity classification for one attachment vertex, and sharpens the least order for non-log-concavity to seven. It does not show or refute unimodality for arbitrary unicyclic graphs. The distinct [coefficientwise extrema obstruction](UnicyclicConnectedZeroForcingExtrema.md) concerns comparing different graphs.
