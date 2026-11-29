# Single-path obstruction at the sharp hypercube threshold

In each \(Q_n\), \(n\ge4\), there is a single path of \(2n-2\) edges that cannot extend to a Hamiltonian cycle even though every vertex has at least two locally permissible incident edges. An edge is locally permissible if prescribed or if neither endpoint already has prescribed degree two. (For the local count at internal vertices, their two prescribed edges suffice.) Dvořák's result guarantees extension for any path of at most \(2n-3\) edges; see https://epubs.siam.org/doi/10.1137/S0895480103432805 . The sharpness for general linear forests is known, including the standard local-degree obstruction. Priority for the more restrictive single-path/no-local-degree-dead-end construction is not established.

Let \(e_1,\ldots,e_n\) be the coordinate unit vectors. Prescribe the simple path
\[
e_1,\ e_1+e_2,\ e_2,\ e_2+e_3,\ e_3,\ldots,\ e_{n-1}+e_n,\ e_n.
\]
Every transition flips one bit and the vertices are distinct. The \(2n-2\) edges saturate every neighbor of the origin except \(e_1,e_n\). Thus any Hamiltonian extension must join the origin to both endpoints, closing a proper cycle on \(2n<2^n\) vertices. There is no extension.

For the local check, each internal path vertex already has its two path edges. Each endpoint also has its edge to the origin, and the origin has its two forced edges. Any remaining even vertex can lose edges only to saturated unit vectors; unless it is the origin it has at most two such neighbors, both possible only at Hamming weight two. Any remaining odd vertex can lose edges only to consecutive-coordinate pairs; its weight must be three for this to happen, and among a triple of coordinates at most two pairs are consecutive. Each remaining vertex therefore has at least \(n-2\ge2\) permissible edges. In \(Q_4\), the path is \(1,3,2,6,4,12,8\) in binary-integer notation, and it realizes the unique no-local-block orbit of nonextendable single six-edge paths in the previous classification.
