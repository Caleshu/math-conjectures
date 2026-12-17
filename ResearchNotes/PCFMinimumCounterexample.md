# A smallest degree-four PCF counterexample has no two-edge cut

**Status: reduction, not a solution.** The degree-four case of [Caro, Petruševski and Škrekovski, Conjecture 6.4](https://arxiv.org/html/2203.01088#S6.Thmconjecture4) asks for a proper five-coloring in which each nonisolated vertex sees a color exactly once among its neighbors. It suffices to prove this for 3-edge-connected graphs with all degrees three or four. No priority claim is made.

Work with a counterexample of minimum order among all simple graphs of maximum degree at most four, using a palette of five colors. It is connected: otherwise color its components separately.

## Adding one neighbor

For a multiset of at most three colored neighbors, at most one color of an added neighbor makes the new multiset have no singleton. If there are at least two singleton colors, an addition leaves one of them unique. If there is exactly one, only repeating it can spoil it. If there are none, the initial multiset is empty or uses just one color, so at most that color is forbidden. Any forbidden color therefore already occurs locally and, in a proper partial graph coloring, differs from the vertex's own color.

A leaf can be deleted and restored using this observation. If a degree-two vertex $x$ has neighbors $u,v$, delete $x$ and add the edge $uv$ if it is absent. The smaller graph still has maximum degree at most four, and its proper conflict-free five-coloring gives different colors to $u,v$. Remove the added edge if necessary. Color $x$ avoiding the colors of $u,v$ and the at most one forbidden addition at each endpoint. There are at most four exclusions, and $x$ itself sees two distinct colors. Thus the smallest counterexample has minimum degree at least three.

## Joining the two shores of a cut

Suppose a partition into two nonempty shores has one or two crossing edges. Color both induced shores separately by minimality. We keep the left coloring and permute the five colors on the right.

If the crossing edges have distinct endpoints (including the one-edge case), consider the edge $uv$ with $u$ left and $v$ right. Let $c_u,c_v$ be their colors and $b_u,b_v$ their forbidden additions when these exist. A permutation $\pi$ must satisfy $\pi(c_v)\ne c_u,b_u$ and $\pi(b_v)\ne c_u$, omitting undefined conditions. For right colors as rows and left colors as columns, this forbids at most three entries in the permutation matrix and at most two per row or column; in particular $b_v\ne c_v$ when defined. With two crossing edges, the total is at most six and the row and column maxima are at most four. Hall failure on $r$ rows would require at least $r(6-r)$ forbidden entries. For $2\le r\le4$ this exceeds six, and $r=1$ or $r=5$ would force an empty row or column. Thus an allowed permutation exists.

Now suppose both crossing edges meet a left vertex $x$, with right endpoints $y,z$. Since $y,z$ each receive one crossing edge, choose a preimage for the color of $x$ outside the set consisting of their two original colors and their at most two forbidden additions. This fixes properness across the cut and the two right endpoints' singleton conditions. The four remaining colors may still be permuted freely. The neighbors of $x$ inside its shore number one or two by the minimum and maximum degree bounds.

* If there is one internal neighbor of color $a$, a common color of $y,z$ can be sent away from $a$. If $y,z$ have different colors, a singleton always remains in the resulting triple.
* If there are two internal neighbors, their colors $a,b$ are distinct by the conflict-free condition in the left shore. Equal colors of $y,z$ leave at least one of $a,b$ unique. For distinct colors on $y,z$, choose distinct images whose pair is not $\{a,b\}$.

All vertices retain the required conditions, a contradiction. The argument is symmetric if the common endpoint lies on the right. Consequently the smallest counterexample is 3-edge-connected. It is also 2-vertex-connected: if a cut vertex of degree at most four separated two or more components, one component would receive at most two edges from it, yielding an excluded edge cut.

These arguments reduce the full degree-four question to 3-edge-connected graphs of degrees three and four. They do not give a five-coloring of every graph in that class.
