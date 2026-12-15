# A necessary mixing inequality without any structural assumption

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let T be the prime exponent vectors of the first 211 positive integers.
Fix any prime q>105 up to 211. Delete e_q from T and call the resulting
210-vector set S. It lies in the lattice M on all other primes. The
argument works simultaneously for all 20 such q. Let C be an arbitrary
proper 212-coloring and set C_j(y)=C(y+j e_q), y in M.

For each color a choose independently any set P_a in M such that
the translates y−S for y in P_a partition M. There is no requirement
of disjointness between the different sets P_a. In particular we may
take individual classes from unrelated perfect 210-colorings of S.
Such colorings exist. Take discrete logarithms modulo 211 on labels
1,...,210, deleting q and assigning the weight of q to 211 if q≠211.
Any permutation of weights among the 19 remaining primes above 105
is allowed. The 210 residues are then used once. See vector.py for a
primitive root check.

For a finite box B in M and either sign, the following inequality holds.

    # { y in B : y in P_a, C_j(y)=a }
      + # { x in B : C_(j+1)(x)=a } ≤ |P_a ∩ (B+S)|.               (1)

For the minus sign replace j+1 by j−1 and use P_a whose translates
by +S partition M, with B−S on the right. To prove the plus case,
map each x of the second set to the unique y in P_a with x in y−S.
No two x map to one y, since y−S is a clique even in a single layer.
Also C_j(y)≠a since y is in x+S and x+e_q is adjacent to that whole
set at the indicated layers. The first set is inside P_a∩(B+S)
because 0 belongs to S. This proves (1).

Now |P_a ∩ (B+S)| ≤ |B+S−S|/210 by disjointness. Sum over a, remembering
that the second counts sum to |B|. For every finite box,

    # { y in B : y in P_(C_j(y)) } ≤ (212/210)|B+S−S| − |B|.

Along boxes whose minimum side length tends to infinity, uniformly in
their locations and the layer j, the upper fraction is therefore 1/105.
For any fixed perfect 210-color pattern on S, relabel its 210 colors
injectively within the 212-color palette. Use its individual classes
for the corresponding P_a, and arbitrary tiles for the two spare colors.
The upper density of agreement of C_j with this pattern is at most 1/105.
It is legitimate to choose the pattern or even different tile sets for
each box before evaluating the bound.

In particular a sparse change to the usual mod-211 discrete logarithm
cannot repair the prime-211 extension, even if the next layer is arbitrary.
The inequality leaves room for low correlations with every tile. Random
independent labels would have expected agreement 1/212 with a fixed
pattern, so the counting bound on its own gives no contradiction.
