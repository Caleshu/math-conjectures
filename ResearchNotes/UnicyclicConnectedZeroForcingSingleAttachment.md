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

## Relation to prior work

[True Turing's general polynomial formula](https://www.trureturing.org/research/mukherjee-ray-2026-unicyclic-connected-zero-forcing-polynomial/) and [nine-vertex log-concavity counterexample](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Graph/ZeroForcing/UnicyclicLogConcavityRefutation.html) predate this note. This note gives a unimodality and log-concavity classification for one attachment vertex, and sharpens the least order for non-log-concavity to seven. It does not show or refute unimodality for arbitrary unicyclic graphs. The distinct [coefficientwise extrema obstruction](UnicyclicConnectedZeroForcingExtrema.md) concerns comparing different graphs.
