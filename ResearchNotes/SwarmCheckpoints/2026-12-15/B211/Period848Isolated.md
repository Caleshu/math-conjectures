# Isolated holes for equal pairs at period 848

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue Period848Generate.md. Write U={0,a,b,a+b} with a in D
of order 4,8 or 16 and b projecting nontrivially to P. These
generate G=D × P of order 848. We rule out the case with no two
of the four holes neighboring along either step. Normalize b to
have P projection one. Its order is at least 106 since the odd
order 53 was excluded by cycle counts.

Lift to the plane as in Period848Cyclic.md. Use its four finite
rectangles, successor maps α,β, orientations c and dimensions m,n.
They satisfy, for δ=αβ,

    αh−h = (2m_h+c_h−c_(αh))a + (1−c_h−c_(αh))b,
    βh−h = (c_h+c_(βh)−1)a + (2n_h−c_h+c_(βh))b,
    m_(βh)=m_h+c_(δh)−c_(βh),
    n_(αh)=n_h+c_(αh)−c_(δh),       Σ m_h n_h=211.

The commuting successors act transitively and generate a regular
group of order four. Neither is the identity by the progression
argument there. The P projection of an α-cycle shows half its
orientations equal one. Indeed its total b displacement coefficient
is a multiple of 53 of absolute value at most four.

## Two independent parities

Suppose D noncyclic. Modulo two the two steps are independent.
The a-coordinate of h plus c_h modulo two is invariant under α and
flips under β. Likewise the b-coordinate plus c_h is invariant
under β and flips under α. Thus the four holes are identified by
these bits, and α,β are two independent involutions.

Consequently c_(αh)=1−c_h. Summing the m recurrence over a β-cycle
also gives c_(βh)=1−c_h. The displacements of α² and β² therefore
give

    m_h+m_(αh) ≥ k=ord(a)/2,    n_h+n_(βh) ≥ l=ord(b)/2.

If the cyclic subgroups of a,b intersect nontrivially, then
kl≥424 by generation. Since paired heights across α differ by at
most one, the total area is at least k(l−2)>211, as k≤4 here.
If the subgroups have trivial intersection, G is the direct product
of the two step cycles. Scaling both axes by 1/2 gives the impossible
unit-square packing of RectangleComplete.md.

## Cyclic with b generating

For |a|=4 or 8 in cyclic G, b must be a generator by generation and
its nonzero projection to P. The same may hold at |a|=16. Exchange
axes for this paragraph only, so the horizontal step generates and
the vertical step has zero P projection. The proof in the isolated
case of Period848Cyclic.md shows the horizontal successor cannot
have order two. Thus it has order four. If the vertical step is
even, the parity of h plus c_h is invariant under the horizontal
successor and reversed by the vertical one, impossible. Otherwise
both successors reverse the parity of h, and after vertical
reflection we can take them equal. As there, with k=Σc_i,

    m_i=M+c_(i+1),    n_i=N−c_(i+1),
    (4M+k)(4N−k)=844+4k−k².

Here the vertical step has zero P projection. Summing the vertical
successor displacements gives 2k−4 divisible by 53, so k=2. But
the left product is 4 modulo eight and the right product 848 is
divisible by eight. This rules out the case.

## Cyclic with a generating D and b even

Return to the original axes. The remaining case has |a|=16 and
b with even D coordinate. The parity of h plus c_h is invariant
under α and flips under β, so α has order two. Thus c_(αh)=1−c_h
by the P projection. The widths satisfy m_h+m_(αh)≥8 by the α²
displacement.

If β has order two, then as for two independent parities both
successors flip c, and the area is at least 8(53−2)>211. Thus
β has order four with β²=α. Number the holes by the order of β,
so c_(i+2)=1−c_i. The total b displacement around the four holes
gives ord(b)/2 dividing Σ n_i. Since paired heights differ by
at most one, the total area is at least 4Σ n_i−8. Consequently
Σ n_i≤54 and must equal 53, with ord(b)=106. Use coordinates
on D × P so a=(1,0), b=(8,1).

Choose the cyclic start so c=(0,0,1,1). The β² displacement in D
is (2c_(i+1)−1)+8, since its coefficient of b is odd. Equating
to the α displacement gives

    m_i=4+c_(i+1)−c_i.

Indeed m_i<8 since eight horizontal anchors in a row would repeat
the aligned tiling infinitely along that row. Thus m=(4,5,4,3).
The height recurrence gives n=(u,v,u,v+1) with u+v=26.

Translate to h_0=0. The holes are

    0,      −a+2u b,       7a,       8a+2u b.

The first anchors of the four rectangles are h_i+c_i a+(1−c_i)b.
Since the rectangle steps are 2a and 2b, the resulting positions
have D coordinates from 7 to 15. Subtract 7 and write the remaining
D coordinates as x from 0 to 8. Their P coordinates are as follows.

    x in {1,3,5,7}     all 0,...,2u−1
    x in {2,4,6}       all 2u,...,52
    x in {0,8}         2u+1,2u+3,...,51

The representatives x_i satisfy the integer product equations
after subtracting the value at 1. A discrepancy of ±16 would force
both factors at the endpoint opposite label 1, with the smaller
input at most 14. Multiplying that input by every prime through
13 would force all their x labels to be endpoints too. The original
weights on those six axes would thus generate a group of size
at most 106, contrary to OneSix.md. Indeed some translate of U
has independent preimage of density at least 1/212, by averaging.

Write y_i for the P entries. Form the two coordinates

    x_i mod 8,      y_i + x_i/8 mod 53,

where 1/8 is the inverse modulo 53. These give an additive image
after subtracting the values at 1. It packs with the pair of step
(1,1/8) at order 424. In fact before identification each internal
horizontal pair is excluded at equal y. The coincident endpoints
0,8 now have P entries shifted by one relative to each other,
so are disjoint as the endpoint list has no consecutive entries.
For the two additional adjacencies, 7 with 0 and 8 with 1, one
must compare the endpoint list shifted by ±1 with 0,...,2u−1.
These are disjoint since the endpoint list lies in [2u+1,51].
This contradicts Period.md.

This proves the isolated-hole exclusion. Together with
Period848Adjacent.md the only cases left at order 848 have
consecutive holes along the pure D step a of order 4 or 8 and
at least one empty a-cycle. Indeed b has at most eight cycles,
and the 53 cycles when a has order 16 were treated there.
