# A six-point separator on an abelian square grid

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let u,v generate a finite abelian group G. Let X⊂G and put
B={0,±u,±v}. Suppose that

    |(X+B)∖X|≤6,    |X|≥64,    |G∖(X+B)|≥64.

Then i u+j v=0 for integers i,j not both zero with |i|,|j|≤3.

## Proof

Use the square grid on the torus R²/Λ, where Λ is the kernel of
the map Z²→G sending the two basis vectors to u,v. Suppose every
nonzero vector of Λ has maximum norm at least four. Around each
of the at most six boundary vertices (X+B)∖X remove a closed
axis-parallel square of side 1.1 centered at it. Write F for this
union. It is a compact polygonal surface with boundary. Indeed two
of the squares that meet have overlapping interiors, and corners
cannot touch just at a point since center distances in each
coordinate are integers and the side length is nonintegral. The
boundary length is at most 26.4. Distinct lifts of any one square
are disjoint.

Every other grid center remains in the complement, with a square
of side 0.9 about it free of the removed interiors. No component
of the open complement can contain both an X center and a center
outside X+B. Indeed a path could be perturbed to cross the grid
of unit cells centered at the lattice sites without passing
through a corner. The sequence of unit cells visited then gives
an ordinary grid walk avoiding the boundary vertices, impossible.

We record why both types of remaining centers have a component
containing a noncontractible loop in the torus. A component with
no such loop lifts as a bounded planar domain. To see this, take
its compact closure with the polygonal boundary. Its loops can be
moved to the interior, so the inclusion lifts to the plane and
the lift is compact. If the component contains lattice centers,
write p for its perimeter and w,h for the width and height of a
bounding box in this lift. The outer boundary gives p≥2(w+h),
and w,h≥0.9. The number of lattice centers is at most

    (w+1)(h+1) ≤ (1+p/4)².

Summing over these components gives a bound of
7+26.4/2+(26.4/4)²<64, since each perimeter is at least 3.6
and they sum to at most 26.4. This proves the assertion.

Take disjoint simple essential loops in the two open components.
One can use polygonal loops and remove self-intersections,
retaining a noncontractible component. Two disjoint essential
simple closed curves on a torus cut it into two annuli. Indeed
cutting along the first gives an annulus and the second is an
essential simple curve there. In each annulus F separates its
two boundary circles and is disjoint from them. It must contain
an essential loop in each. Otherwise every boundary circle of F
there would bound a disk in the interior, and F there would be
contained in the union of the outermost of these disks. A path
between the annulus boundaries could go around this finite
collection of disjoint disks, a contradiction.

So two different components of F contain noncontractible loops.
One consists of at most three squares. In its intersection graph,
give each oriented edge the center displacement between meeting
lifts of its squares. This is unique since Λ has no nonzero
vector of maximum norm at most three. The two coordinates of
the displacement belong to {−1,0,1}. There is a closed walk
with nonzero total displacement, by following a noncontractible
loop through the squares. Equivalently if every such sum were
zero one could choose consistent lifts of the squares giving a
lift of the whole component. Decomposing a walk into simple
cycles gives one of length at most three with nonzero sum.
This contradicts the assumption on Λ and proves the lemma.
