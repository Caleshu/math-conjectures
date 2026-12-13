# One singleton: mixtures of triangles and homogeneous four-vertex blocks

## Scope

**Theorem.** Let all letters except a singleton $x$ be doubled. Suppose their tournament is an ordinal sum of individual vertices, directed triangles and strongly connected four-vertex tournaments. On each four-vertex block, $x$ beats every vertex or loses to every vertex; it need not choose the same direction on different blocks. On triangles and individual vertices its incidences are arbitrary. Then the tournamented major-index polynomial is unimodal, for any number or ordering of the blocks.

The [triangle theorem](OrdinalTriangleBlocks.md) covers the case of no four-blocks. Its small-core and orientation-independent endpoints also cover the profiles here when the doubled core has $n\le9$ or $n\ge50$ vertices. The certificate below treats all intermediate $n$. This is a subfamily theorem, not a resolution of [the unrestricted major-index conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263).

## Local identity

Write z=q². For a doubled block H (on m vertices), suppose every outside vertex, including x, sees the entire block uniformly. Write W_H(z) for the backward-arc enumerator of H over its m! linear orders. Write H_lin for replacement by any transitive order, leaving all outside arcs unchanged. Then

    [m]_z! F_H(q) = W_H(z) F_H_lin(q).

To see this, fix the outside letters of a word and the positions of the block letters up to relabeling. All m! relabelings produce the same forward-last-occurrence reference score, since outside scores are unaffected and the reference arcs are transported with the induced last-occurrence order. Each reversed ordinary pair contributes the extra exponent 2, as in the published triangle proof. The induced last-occurrence order ranges over all m! orders exactly once, so the weighted sums on this orbit have ratio W_H/[m]_z!. The local identity does not require the rest of the core to be transitive.

The unique strongly connected four-vertex tournament has descending arcs between labels 0,1,2,3 except 0→3. Its backward-count polynomial, by enumeration of its 24 orders, is z+6z²+10z³+6z⁴+z⁵=z(1+z)²(1+4z+z²). Since [4]_z!=(1+z)²(1+z+z²)(1+z²), the multiplier is z(1+4z+z²)/((1+z+z²)(1+z²)). The uniform-incidence assumption is used in the orbit argument. This proof does not cover mixed incidence inside a four-block.

## Exact common kernel and comparison

Use R=1+z+z², C=[n]_z!, and the notation E_k,O_{n-k},a(S), B and b=|B| from the [published transitive subset expansion and triangle certificate](OrdinalTriangleBlocks.md#2-cancel-before-bounding-not-after-proving-unimodality). First linearize the homogeneous four-blocks, then apply the published triangle identity. The same subset shifts k+a(S)+3|B∖S| remain; replace the common kernel by

    C E_k O_(n-k) (1+4z+z²)^u / (R^(t+u) (1+z²)^u).

The omitted monomial is z^(t+u) q^(-b), shared across the triangle resolutions. Positivity of the quotient before taking differences is immediate without a divisibility heuristic: C/([3]_z!^t [4]_z!^u) is a Gaussian multinomial with n−3t−4u singleton parts. Restore the nonnegative factors [3]_z!/R=(1+z) for every triangle and [4]_z!/(R(1+z²))=(1+z)² for every four-block. At q=1 the kernel’s scalar multiplier relative to the original kernel is 3^(−t), so the published 512-bit exact comparison bound still holds. Each triangle or four-block decreases the polynomial degree by 4 in q. The same limits A,Z and upper second-difference comparison from the published proof apply verbatim.

## Exact replay

The [C++ checker](check-homogeneous-four-block.cpp) was compiled against the shared triangle checker and [passed all 1,669 triples](homogeneous-four-block-receipt.txt) with $10\le n\le49$, $u\ge1$, and $3t+4u\le n$. It proves the simultaneous bounds for every compatible orientation, without enumerating the block placements or the incidences at the singleton. A separate [JavaScript BigInt checker](check-homogeneous-four-block.js) [passed another replay](homogeneous-four-block-independent-receipt.txt) of the 125 triples through $n=21$ and the $n=49,t=0,u=1$ control. The two programs use different arithmetic and implement the same comparison criterion. The independent checker represents exponent shifts outside the polynomial by zero, including at the left endpoint.

From this directory:
~~~sh
c++ -std=c++17 -O3 check-homogeneous-four-block.cpp -o /tmp/check-bg-four
/tmp/check-bg-four 10 49
node check-homogeneous-four-block.js 10 21 all
node check-homogeneous-four-block.js 49 49
~~~

For checking the 24-order enumerator from scratch:
~~~python
from collections import Counter
from itertools import permutations
arcs = {(i,j) for i in range(4) for j in range(i)} - {(3,0)} | {(0,3)}
assert Counter(sum((p[j],p[i]) in arcs for i in range(4) for j in range(i+1,4))
               for p in permutations(range(4))) == {1:1,2:6,3:10,4:6,5:1}
~~~
