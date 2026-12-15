# Limitation of transport using five-bit signatures

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary note. This concerns a proposed proof method, not a counterexample to the conjecture. It explains one difficulty with iterating the transport in four-delay.md §B.

## Scope

Use labels D=(a,a+d,a+2d,t). On a cyclic group of order L let u and v be any two binary words each satisfying the homogeneous rule

    u_i = [sum of u_{i-e} over the four labels e in D equals 1].

Repeated labels count separately. At each i form a signature P_i(u) with the bit at i and the four bits at i+e. Let H be any real symmetric function of two signatures which vanishes if either signature is all zero. Put

    S(r) = sum over i mod L of H(P_i(u), P_{r-i}(v)).

Consider a proposed transfer which holds also on the 107 cyclic examples in kernel_check.py. Specifically, on each of these examples require

    S(r) ≥ sum over j of c_j S(r-j)                                (1)

with c_j nonnegative, c_t positive, total mass at most 1 and coefficients fixed as r varies. Also require S(r)≤0 at any r where u_i v_{r-i}=0 for every i. For instance, the latter condition holds when the pointwise score can be positive only for a hit. The coefficients can be chosen separately on each example. The same H must be used throughout.

**Claim.** Under these hypotheses the sum S vanishes identically even for arbitrary pairs of words with these label relations. This holds on all cyclic groups, and on the integer line for words bounded below in support, including the actual f with a=2,d=b,t=T. Thus such a score cannot provide a strictly positive lower bound at the start of a transport proof.

These hypotheses apply, for example, to a local transfer proved solely by homogeneous implications on a free lattice with three short labels in arithmetic progression and an independent fourth label, summed over all translates with no boundary contribution. A periodic assignment on any of the checked cyclic groups pulls back to that lattice by mapping the three generators to a,d,t. A proof using the particular scalar identifications, extra information at the origin or a richer pattern is not subject to this conclusion unless it too implies (1) and the other stated hypotheses on the examples.

## Finite lower bound for the rank

In each example gcd(t,L)=1 and there is a residue r with no hits. First, S is constant on the example. If the coefficient sum equals 1, take a minimum. At the preceding residue displaced by t the same minimum must hold, and iteration covers the group. If the sum is less than 1 the minimum cannot be negative. A missing residue has value at most zero, hence is a minimum with value zero. Again the minimum propagates by t.

There are 496 unknown values of H on unordered pairs of nonzero signatures, including repetitions. Use the equations S(r)−S(0)=0 for r=1,…,L−1 on each example. The attached Python file records all 107 pairs as binary words. It verifies both recurrences and the two arithmetic conditions before forming the rows. Sparse elimination modulo the prime 127 has rank 493. This proves real rank at least 493 since a nonvanishing minor modulo a prime is a nonzero integer. The check requires only the Python standard library with assertions enabled.

    python3 -B kernel_check.py

The examples were located with computation. Checking their properties and the rank does not depend on the method used to find them.

## Three identities

Call the three short child bits X,Y,Z in the order given by D. For functions A,B of a signature let A * B denote the symmetric function with value A(P)B(Q)+B(P)A(Q). Three independent solutions to all the equations are

    Y * Y − X * Z
    (XY) * Y − (YZ) * X
    (XY) * Z − (YZ) * Y

where XY means ordinary multiplication within one signature. Their independence follows from the distinct monomials in the multilinear representation on the Boolean cube. For example each first term has a monomial absent from the other two identities. Each function vanishes if either argument is zero.

The corresponding S is always zero by reindexing. For example, one has (XY)_i=(YZ)_{i-d} and Y_j=X_{j+d}. The product (XY)_i Y_j therefore equals (YZ)_{i-d} X_{j+d} at the same total i+j. This proves the second identity, and the first and third follow from the same shift of the two factors in opposite directions. On the integer line the support condition makes each such sum finite. These identities need no recurrence. By the rank bound they span the real nullspace, proving the claim.

The actual target still requires exclusion of a singleton in the exceptional family for m≥9 and n>4T. The examples have freely chosen labels and starting data. None is asserted to be the odd-term word from the Ulam construction.
