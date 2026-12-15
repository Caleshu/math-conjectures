# All dilations and individual components of a 106-label row

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use the setting of OrdinarySplit.md with p=53. In particular
R is free of finite rank, S and E in R have sizes 106 and 105,
and W=pR, V=R/W. There is a binary f on R tiling with S and
packing with E. Its profiles on W are zero or have mean 1/2
on a common sequence of boxes. Write Y for the active residues
and use bars for images in V. We have

    Σ_s 1_Y(z+s̄)=2,           Σ_e 1_Y(z+ē)≤2,          |Y|=|V|/p.

Join the two active endpoints at every S base point, counting
labels separately. Call this graph G. Join also the active pairs
at E base points to get G'. These graphs need not be connected.

## Components are stable under every nonzero dilation

For k nonzero modulo p define G_k by replacing S by kS. Each such
sum still equals two, by Fourier inversion and conjugacy of
nontrivial p-th roots at a given frequency. All G_k have exactly
the same connected components as G.

Indeed for a component D of G the sum of 1_D over the labels s̄ at
each translate is zero in characteristic two. Squaring the operator,
and repeating, proves the same statement with 2^i S. These are
all nonzero dilates, since 2^13=30 and 2^26=−1 modulo 53 and
2^4≠1. Thus every G_k edge stays in a component of G, and reversing
the roles proves the assertion. In particular on any line parallel
to a nonzero difference of S all its Y points, if any, are in one
G component.

## Signs on the vertices

Let D be a component of G, or of G'. There exist a character χ
of R of two-power order and a function u supported on D taking
two-power root values there, with a common scalar times signs
on each G component. If s,t are distinct labels of S, k≠0
and y,y' in D satisfy y'−y=k(t̄−s̄), then

    χ(s) u(y) + χ(t) u(y') = 0.                                    (1)

For a component of G', this also holds for E in place of S at k=1.
In particular if χ(s),χ(t) are neither equal nor opposite, no
such pair in D is possible for S at any k. If they are equal, every
line in the corresponding nonzero direction has at most two D
points and their signs must differ. If they are opposite, the
signs on that line in D must agree.

To prove the assertion, take the common translation limit used
in OrdinarySplit.md, giving exact complements along all relevant
edges. The original active set Y is retained for the graph even
if some profiles become constant in the limit. Express the signs
of the limiting profiles in D along a spanning tree as
ε_y b(w+v_y) using one sign function b on W, with ε_y=±1.
This works also for constant b. With lifts l_y to R, each edge
condition is

    b(w+s+v_y−l_y−t−v_(y')+l_(y')) = −ε_y ε_(y') b(w).

Extend the sign character of the subgroup of these translations
to a two-power character χ of R by the Smith basis argument in
OrdinarySplit.md. Define u(y)=ε_y χ(v_y−l_y). This gives (1)
at k=1 on every relevant edge. In particular

    Σ_s χ(s) u(z+s̄)=0      for every z.

On taking Fourier transforms, apply to each equation an automorphism
raising p-th roots to their k-th powers and fixing the two-power
roots. This is possible by coprimality. The result is the Fourier
transform of the same equation with k s̄ replacing s̄. Exactly two
terms occur at active bases, so (1) follows. Using also −k interchanges
the labels s,t at y,y'. Hence χ(s)/χ(t) is 1 or −1 and the ratio
of u values is a sign on each G edge. For G' an E edge can in
principle change the scalar between two different G components.
The argument at −k was for S only.

## Balanced character when the profile has the extra equation

If a spanning-tree root profile has centered sign satisfying

    Σ_s b(w+p s)=0,

one may additionally require Σ_s χ(s)=0. Indeed apply the bounded
integer lemma of PrimeFrequency.md at the prime two to the sign
function b=2f_0−1 on W. Include the displayed equation and all
finitely many translation sign equations from the graph. This
supplies a two-power character on W satisfying all equations.
Extend to R, possible again by a Smith basis. Its values on p s
sum to zero, so its values on s sum to zero by conjugating the
two-power roots since p is odd.

This extra hypothesis holds for the ordinary profiles in
TwoPrimePeriod.md, where the equation persists under the limit.
For odd |D| the conclusion also follows without the extra hypothesis,
since Σ u(y) reduces modulo a prime above two to the odd number
|D| and is thus nonzero.

## Consequences of one compatible character

If one two-power χ works at once in (1) on all G components,
form u on all of Y by putting these component choices together.
It reduces to 1_Y modulo a prime above two. The parity argument
of OrdinarySplit.md through the line count applies unchanged.
Thus χ takes opposite values on every active S pair, including
every pair active under any simultaneous nonzero dilation.
Now u is constant on each G component. The two halves of S formed
by choosing either sign from each antipodal pair both tile with Y.

In particular this applies if G' is connected. If G is connected
as well, the same χ takes opposite values on all active E pairs,
as in OrdinarySplit.md. More generally, if G' is connected then
the same conclusion holds on E pairs whose difference in V is
zero or is a scalar multiple of a nonzero S difference. All such
pairs are internal to G components. If this covers every active
E pair, the full conclusion of OrdinarySplit.md follows.

No assertion of global compatibility or of connectivity is made
for arbitrary f. The hypothesis on means of nonzero profiles also
remains in force.
