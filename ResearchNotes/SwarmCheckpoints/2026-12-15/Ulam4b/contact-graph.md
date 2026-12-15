# A projected graph for the fourth-delay case

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary note. Use odd b≥7, M=b+2, h=b+1, C=2h, T=2b²+b−2, D={2,M,C,T}. Take f as in four-delay.md. No periodicity of f is used. Put

    W=T−M=2b²−4,     r=W/2−h,     a=(b−1)/2.

For a nonnegative sum index n, make a bipartite graph with two copies of every p∈[0,n] with f_p=1. Denote the copies by R_p and B_p. Join R_p and B_q when p+q=n−d for some d∈D. Give this edge label d.

## Terminals

At each copy of p<n the degree equals the number of active inputs at n−p. Thus the degree is one exactly when f_{n−p}=1. At p=n the degree is zero. In particular a distinct pair p+q=n with p,q>0 gives exactly four terminals (degree-one vertices), including R_p and B_q. When p=0 and q=n there are just two terminals from the pair. A diagonal coincidence contributes two more terminals for n>0. An arbitrary vertex of odd degree other than a terminal has degree three.

This graph tests the unordered question without discarding the two symmetric orientations of any pair. In particular a terminal does not force a second unordered pair by itself.

## Projection

On the integer plane with coordinates (k,z) use the projection

    i=W k + b z.

Since b is odd, gcd(W,b)=1. Every i occurs, and two lifts differ by an integer multiple of (b,−W). Place R_p at i=p and B_q at i=n−M−q. The four labels move from a red lift to a blue lift by

    2   (0,−1)
    M   (0,0)
    C   (0,1)
    T   (1,0).

Reverse both signs on a reversed edge. Projected components are connected subsets of the square grid on the cylinder with the stated identification. Distinct components have disjoint projections. In fact at the same site all red copies agree and all blue copies agree, and if both colors occur they are joined by the M edge. Unit horizontal and vertical grid edges can meet only along the same segment or at a common vertex.

For any lift of a path let Z be its total signed z increment and J its total signed k increment. Its length is at least |J|+|Z|. In particular a closed walk with nonzero displacement has length at least W+b+1. Indeed its displacement is a nonzero multiple of (b,−W), and its length is even whereas W+b is odd. If no closed walk in a component has nonzero displacement, selecting one lift of any vertex yields a unique consistent lift of that whole component by following paths.

## A forced distance

Suppose p+q=n with f_p=f_q=1. When b≡3 modulo 4, every path from R_p to B_q has length at least

    r + a + 1 = b²−(b+5)/2.                                     (1)

To see this, the required displacement satisfies WJ+bZ=−M. Its solutions are

    (J,Z)=(−a,r)+j(b,−W),    j any integer,

as b r=a W−M. The minimum of |J|+|Z| is attained at j=0. Both coordinates separately have smallest magnitude there. For b≡3 modulo 4 the minimum is even and the length must be odd. For general odd b the sharp statement using this argument is that the length is at least the least odd integer ≥r+a.

In particular for the exceptional case b=2^m−1, m≥3, terminals from a single oriented coincidence cannot be paired by any short alternating path in the input graph. A component containing both must have at least r+a+2 vertices, since a shortest path has no repeated vertex. This is a lower bound on distinct vertices even in the presence of many cycles.

## A necessary alternative at a putative counterexample

Let b≡3 modulo 4, n>4T, and suppose that exactly one distinct pair p<q occurs and that 0<p. Write s(i) for the residue of i times the inverse of b modulo W and measure distances on that cycle of length W.

* If R_p and B_q occur in one component, that component has the size bound just proved. The same holds for R_q and B_p.
* Any path between R_p and R_q has length at least the cyclic distance between s(p) and s(q). The analogous bound holds on the blue side. A path joining R_p to B_p has length at least the cyclic distance from s(2p) to s(n−M), and similarly for q. Any connection to a diagonal terminal, when present, is subject to the same two coordinate rules, using the actual indices of its two ends.
* In a component with just one terminal there must be a vertex of degree three, by the handshaking identity. The component also contains a cycle. A finite tree with an edge has at least two leaves.

These conclusions apply separately to every component. They allow small components with a single terminal and a branch of degree three. A finite cycle can have zero displacement. Thus there is no deduction here that paths joining opposite terminals have to exist.

## Exact plane equations

For use in checking possible extensions, set

    U(k,z)=f_{Wk+bz},        V(k,z)=f_{n−M−Wk−bz}.

Writing P=W/2+h and H=h/2 gives bP=HW+M. With E the indicator of sum one, the scalar equations are

    U(k−H,z+P)=E(U(k,z−1),U(k,z),U(k,z+1),U(k−1,z)),
    V(k+H,z−P)=E(V(k,z−1),V(k,z),V(k,z+1),V(k+1,z)).

Each requires a positive output index. The identity of the two copies along (b,−W) is essential. The shift (−H,P) applied twice is equivalent to (−1,C). At a nonnegative index i=Wk+bz≤n a coincidence is U(k,z)V(k+H,z−P)=1. Consequently all scalar indices, including the full long step, occur in a single pair of arrays. Retaining only the projected degree constraints loses the two plane equations.
