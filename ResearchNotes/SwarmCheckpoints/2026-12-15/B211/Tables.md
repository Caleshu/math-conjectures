# A finite necessary test via all multiplication tables

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let L,T,t_i be as in LocalPairs.md. The following applies to any
independent set of upper box density at least 1/212 and, in an exact
average form, to every 212-coloring. There is no assumption of
equivariance, period or a fixed missing label.

Take a translation-invariant probability measure from the orbit
closure of an independent set as in LocalGroup.md. Let f be its
indicator and δ=E f(0)≥1/212. The missing indicator h at x is one
when x−T has no hit. Its mean is β=1−211δ≤δ. Use
P=Σ_i τ_(t_i), so h=1−P* f. With probability one all requirements
below hold at all translates. For x with f(x)=1 define an array

    R_x(i,j;k,r) = f(x+t_i+t_j−t_k−t_r).

For fixed r, make a multiplication table with entries i,j, writing
k when R_x(i,j;k,r)=1 and leaving a blank otherwise. Each row and
column is injective on its defined entries since distinct outputs
or duplicate outputs there would yield two neighboring hits. The
table is symmetric and its r row and column give the identity.
If ij=kr then this entry is forced. For r=1 the table extends
ordinary multiplication on all input pairs with product at most 211.

All such tables are coupled. An entry depends only on the reduced
ratio ij/(kr), is one for ratio one, and otherwise can be one only
if this ratio has maximum reduced numerator or denominator above
211. Two ratios selected at x obey the same separation test on their
quotient. These tests include both signs of each candidate exponent
difference, without requiring that selection at x be symmetric
under negation.

## Exact blank counts

The number of blanks in row i of the table with anchor r is

    b_(r,i)(x) = P h(x+t_i−t_r).

Indeed at fixed i,j,r the possible outputs k test the whole clique
x+t_i+t_j−t_r−T. By invariance and the identity for h we have

    E[f(x) b_(r,i)(x)]
       = E[(1−h(x)) h(x+t_i−t_r)]
       = β−E[h(x) h(x+t_i−t_r)].

In particular conditional on a hit at x, the expectation is at most
one in every row and zero in row r. The whole table therefore has
expected number of blanks at most 210. This gives a finite necessary
condition for the independent set. Equality of the expectations
in every nondiagonal row forces β=δ=1/212 and the missing indicator
itself independent on every translate. That case implies the lifted
tiling of MissingLift.md, since then P h≤1−f and equality holds
almost surely by the means.

For an entire coloring use an invariant measure from its orbit
closure, define h_c for each color, and at each x use the tables
for the color C(x). Summing the unconditioned equality over colors
gives exactly

    E b_(r,i) = 1−Pr(H_-(x)=H_-(x+t_i−t_r)),

where H_- is the color missing on x−T. Hence summing all anchors,

    E Σ_(r,i) b_(r,i) = 211·210
       − E Σ_c k_c(x)(k_c(x)−1),

where k_c(x) counts H_-(x+t_i)=c. Equality at 211·210 means
the missing color is proper almost surely. In particular a finite
lower bound on the total blanks of every feasible anchored
collection strictly above 211·210 would exclude a 212-coloring.
A bound of 211·210 itself would reduce the problem to the lifted
tiling. Neither such lower bound has been established here.

## An alternative finite formulation

Let M be the product set {ij: i,j≤211} and D_m the set of labels
i for which m/i is another integral label. Its cardinality is the
number of ordered representations of m. Write R(m,n) for the value
of the array on products m,n. For fixed m, the D_n with R(m,n)=1
are pairwise disjoint. They include D_m. Define

    d_m=211−Σ_n |D_n| R(m,n).

Then at a given x the total number of blanks in all the tables is
Σ_m |D_m| d_m. In particular d_m is odd precisely when the number
of selected square products n in that row is even. The same
disjointness applies with the two products reversed. The array of
conditional expectations E[R(m,n) | f(x)=1] is symmetric because
two-point correlations are symmetric, even though an individual
array need not be. It equals the corresponding joint hit correlation
at t_m−t_n divided by δ, extending t to exponent vectors of products.

All definitions involve only the finite set T+T−T−T at each x.
This is an exact reduction of the stated necessary conditions,
not a sufficient test that arrays extend to a coloring.
