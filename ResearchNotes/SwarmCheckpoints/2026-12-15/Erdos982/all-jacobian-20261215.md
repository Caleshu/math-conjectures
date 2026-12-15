# Logarithmically many infinitesimal parameters for the whole polygon

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof draft, 15 December 2026, for [Erdős 982](https://www.erdosproblems.com/982). This extends the conclusion of tie-jacobian-20261215.md from a dense subconfiguration to **all vertices** of a potential maximum counterexample. The new argument uses only noncollinearity and local counting. It does not require the proposed large-order theorem.

## 1. Setup

Let \(P\) be \(n\ge3\) different points in the plane, no three collinear. Assume
\[
                  D_i<\lfloor n/2\rfloor\qquad(i\in P),             \tag{1}
\]
where \(D_i\) is the number of distinct distances to the other points. Use the Jacobian \(J\) of all equations \(|p_i-p_j|^2-|p_i-p_k|^2=0\) for actual isosceles triples \(i;j,k\), once per pin and unordered target pair. Divide rows by 2. Let \(h\) be its real kernel dimension.

**Theorem.** One has
\[
                       h\le 108+9\log n.                            \tag{2}
\]
Here and below \(\log\) denotes the natural logarithm. With the large-subset estimate of tie-jacobian-20261215.md one has the sharper bound
\[
                       h\le 58+9\log(n/6)\quad(n\ge24).             \tag{3}
\]
After putting two prescribed points at \((0,0),(1,0)\), subtract four from these nullities. A field degree bound for the full configuration follows in all-recovery-20261215.md. A polygon with very few motions could still be a counterexample.

At a row \(r=i;j,k\) put \(m_r\) equal to the size of the actual distance class at \(i\) containing the two targets, \(w_r=2/m_r\). The nonzero two-component blocks of this row are
\[
        c_{ri}=p_k-p_j,\qquad c_{rj}=p_j-p_i,\qquad c_{rk}=p_i-p_k .
\]
The weight of all equations with pin \(i\) is \(n-1-D_i\ge\lceil n/2\rceil\). The weight at one specified target with one specified pin is less than two. If the blocks at the pin are restricted to one line of directions, the possible target pairs are disjoint. They are paired by reflection in one line through the pin. In particular their total weight is at most the number of available targets divided by two.

## 2. A lower bound on weight outside a direction

For each point \(i\), let \(t_i\) be the total weight of all rows touching it in any role, and
\[
         b_i=\min_{\ell}\sum_{r:\ c_{ri}\notin \ell}w_r ,
\]
with \(\ell\) ranging over one-dimensional linear subspaces and absent blocks treated as zero. Then \(t_i\ge n/2\) and \(b_i\ge1\), the latter by considering the pin role alone. For any set \(A\) of \(k\) points,
\[
                         \sum_{i\in A} b_i\ge k(k-2)/2.             \tag{4}
\]

Indeed choose minimizing lines at the points of \(A\), and count rows with pin in \(A\), of weight at least \(kn/2\) in total. A row in a direction outside the chosen line at its pin or at one of its targets in \(A\) is counted by some \(b_i\). Of the others, those with both targets outside \(A\) weigh at most \(k(n-k)/2\) by reflection. Finally for a target in \(A\) with its block on the chosen line only one pin is possible, by no three collinear. At that pin the restriction to its chosen direction allows only one partner for the target, with row weight at most 1. This adds at most \(k\) and proves (4).

For the numbers from any \(k\)-point subset we consequently have
\[
  \sum \frac1{b_i}\ \le\ H(k):=
       \begin{cases}
          k & (k\le4),\\
          4+\log((k-1)/3)& (k\ge5).
       \end{cases}                                                 \tag{5}
\]
In increasing order the prefix sums dominate those of the sequence \(1,1,1,1,7/2,9/2,\ldots\), whose term for \(j\ge5\) is \(j-3/2\). For any \(x\), the sum of \((x-b_i)_+\) is the maximum over prefixes of the prefix length times \(x\) minus its sum. This proves (5) by integrating against \(2/x^3\) for \(x>0\), since the integral for a single number is its reciprocal. The tail comparison is the midpoint bound \(1/(j-3/2)\le\int_{j-2}^{j-1}dx/x\).

## 3. A general rank estimate

This part may use just a selection of the rows and of the point blocks. A retained point block may be restricted to variations on a fixed line, in which case it has dimension one. Ignore zero rows. Keep the original weights and class sizes. Suppose each retained block has full local rank \(d_i=1\) or 2. For each block independently choose a random basis of its linear functionals from the rows, with any prescribed distribution on these bases. Write \(p_{ir}\) for the inclusion probability of row \(r\) in this choice, and \(\alpha_r=\sum_i p_{ir}\). For the resulting matrix \(M\),
\[
       \dim\ker M\ \le\ 3\sum_r\frac{\alpha_r^2}{w_r}
                       \ \le\ 9\sum_{i,r}\frac{p_{ir}^2}{w_r}.      \tag{6}
\]
The last inequality uses at most three blocks per row.

Here is a proof including the scaling argument. First give positive probability to every possible basis at each point by a small perturbation. A complete basis choice gives a vector \(b\) of row occurrence counts. Its expectation \(\alpha\) lies in the relative interior of the convex hull of these finitely many vectors. For row variables \(x_r\), minimize
\[
  F(x)=\sum_i\log\det\left(\sum_r e^{x_r}c_{ri}^Tc_{ri}\right)
                                    -\alpha\cdot x ,
\]
where \(c\) now denotes the retained or restricted blocks. The product of determinants expands as a positive sum of exponentials \(e^{b\cdot x}\) over choices, by the minors formula. The objective is invariant along the orthogonal complement of the span of the \(b-\alpha\). On the unit sphere of that span the maximum of \((b-\alpha)\cdot x\) is uniformly positive by strict positivity of all the probabilities and compactness. Therefore the minimum exists, including the trivial zero-dimensional case.

Scale row \(r\) by \(e^{x_r/2}\) at the minimum and apply the inverse square root of the displayed positive definite matrix to each point block on the right. Write \(v_{ri}\) for the resulting blocks and \(V\) for the full rescaled matrix. Then \(\sum_r v_{ri}^T v_{ri}=I_{d_i}\), and the zero gradient gives \(\sum_i |v_{ri}|^2=\alpha_r\). In particular \(G=V^TV\) has identity diagonal blocks.

For a pair \(i,j\) in row \(r\) let \(\gamma_{r,ij}\) be \(1/(m_r-1)\) if one is the pin and \(1/2\) otherwise. Over rows at a fixed pair these weights sum to at most 3. There are two possible pin roles of weight at most one each, and a pair of targets has at most two witnesses. Cauchy–Schwarz therefore gives
\[
            \|G_{ij}\|_F^2\le
               3\sum_r\frac{|v_{ri}|^2|v_{rj}|^2}{\gamma_{r,ij}}
                \qquad(i\ne j)
\]
with only shared rows in the sum. At one row put \(t=w_r\), let \(y\) be the proportion of \(\alpha_r\) on its two target blocks, allowing zero for omitted blocks. In the sum over unordered pairs the contribution of that row, after extracting \(3\alpha_r^2/w_r\), is at most
\[
              (2-t)y(1-y)+t y^2/2\le1/2 .
\]
The expression is affine in \(0\le t\le1\) and both endpoints satisfy the bound. Consequently the squared Frobenius norm of \(G-I\) is at most \(3\sum_r\alpha_r^2/w_r\). It is at least the nullity, by the eigenvalues at zero of \(G\). All transformations preserve rank. Let the small perturbation tend to zero in this numerical estimate to prove (6).

For a one-dimensional block of total weight \(t_i\) on nonzero functionals, choose a row proportionally to its weight. The cost \(\sum_r p_{ir}^2/w_r\) is \(1/t_i\). For a two-dimensional block of total nonzero weight \(t_i\) and minimum off-line weight \(b_i>0\), the cost can be taken at most
\[
                    \frac4{t_i}+\frac1{b_i},\qquad
                  \text{and also at most }\frac4{b_i}.             \tag{7}
\]
If every line has at most half the weight, partition the unit circle of circumference one into intervals of lengths \(w_r/t_i\), keeping parallel classes contiguous. A uniform position and its antipode give two independent rows almost surely, with probabilities \(2w_r/t_i\) and cost \(4/t_i\). If one line has more than half the weight, choose one row on that line and one off it, proportionally on each part. The cost is \(1/(t_i-b_i)+1/b_i\le2/t_i+1/b_i\) in this case.

## 4. Application

Use (6) and (7) on the original matrix. The bounds \(t_i\ge n/2\) and (5) give
\[
                          h\le9(8+H(n)),
\]
which implies (2).

For (3), use the subset \(S\) of size \(s>n/2\) given by case 2 of tie-jacobian-20261215.md. The hypothesis there holds by (1). The restrictions to \(S\) of all motions span at most 22 dimensions. Consider the kernel of this restriction, so that \(S\) stays fixed. At each remaining pin at least two targets in \(S\) have equal distances, since \(D_i<s\). Hence the velocity there is restricted to a line or is zero. Fix such a line at each remaining point, even when the velocity has to vanish. In the resulting scalar-column matrix on points outside \(S\), the total weight of nonzero rows at \(i\) is at least the original \(b_i\), since just one direction of two-component functionals can annihilate this chosen line. The one-dimensional version of (6) bounds the remaining freedom by \(9H(n-s)\). This gives (3) because \(H(n-s)\le4+\log(n/6)\) for \(n\ge24\).

The four-dimensional space of infinitesimal translations, rotations and uniform scalings maps bijectively to the two velocities at any two prescribed distinct points. Thus fixing them removes exactly four kernel dimensions, as asserted in §1.

These arguments do not claim that an infinitesimal motion integrates to a continuous deformation. The converse use, that derivations must satisfy the linearized equations, is valid. The full recovery and field calculation are given separately.
