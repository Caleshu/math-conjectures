# A disjoint extension on all free layers

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private note. The first array below can carry the actual three-delay initial data on an arbitrarily large interior region. The two arrays omit the scalar wrap. This construction therefore limits a proof method. It gives no counterexample to the Ulam assertion.

Let R be the short update on rows, so (RW)(z) is the indicator that W(z),W(z−1),W(z−2) have sum one. Use R* for the corresponding update with z+1,z+2. Write E for the indicator that the sum of the displayed bits is one.

Suppose W(t,z) is a spacetime array with W(t,.)=R W(t−1,.). We can work on an interior patch, using the equation only where all arguments belong to the patch. Choose a row V supported on zeros of W(0,.). On the independent layers k≥0 and integer times t there are disjoint arrays satisfying

    X_k(t,z) = E(X_{k−1}(t,z), X_k(t−1,z), X_k(t−1,z−1), X_k(t−1,z−2))
    Y_k(t,z) = E(Y_{k+1}(t,z), Y_k(t+1,z), Y_k(t+1,z+1), Y_k(t+1,z+2))

with X_{−1}=0, X₀=W, Y₀(0,z)=V(z), and Y₀(t,z)=0 for t≠0.

For integer m and k≥0 use [m choose k] for the binomial coefficient, including the usual polynomial extension to negative m, reduced modulo two. Set

    X_k(t,z) = [k+t choose k] W(t,z)
    Y_k(t,z) = [k choose −t] ((R*)^(−t) V)(z)   if t≤0,
               0                                 if t>0.

For X, the scalar coefficient is the exclusive or of the coefficients at (k−1,t) and (k,t−1). This holds by Pascal's identity even for negative t. Multiplication of the entire row by one bit commutes with R. If W(t,z)=0, the sum of the short inputs is zero or at least two, and the long input is zero. If W(t,z)=1 the unscaled short sum is exactly one, so E gives the required exclusive or. This also proves the Y equation by the identity

    [k choose r] = [k+1 choose r] XOR [k choose r−1].

At t=0 the Y short inputs vanish, and both long coefficients are one. For t=−r<0 the Y bit requires k≥r. But for those k, 0≤k−r<k and the X bit vanishes. For t=0 disjointness holds by choice of V, and for positive t it follows from the definition of Y.

In application h=b+1 is a power of two, T=2b²+b−2. One can take W(t,z)=f_{bz+2t} in an interior region of 0<bz+2t<T. In particular on a box around z=h/2+1 and t=0 of radius h/16 for h≥32, the equation holds in the interior, and W(0,h/2+1)=0 by the initial row formula. The row V can have a 1 there. Arbitrary free-layer depth in this region does not suffice to kill that bit. The construction remains valid with the directions reversed and the origin of t translated.

For the scalar word one has X_k(t+b,z)=X_k(t,z+2). At k=1 the proposed coefficient t+1 modulo two changes when t is shifted by b, since b is odd. Thus even this first wrap fails wherever W takes value one at the two equivalent locations. There is also the identification for the long step. A proof controlling the true X₁ row or these wraps has more information than the free extension used here.
