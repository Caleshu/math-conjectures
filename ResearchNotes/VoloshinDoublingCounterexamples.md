# Counterexamples to the chromatic-number equality for recursively doubled Voloshin triple systems

**Result (21 December 2026).** For every integer $h\ge 11$, there exists a recursively doubled Steiner triple system of order $2^h-1$ whose admissible colour counts are exactly $h-1,h$. Thus the 2002 conjecture, restated as Problem 2 in [Gionfriddo–Voloshin, arXiv:2612.30869v1, §9](https://arxiv.org/html/2612.30869v1#S9), is false. The first order in this construction is 2047; minimality is not claimed. By their Theorem 7, there are recursively doubled systems with arbitrarily many consecutive feasible colour counts. This is an AI-assisted written proof, independently checked; neither Lean verification nor human review nor publication priority is asserted.

## 1. Setup

A Steiner triple system (STS) is a set of vertices with triples covering each pair exactly once. An admissible colouring gives each triple exactly two colours. Doubling a system on $X$ with $|X|=N-1$ adds $N$ new vertices $Y$ and a perfect matching $F_x$ on $Y$ for every $x\in X$, with the matchings partitioning the edges of $K_Y$. The new triples are $\{x,y,z\}$ for $yz\in F_x$. The resulting system has $2N-1$ vertices. We construct a doubling that preserves the original number of colours.

## 2. A sufficient allocation criterion

**Lemma.** Suppose that $t$ is positive and even, $a_i,b_i>0$ are integers $(1\le i\le r)$, and $N=t\sum_i b_i$. Suppose that an admissible colouring of an STS of order $N-1$ has distinct selected colour classes of sizes $ta_i$, possibly with further colours. If integers $m_{ij}$ for $i\ne j$ satisfy


$$
m_{ij}+m_{ji}=b_i b_j,qquad
\sum_{j\ne i}m_{ij}=a_i b_i,qquad
0\le m_{ij}\le a_i b_j,
$$

then some doubling admits an extension using exactly $tb_i$ new vertices in each selected class, and none in the other classes.

*Proof.* Write $w_i=tb_i$. First construct an edge-labelled multigraph with loops on $r$ group vertices of weights $w_i$. Each label is an old vertex, and will become one perfect matching.

Fix a selected colour $i$. For its $ta_i$ labels construct nonnegative integers $q_{xj}$ for $j\ne i$, with row sums $w_i/2$, column sums $t^2m_{ij}/2$, and entries at most $w_j/2$. To do this, distribute each column total one unit at a time down a cyclic list of the $ta_i$ rows, keeping the position in the cycle when changing columns. Their aggregate sum is $(ta_i)(w_i/2)$, hence every row has the required total. Each column entry is at most the ceiling of its mean; the mean is $tm_{ij}/(2a_i)\le w_j/2$, an integer upper bound.

For each such label $x$, insert $2q_{xj}$ edges from $i$ to $j$ and $(w_j-2q_{xj})/2$ loops at $j$, for every $j\ne i$. There are no loops of this label at $i$. For every unselected label insert $w_j/2$ loops at each group $j$. Thus each label contributes degree $w_v$ at group $v$ (loops counted twice). There are precisely $w_iw_j$ edges between distinct groups $i,j$ by the pair-sum condition. At group $i$, subtracting the cross-edge degree from the total degree $(N-1)w_i$ leaves $w_i(w_i-1)$, so there are exactly $\binom{w_i}{2}$ loops.

The following splitting argument turns this multigraph into a simple complete graph. Maintain the three invariants: each vertex $v$ has a positive integral weight $w_v$; each label has degree $w_v$ at $v$; and edge multiplicities are $w_uw_v$ between different vertices and $\binom{w_v}{2}$ loops at $v$. The weights sum to $N$. For a vertex $v$ of weight $w\ge2$, form a bipartite multigraph with the labels on the left and current weighted vertices on the right. Every incident edge-end at $v$ gives an edge from its label to its opposite endpoint; a loop gives two edges to the right-hand copy of $v$. The left degrees are $w$; the right degrees are $ww_u$ at $u\ne v$, and $w(w-1)$ at $v$. Split every right vertex into degree-$w$ copies by arbitrarily partitioning its incident edges. The resulting bipartite multigraph is $w$-regular, hence has a perfect matching: counting edges from each subset of the left side gives Hall's inequality. Move the matched edge-ends at $v$ to a new singleton vertex $v'$ and reduce $w_v$ to $w-1$. Exactly one end per label moves. Both ends of a loop cannot move, because they have the same label. Precisely $w_u$ edges move to $v'$ from each $u\ne v$, and $w-1$ loops become edges between $v,v'$. These facts preserve all three invariants (the remaining loop count is $\binom w2-(w-1)=\binom{w-1}2$). Repeat until every weight is one. The resulting graph is simple $K_N$, and every label induces a perfect matching.

Each singleton inherits the colour of its original group. A selected label of colour $i$ has only cross edges incident with group $i$, or internal edges of a group other than $i$; an unselected label has only internal edges. Hence each new triple has exactly two colours. This proves the lemma. □

## 3. Binary base systems

For $d\ge1$, take the nonzero vectors in $\mathbb F_2^d$, with triples $\{u,v,u+v\}$ for distinct nonzero $u,v$. Coordinate subspaces give the recursive chain: at each doubling, the new vectors form the nontrivial coset of the preceding subspace, and the matching labelled by old vector $x$ pairs $y$ with $y+x$. Colouring by the largest index of a nonzero coordinate is admissible with class sizes $1,2,4,\ldots,2^{d-1}$.

In fact *every* admissible colouring uses precisely $d$ colours, with these sizes. This is immediate for $d=1,2$. In a three-dimensional subspace, its seven nonzero vectors form a Fano plane. If the restricted class sizes are $s_i$, counting same-coloured pairs gives $\sum_i\binom{s_i}{2}=7$. No class has size greater than four, because the translate $u+C$ of any class $C$ by one of its members is disjoint from $C$ in the eight-element subspace (zero is outside $C$, and no monochromatic triple is allowed). If all classes had size at most three, then $\binom{s_i}{2}\le s_i$, with equality for nonempty classes only at three; equality in the total would force seven to be divisible by three. Thus some class $C$ has size four. Its complement $H$ in the eight-element subspace equals $u+C$ for any $u\in C$. Sums of two elements of $H$ are sums of two elements of $C$, so lie in $H$. Therefore $H$ is a two-dimensional subspace. Its nonzero elements form one triple with class sizes one and two. The restricted colours are ordered by sizes $1,2,4$; the sum of vectors of different colours always belongs to the larger colour (the size-four class is a coset of $H$, and the nonzero vectors of $H$ form one triple).

For $d\ge3$, this comparison defines a global strict order on colours: for two distinct colours, take any pair of representatives and choose the colour of their sum as the larger. Replacing either representative does not change the comparison since the original pair and the replacement lie in a common three-dimensional subspace. Transitivity follows by placing three representatives in one such subspace. Write the ordered global classes as $C_1,\ldots,C_k$. For $u\in C_j$, translation gives

$$
u+C_j=\{0\}\cup\bigcup_{i<j}C_i.
$$
Indeed, adding a lower-coloured vector to $u$ gives colour $j$. Conversely, adding two different members of $C_j$ cannot yield colour $j$; it cannot yield a higher colour because adding either summand back would then yield the higher colour. Consequently $|C_j|=1+\sum_{i<j}|C_i|=2^{j-1}$. Summing over $j$ gives $2^k-1=2^d-1$, hence $k=d$. □

## 4. The explicit certificate

Choose

$$
a=(8,16,32,64,128,256),\quad b=(13,18,32,65,129,255),
$$
and the matrix $M=(m_{ij})$:

$$
\begin{pmatrix}
0&78&0&13&13&0\\
156&0&96&18&18&0\\
416&480&0&96&32&0\\
832&1152&1984&0&192&0\\
1664&2304&4096&8193&0&255\\
3315&4590&8160&16575&32640&0
\end{pmatrix}.
$$
The row sums are $104,288,1024,4160,16512,65280$, i.e. $a_i b_i$. Each off-diagonal entry is nonnegative and at most $a_i b_j$, and each opposite pair sums to $b_i b_j$, by direct multiplication (also checked by the accompanying script). The sum of the $b_i$ is 512.

For any $h\ge11$, set $t=2^{h-10}$, $N=512t=2^{h-1}$. The binary base has dimension $h-1$, hence precisely $h-1$ colours. Its six largest classes have sizes $ta_i$; the remaining classes have total size $8t-1$. The allocation lemma yields an admissible colouring of the doubled system on $2^h-1$ vertices with the same $h-1$ colours. No colouring can use fewer, since it restricts to the binary base. At most one colour can be absent from the base: otherwise two new vertices of distinct absent colours belong to a triple with an old vertex and create a rainbow. Giving the entire new set one fresh colour realizes $h$ colours. Thus the feasible set is exactly $\{h-1,h\}$, proving the result.

The construction yields order 2047 at $h=11$. The direct-product and gap-preservation results in Gionfriddo–Voloshin (Theorems 3, 5, 7 and Lemma 5) applied to the $m$-fold product of this particular example give recursively doubled systems of order $2^{11m}-1$ with feasible intervals containing every integer from $10m$ to $11m$. In particular their chromatic-number difference is at least $m$. This establishes the second alternative of their dichotomy.

## References

- M. Gionfriddo and V. I. Voloshin, [On the Chromatic Spectrum and the Difference Between the Chromatic Numbers of Voloshin Triple Systems](https://arxiv.org/abs/2612.30869v1), 2026, §9 Problem 2.
- M. Gionfriddo, [Some Problems and Conjectures About Voloshin Triple Systems](https://doi.org/10.3390/math14010042), Mathematics 14 (2026), 42.
- C. Bujtás, M. Gionfriddo, E. Guardo, L. Milazzo, Zs. Tuza and V. Voloshin, [Extended Bicolorings of Steiner Triple Systems of Order 2^h−1](https://doi.org/10.11650/tjm/8042), Taiwanese J. Math. 21 (2017), 1265–1276.
- M. Gionfriddo, E. Guardo and L. Milazzo, [Extending Bicolorings for Steiner Triple Systems](https://doi.org/10.2298/AADM130827019G), Appl. Anal. Discrete Math. 7 (2013), 225–234.
