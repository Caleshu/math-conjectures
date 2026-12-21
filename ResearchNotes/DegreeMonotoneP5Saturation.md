# Exact degree-monotone path saturation for five vertices

**Full answer to the four remaining residue classes asked in §5 of [Ranđelović, arXiv:2612.26514v1](https://arxiv.org/html/2612.26514v1#S5).** Let $h(n,5)$ denote the least number of edges of a graph with no path on five distinct vertices whose degrees are nondecreasing, but such that every nonedge insertion creates one (using the new degrees). A complete proof is in the [five-page LaTeX article](DegreeMonotoneP5Saturation.tex); [reproducible exact checker](check-dm5-saturation.js).

For every $t\ge1$:

| $r$ in $n=6t+r$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $h(n,5)$ | $7t$ | $7t+2$ | $7t+4$ | $7t+5$ | $7t+6$ | $7t+7$ |

**Exception:** $h(9,5)=11$ rather than 12. For $1\le n\le4$, $h(n,5)=\binom n2$; $h(5,5)=9$.

The first two residue classes are Ranđelović's earlier results. [Davoodi, arXiv:2612.23384v1](https://arxiv.org/html/2612.23384v1#S3) proved the lower bound $\lceil7n/6\rceil$ for $n>4$ (his threshold $q=4$ forbids a path on five vertices). We improve it by one in the four remaining classes except at nine, and attain the bound.

## Lower bound mechanism

Classify saturated graphs with defect $\delta=6m-7n\le4$ on $n\ge6$ vertices. Using the known structural restrictions of Davoodi (Lemma 2.2) / Ranđelović (Lemmas 6–7), first exclude a leaf. A leaf at the unique maximum forces each other high vertex to have a strictly higher neighbour; inserting an edge to the endpoint of a degree-two pair excludes all such pairs. Charge singleton contributions and the leaf to high-degree vertices, forcing either defect at least five or a nonsaturating insertion for maximum degree four.

With minimum degree two, write $B=\{v:d(v)\ge3\}$, $F=G[B]$, $b_v=d_F(v)$ and $s_v,p_v$ the singleton and paired degree-two neighbour counts. The exact charge is
$$\delta=\sum_{v\in B}(2d(v)-7+b_v+s_v/2)
=\sum_{v\in B}(5d(v)/2-7+(b_v-p_v)/2).$$
A cubic vertex with just one high neighbour cannot have one paired and one singleton neighbour: insertion from its paired neighbour to its high neighbour fails.

If a vertex of degree at least four exists, every cubic vertex has at least one high neighbour and its weight is nonnegative. A high vertex with a paired neighbour forces the unique maximum, has at most two paired neighbours, and if defect is at most four must have degree four. The charge and insertion restrictions force exactly two other cubic vertices and six degree-two vertices; the only numerical possibility is $(n,m)=(9,11)$. If no high vertex has a paired neighbour, the defect is at least five.

If every high vertex is cubic, each component of $F$ is a $K_4$, a triangle, a star, a singleton or an edge. Two vertices that cannot be the end of a four-vertex degree-monotone path must be adjacent. Thus at most one component has such a short vertex. Component charges, parity of the number of cubic vertices, and exclusion of a singleton joining two corners of the same triangle leave only weight-zero edge components, so $\delta=0$ and $6\mid n$.

At the ceiling $\lceil7n/6\rceil$, the four remaining residues have defects 4,3,2,1 respectively; therefore only nine can attain the ceiling. This establishes all lower bounds. See the article for the detailed insertion arguments and each component charge.

## Explicit upper certificates

Let $D$ be the two paths $a,p,q,b$ and $a,r,s,b$. The following lists are undirected edges.

| Block | (vertices, edges) | Edges |
|---|---|---|
| H | (6,7) | D + ab |
| E | (9,11) | D + ua,ub,ux,uy,xy |
| R | (8,11) | ab,bx,xc,cy,yd,dz,za,ua,ub,uc,ud |
| T | (9,12) | ab,bc,ca,de,ef,fd,ax,xd,by,ye,cz,zf |
| L | (11,14) | D + ua,ub,uc,ud,cx,dx,cy,dy |
| K | (4,6) | complete K4 |

Every listed block and every union H+H, H+R, H+T, H+K, H+L passes the exact saturation test. All 473 nonedge insertions were replayed using recomputed degrees and exhaustive paths of five distinct vertices. This implies any disjoint union of copies of H and at most one of R,T,K,L is saturated: any missing edge is within one or between two blocks, where the same certified path appears. This is not a general disjoint-union property.

For residues 2,3,4,5 the upper constructions are respectively R+(t−1)H, T+(t−1)H, K+tH, L+(t−1)H. The exceptional nine-vertex block E attains 11 edges and is not asserted compatible with H. Exhaustion of all 1024 labelled graphs at n=5 gives minimum nine, with ten labelled extremizers.

AI-assisted written proof with exact finite certificates, independently audited; not Lean-formalized or human-refereed. The underlying problem and earlier results are credited to Caro–Lauri–Zarb, Ranđelović and Davoodi. No priority claim.
