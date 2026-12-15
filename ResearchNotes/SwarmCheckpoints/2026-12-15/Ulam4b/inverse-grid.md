# Periodic columns in the inverse recurrence

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary work. This gives exact tests in a free lattice. The final section explains the extra identifications needed for a scalar application. No assertion about the unbounded tail follows just from these tests.

## Uniqueness and a consistency test

Let E be the indicator of an argument sum of one. Use t≥0, z an integer and k≥0. Given arbitrary binary W(t,z), ask for

    A_0(t,z) = W(t,z)
    A_k(t,z) = E(A_{k+1}(t,z), s_k(t,z))
    s_k(t,z) = A_k(t−1,z)+A_k(t−1,z−1)+A_k(t−1,z−2).

Take every entry at time −1 equal to zero. Enforce the equation for every k including zero. For each finite time horizon there is at most one solution. At every site where the solution exists the whole column in k is periodic from k=0, with period dividing 2^t.

Induct on t, starting with the constant columns W(0,z). Take Q equal to a common power-of-two period of the three preceding columns. If every s_k≤1, read upwards by

    A_{k+1} = A_k XOR s_k.

The prescribed initial value determines this column, which has period dividing 2Q. Otherwise each index with s_k≥2 forces A_k=0. Such an index occurs in every Q consecutive positions. For any desired index use the next such zero, and read downwards using the recurrence. This determines a Q-periodic column. Check its initial value against W. Failure is conclusive. This construction proves existence through the desired horizon if all checks there pass.

The periodicity is in the auxiliary inverse coordinate. In particular this result is compatible with very long periods in the original problem.

## Reducing the four-input equation

Suppose W is supported at even times and at spatial indices divisible by four. With the convention that all entries at x+y<0 vanish, the inverse problem is then equivalent to the following three-input problem.

    U_l(x,y) = E(U_{l+1}(x,y), U_l(x−1,y), U_l(x,y−1))
    U_0(x,y) = W(2(x+y),4y).

Here l≥0 and x,y range over integers. To pass from U to A use, for s≥0,

    A_{2l}(2s,4y) = A_{2l+1}(2s,4y) = U_l(s−y,y)
    A_{2l+1}(2s+1,4y+j) = U_l(s−y,y)   for 0≤j≤2,

with zero elsewhere.

To prove necessity, the assertion at t=0 follows from constant columns. Given the formula at even time 2s, the short sums at 2s+1 are 0 or 1, equal on the two indices 2l,2l+1. The initial value is zero. The XOR calculation gives the indicated triples. At 2s+2 every even k has short sum zero, giving equality between entries at 2l and 2l+1. At z off the grid 4y, every odd k has short sum either zero or at least two. Thus the column vanishes by the consistency test. At z=4y the odd short sum is the sum of the two indicated U neighbors. The equation at odd k now gives precisely the three-input equation. Conversely direct substitution using these short sums verifies all the equations.

## An explicit family

Any initial U_0 supported on the axis y=0, x≥0 admits the binary-field solution

    U_l = (1+X+Y)^l U_0

where X,Y are shifts by one in x,y respectively. For nonnegative y the expression is

    [binomial(l,y) odd] (1+X)^(l−y) U_0(·,0)

in row y, taken as zero when y>l. If both spatial inputs are active, y≥1 and both binomial(l,y) and binomial(l,y−1) are odd. Pascal's identity forces binomial(l+1,y) even, so the long input vanishes. Thus the three inputs are never all active, making the binary-field equation exact. This includes arbitrary finite or infinite binary data on the axis. Interchanging x,y gives the other axis.

## What changes in the scalar problem

For b=2^m−1, h=b+1, M=b+2, C=2h, T=bC−M, put

    A_k(t,z) = f_{p−kT+2t+bz}.

The interior equation holds at positive output indices. There are also the identities

    A_k(t+b,z) = A_k(t,z+2)
    A_{k+1}(t,z+2b+1) = A_k(t+1,z).

Both follow by equality of indices. A finite free calculation cannot discard them when its region includes both loci. Moreover the inverse k-direction eventually reaches the beginning of the scalar recurrence. A statement about all k requires a separate boundary argument. For a finite triangle with the appropriate preceding gap see inverse.md.

An alternative exact parity decomposition keeps the scalar identifications. Write P_i=f_{2i}, Q_i=f_{2i+M}, L=bh and r=L−M=(b−1)h−1. For positive output indices,

    P_i = E(P_{i−1}, P_{i−h}, Q_{i−M}, Q_{i−L})
    Q_i = E(Q_{i−1}, Q_{i−h}, P_i, P_{i−r}).

The two cross inputs have the same separation r. For odd sum index n=M+2N the number of unordered representations in the index word is exactly ∑_i P_i Q_{N−i}. Each representation has one even and one odd index. For n=2N count instead the P pairs with indices summing to N and the Q pairs with indices summing to N−M, using the strict ordering within each lane. Nonnegative original indices are understood and all negative entries of f vanish.

Avoiding a representation enforces zeros at many positions of each lane. Those zeros do not by themselves supply the time −1 boundary or the subgrid hypothesis used above.
