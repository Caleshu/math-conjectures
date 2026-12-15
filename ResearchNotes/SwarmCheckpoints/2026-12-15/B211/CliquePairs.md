# The clique inequality excludes every two-axis mixture

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

In addition to (1) of Delsarte.md, the equality correlation r of
an actual proper 212-coloring of L must satisfy

    Σ_(a∈T) r(x+a) ≤ 1 for every x.                            (1)

For instance take a subsequential limit of averages over growing boxes
of the indicators that the colors at y and y+x agree. This gives a
real positive definite kernel by translating finite collections of
the one-hot color vectors. Centering them at the uniform vector shows
r−1/212 positive semidefinite, and (1) holds since x+T is a clique.

**Theorem.** Restrict to the 27 axes of R in Delsarte.md. Write g,h
for their two maps into C210 and C213. No r satisfying all the above
conditions can have its restriction to those axes of the form

    r(g,h,0) = α 1_(g=0) + β 1_(h=0),     α,β≥0, α+β=1.       (2)

There is no prior assumption on the remaining 20 axes. In particular
no correlation supported there on arbitrary extensions of these two
families of characters is possible, provided its base spectrum lies
on the two coordinate axes. Indeed in that case r(g,h,0) is a sum of
a function of g and a function of h. Every nonzero g occurs in the
projection of R−R since 191>210/2, and similarly for every nonzero h.
At these differences r is zero, forcing the two summands to reach
their respective minima simultaneously by nonnegativity. This gives
exactly (2). The result concerns the two coordinate axes in the
dual group. It does not exclude all mixed frequencies.

## Proof

Realize r as inner products of unit vectors v(x) with
⟨v(x),v(y)⟩=r(y−x). Equation (2) makes the vectors identical at
identical pairs of base residues on each layer of the other 20
integer coordinates z. Those residues are jointly onto by the
images of 2 and 3. Further,

    v(g,h,z) = v(g,0,z)+v(0,h,z)−v(0,0,z),

as the squared norm of the difference vanishes by (2).
Hence r(g,h,z) is also a sum of two functions of separate residues
at every z.

Write e_i for the 20 singleton directions. Each r(g,h,e_i) vanishes
when (−g,−h) is the residue pair of a label in R. By the minimum
argument it is a sum of nonnegative functions supported respectively
on −M and −N, the omitted sets with signs reversed. Average over i
and denote the two resulting functions by F_1,F_2, of total masses
x_1,x_2. The averaging of v(g,h,z) over g,h gives a vector of
squared norm δ=α/210+β/213. Since the positive semidefinite condition
permits splitting off a common vector of squared norm 1/212, its
inner product with the averaged vector at any other z is at least
2/212−δ. Thus

    2/212−δ ≤ x_1/210 + x_2/213.                              (3)

Work with one of the two coordinates, n=210 or 213, its weight
γ=α or β and omitted set T0=M or N. Let d denote a displacement in
just this coordinate with nonzero value outside T0−T0. Use 5 or 19,
respectively, as verified by cliquecheck.py. Denote the corresponding
mass by x and the averaged function by F. Set

    Y = (1/(20√2)) Σ_i (v(0,e_i)−v(d,e_i)),

using 0 or d for the full base-residue pair. The diagonal terms in
its squared norm contribute γ/20, and all others are nonpositive.
Indeed r(0,e_i−e_j)=0 for i≠j, and r is nonnegative. Hence
‖Y‖²≤γ/20.

For every base point s on that coordinate,
⟨v(s,0),Y⟩=(F(−s)−F(d−s))/√2. These two functions have disjoint
supports. The inner products sum to zero and the Gram matrix of
the vectors v(s,0) is γI+(1−γ)J with J all ones. Consequently

    Σ_s F(s)² ≤ γ ‖Y‖² ≤ γ²/20,       x ≤ γ√(|T0|/20).          (4)

The first inequality follows by applying Cauchy–Schwarz to the
linear combination with these inner products as coefficients.

We have the additional bound x≤γ. In (1) take x in that formula
equal to −e_i. Equality holds there, since the row contains zero.
Subtract the average of the two inequalities obtained with shifts
d and −d, and average over i. For the 191 terms in R the result
is −x. Indeed each shift places the whole support of F inside the
translated row, by the choice of d. The other residue coordinate
remains in the occupied set. For the 20 singleton terms the result
is exactly 20‖Y‖². Hence 0≤−x+20‖Y‖²≤−x+γ as claimed.

Apply (4) to the first coordinate and the additional bound to the
second. Then (3) requires

    2(δ−1/212) ≥ (1−√(19/20)) α/210.

This is false at α=0 and α=1 and both sides are affine in α.
At the latter endpoint use √(19/20)<52/53. This proves the theorem.

## Why the earlier strict vector witness is insufficient

Take the kernel r_old=(1+210 times the inner product)/211 from
Vector.md. On the two base maps its weights as in (2) are
140/211 and 71/211. Away from their trivial frequencies the sum
of the 20 singleton phases is the sum of the omitted phases by
the zero-sum requirement. Average r_old at e_i+e_j−2e_2 over the
400 ordered pairs of singleton indices, where e_2 in the last term
is the prime-2 direction and repeated singleton indices are allowed.
Neither M+M nor N+N contains 2. Orthogonality of each cyclic family
therefore gives the average

    [400/211 − (140/211)·19²/210 − (71/211)·22²/213] / 400
       = −1/42200.

Thus the strict vector witness at 211 fails even entrywise
nonnegativity. The new certificate in Delsarte.md attains all the
nonnegative pairwise requirements at 212, but fails (1) by this theorem.
Run python3 cliquecheck.py for the elementary checks. Neither conclusion
implies that the full family of clique inequalities is infeasible for
other spectra.
