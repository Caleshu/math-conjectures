# Degree-four lucky labeling: a parity criterion and its limit

A lucky labeling assigns each vertex $1$ or $2$ and requires different open-neighborhood sums at the ends of every edge. The general bipartite case of the [lucky-labeling conjecture](https://www.sciencedirect.com/science/article/pii/S0020019009002117) is not resolved here. Let $G=(X,Y)$ be a finite simple bipartite graph with degrees in $X$ at most four. No degree bound is imposed on $Y$.

Construct the loopless multigraph $H$ on $X$ by replacing each degree-two vertex in $Y$ with an edge between its neighbors. Parallel edges are allowed. A sufficient condition is that each nontrivial component of $H$ satisfies at least one of the following:

1. The number of vertices of $G$-degree two or four is even.
2. It has a vertex $r$ of $G$-degree at most two such that removing $r$ leaves it connected.
3. It has such a removable vertex with $d_G(r)=d_H(r)=3$.
4. It has such a removable vertex of $G$-degree four with at least two incident $H$-edges and no degree-three neighbor in $Y$.

**Proof.** Label $X$ by 2, $Y$ by 1 initially. For each selected edge of $H$, change its corresponding label in $Y$ to 2. At $x$ with selected degree $t$, the new sum is $d_G(x)+t$. All sums in $Y$ are even, so at vertices of $G$-degree two, three or four, prescribe respectively odd, even and odd selected parity. Prescribe even parity at degree one. On each connected component, a spanning-tree leaf elimination realizes every prescription if their parity sum is even, or else realizes all but the root.

In item 2 choose a spanning tree where the root $r$ is a leaf. Its selected degree is at most one. A degree-one vertex has sum at most two, and its only possible collision, with a degree-one neighbor in $Y$, is avoided by keeping that neighbor labeled 1. A degree-two vertex with selected degree at most one is safe unless its sum is 2 and it has a degree-one neighbor in $Y$; in that case flip that private neighbor's label to make the sum 3. For items 3 and 4 use item 1 if the parity sum is even; otherwise select, respectively, all three or exactly two edges at $r$. Its sum becomes 6, safe because it has no degree-three neighbor in $Y$. After deleting $r$ the residual prescribed parities have even sum, so they are realizable. For isolated vertices of $H$, degrees one and two are handled as above; degree three has odd sum, and degree four cannot have a degree-two neighbor in $Y$. Changing a private leaf of $Y$ affects only its one neighbor's sum. This proves the criterion.

**Why the fixed side cannot suffice.** On $X=\{a,b,c,p,q,r,s\}$ take the five neighborhoods in $Y$ to be $u=ab$, $v=ac$, $w=abp$, $z=bcq$, $h=acrs$. Labeling all of $X$ by 2 makes the sums at $u,v,w,z,h$ equal to 4, 4, 6, 6, 8. Consequently the sums at $a,b,c$ would all have to be odd: each even possibility within its range is forbidden by some neighbor. Writing the $Y$ labels as $1+\epsilon_y$, this forces parity 1 on $\epsilon_u+\epsilon_v+\epsilon_w+\epsilon_h$, and parity 0 on both $\epsilon_u+\epsilon_w+\epsilon_z$ and $\epsilon_v+\epsilon_z+\epsilon_h$. Each variable appears twice, contradicting their odd total. Nevertheless the opposite constant assignment ($X$ labeled 1, $Y$ labeled 2) is lucky, so this is not a counterexample to lucky labeling. A direct check of all 4,096 assignments gave no fixed-$X=2$ solutions and 439 unrestricted solutions.

Astra supplied the obstruction and parity construction; the note records the corrected sufficient conditions. The full one-sided degree-four question remains unresolved.
