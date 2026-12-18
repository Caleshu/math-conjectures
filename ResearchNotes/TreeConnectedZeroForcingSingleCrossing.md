# Connected zero forcing polynomials can cross twice

This answers [Mukherjee and Ray, Problem 6.3](https://arxiv.org/html/2611.10985v3#S6) negatively, even if one may interchange the two trees. The ordered question was removed in [v4](https://arxiv.org/html/2611.10985v4#S6). There are examples on every number of vertices $n\ge8$. This does not concern unimodality of an individual polynomial or ordinary (not necessarily connected) zero forcing.

Write $z_T(k)$ for the number of $k$-element connected zero forcing sets. A blue vertex with a unique white neighbor can turn that neighbor blue. A connected zero forcing set induces a connected subgraph and eventually turns the whole tree blue.

The literal ordered version was [already refuted by True Turing](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Graph/ZeroForcing/ConnectedForcingCrossingRefutation.html) using the four-vertex path and star. Our result is the stronger orientation-independent obstruction: even interchanging the trees cannot give a single crossing. This note is not counted as a new resolution of the printed question.

## Two trees of order $n$

* $A_n$: Start with a path on $n-5$ vertices. At its left endpoint attach new pendant paths of lengths $1,1$; at its right endpoint attach new pendant paths of lengths $1,2$.
* $B_n$: Start with a single center and attach five pendant paths of lengths $1,1,1,1,n-5$.

A path of length $j$ here adds $j$ new vertices, so each tree has $n$ vertices; they have four and five leaves respectively.

## Counting

A connected zero forcing set of a tree must initially contain every vertex of degree at least three. Otherwise all initially blue vertices lie in one component of the tree with that vertex deleted. The other components remain white until the first force into one of them; that force would have to come from the deleted vertex, which has at least two still-white neighbors, a contradiction. Thus for $A_n$ the entire original path is initially blue, by connectedness, and for $B_n$ the center is initially blue.

On each attached path, the initially blue vertices form a prefix, possibly empty. Every nonempty prefix can be extended to the leaf by forcing along that path. At each attachment vertex at most one prefix can be empty: with two empty prefixes the vertex cannot initiate a force into either, whereas with at most one, it can start the last path after the others are blue. These conditions therefore characterize the sets being counted.

Count omissions (white vertices at time zero) with variable $y$. At the two short paths on the left of $A_n$, the local omission polynomial is $1+2y$. At the paths of lengths $1,2$ on the right it is $1+2y+2y^2$: the two ways to omit two vertices are to leave the long path empty or to omit the final vertex on each path. The choices are independent. Hence
$$
\sum_{j\ge0}z_{A_n}(n-j)y^j=(1+2y)(1+2y+2y^2)=1+4y+6y^2+4y^3.
$$

For $B_n$, with $1\le j\le n-5$, there are five ways to omit $j$ vertices: omit all $j$ from the end of the long path, or omit one of the four short paths and omit $j-1$ from the end of the long path. No larger omission is possible. Consequently
$$
\sum_{j\ge0}z_{B_n}(n-j)y^j=1+5(y+y^2+\cdots+y^{n-5}).
$$

At sizes $n-3,n-2,n-1$, the coefficients are respectively $(4,6,4)$ for $A_n$ and $(5,5,5)$ for $B_n$. The difference has signs $-,+,-$, ruling out a single crossing in either direction. This is a written proof; direct enumeration of the initially blue sets for $n=8$ independently matched both polynomials.
