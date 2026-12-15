# A finite seed with large inverse degrees

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private note. This concerns the inverse grid in inverse-grid.md. It rules out a proposed generalization of the single-row inversion lemma. It uses no conjectural facts about the Ulam sequence. The free array constructed below is not a scalar Ulam word.

Write E for the indicator of sum one, R for the operation on a binary row which applies E to the entries at z,z−1,z−2, and X for shifting a row one place to the right. We consider k,t≥0 and integral z with the preceding time row at t=−1 zero. The equations are

    A_k(t,z) = E(A_{k+1}(t,z), A_k(t−1,z), A_k(t−1,z−1), A_k(t−1,z−2)).

Work over the two-element field for algebra, except that E always counts inputs as ordinary integers. Let λ_i(j) = [binomial(j,i) odd]. Equivalently every 1-bit of i must occur in j. The degree of a finite expansion in λ_i is its highest nonzero index. Uniqueness follows by triangularity on j≥0.

**Claim.** There is a solution with A_0 supported on just ten sites,

    t=0     z=0,2
    t=3     z=1,7
    t=4     z=1,2,3,7,8,9.

For r=2^m, m≥0, the degree in k of A_k(4r,1) is exactly 4mr+1. In particular there is no constant upper bound on degree divided by time, even for this fixed finite initial configuration. This also gives periods in k with unbounded ratio to time. It does not contradict the 2^t upper bound in inverse-grid.md.

## 1. The array

Let P_0 have support {0,2}, P_t=R^t P_0, Q_0=0 and Q_t=X P_{t−1} for t≥1. Define d_0(j)=0, d_1(j)=1 for j≥0, and for r≥1 set

    d_{r+1}(0)=0,
    d_{r+1}(j+1)=d_{r+1}(j) + (1+λ_r(j))d_r(j).

The second equation also holds for r=0. Put

    A_k(t) = λ_t(k) P_t + c_t(k) Q_t.

For k=4j+s and t=4r+i, 0≤s,i≤3, write a=λ_r(j), d=d_r(j), u=d_{r+1}(j) and e=(1+a)d. Here are the four successive values of c, in order s=0,1,2,3.

    i=0     d 0 d 0
    i=1     0 e e 0
    i=2     0 0 e 0
    i=3     u u u u+e

At k=0 this gives precisely the prescribed support. At z=1 and t=4r≥4 we have P_t(1)=0 and Q_t(1)=1. In fact the leftmost bit of P_t is always at zero, and its bit at 1 toggles on each step. Thus

    A_k(4r,1) = [k even] d_r(floor(k/4)).                       (1)

## 2. The spatial calculation

The supports of P_{4r−2} for r≥1 are made of even sites at least six apart. More explicitly, for D the largest power of two at most r they are

    {8j, 8j+8D−2 : j is a binary submask of r−D}.

For r=1 the support is {0,6}. In four R steps a single bit produces a bit at the same site and one eight positions farther on. At spacing eight the meeting bits cancel. At spacing six the two facing bits disappear, leaving just the two outer bits, as one checks from {0,6} by four steps. These are the only interactions, since the input interval for one output has width eight in coordinate difference, containing at most two of the sites. For r<2D−1 the two groups are farther apart than eight and each eight-spaced group updates by Pascal parity. For r=2D−1 both groups are full, the facing gap is six, and just the outer sites 0 and 16D−2 survive. This proves the formula by induction.

The remaining verification of the equations uses the fixed finite test in `inverse_degree.py`. Run with `python3 -B inverse_degree.py` and assertions enabled. The test needs only the standard library. The first five times use k modulo eight. At larger times use r≥1 and check t=4r+i for i=1,2,3,4. Let b=λ_{r+1}(j) in this paragraph only. The table below gives the coefficients of P and Q at times 4r through 4r+4 and indices k=4j through 4j+4. The last column uses λ_{r+1}(j+1)=a+b and d_{r+1}(j+1)=u+e.

    i      P coefficients      Q coefficients
    0      a a a a *           d 0 d 0 *
    1      0 a 0 a 0           0 e e 0 0
    2      0 0 a a 0           0 0 e 0 0
    3      0 0 0 a 0           u u u u+e u+e
    4      b b b b b+a         u 0 u 0 u+e

The two stars are unused. Only the first four positions are tested as outputs in each of rows i≥1. For each such output, the spatial data needed come from P_{4r−2} in an interval of coordinate difference 2(i+2), since P at the new time uses i+2 R steps and Q uses i+1 followed by X. The checker translates the tested coordinate to 2(i+2) and enumerates every possible initial bit mask in the resulting interval, requiring only common parity and separation at least six. For each mask it uses all 16 choices of a,b,d,u, a relaxation of the actual constraints. All 4,800 individual comparisons pass. This proves the full array formula for arbitrarily large t,k.

## 3. Degree of the auxiliary column

We show that d_P(j) has degree mP when P=2^m. The identities λ_i λ_j=λ_{i OR j} and Δλ_{i+1}=λ_i, with Δv(j)=v(j+1)+v(j), show inductively that all d_r have finite expansions. We will use a block matrix to calculate the highest term.

The column vector of d_{s+1}(j), 0≤s<P, starts at the first unit vector e_0. Its update from j to j+1 is the linear map

    e_s ↦ e_s + [s+1 is not a submask of j] e_{s+1},

omitting out-of-range terms. This map repeats with period P as a function of j. Write B_P for the product of one full period, with step zero applied first. We establish two properties of N_P=B_P+I.

* N_P can send e_s only to strictly larger masks containing s.
* Among masks adding exactly one bit, there is just one nonzero destination for each s<P−1. It adds the highest missing bit among the m available positions.

To prove these assertions, introduce a formal parameter x and let U_j(x) be the displayed update with diagonal entry at s changed to 1+x[s is a submask of j]. Write B_P(x) for the corresponding product, so B_P=B_P(0). For P=1 this product is 1+x. For P=2H, split indices s into even and odd and index each part by floor(s/2). Then

    B_{2H}(x) =
        ( B_H(x²)                               0       )
        ( (B_H(x)+B_H(x²))/x                    B_H(x)  ).       (2)

Here the quotient is a polynomial. For verification combine steps 2q,2q+1 first. On the even and odd diagonal blocks this gives U_q(x²) and U_q(x) of size H. The upper right block is zero. The lower left block has diagonal (1+x)[s is a submask of q] in the H-dimensional indexing, so it equals (U_q(x)+U_q(x²))/x. These formulas follow by checking the two possible parities of the original index, with the last raising step discarded at the edge. Multiplication preserves this block form, since the two intermediate terms in the lower left cancel. This proves (2).

By induction the only possible destinations in B_P(x) contain the input mask. Its diagonal at s is

    (1+x)^(P / 2^w),

where w is the number of 1-bits of s, by counting j containing s. On evaluating (2) at zero, the two diagonal blocks are B_H. The only way the lower left block can add just one bit is to keep the H-dimensional index fixed. Its diagonal is the coefficient of x in the diagonal of B_H(x), which equals one precisely at index H−1. This adds the low bit exactly when all higher bits were present. Induction proves the two properties of N_P.

Consequently N_P^m e_0=e_{P−1} and N_P^{m+1}=0. A path of length m must add one bit per step, and that path is unique. Now Δ^P is translation by P plus the identity. At j=ℓP the vector is B_P^ℓ e_0, so Δ^{mP} of the vector at zero is e_{P−1}. At an offset 0≤j<P within each period apply U_{j−1}(0)⋯U_0(0) to that result. Each factor fixes e_{P−1}. The same argument applies at every later block. Hence Δ^{mP}d_P is identically one and the next difference vanishes. The binomial degree is exactly mP, as claimed.

Finally, λ_i(floor(k/4))=λ_{4i}(k) and [k even]=1+λ_1(k). Equation (1) gives degree 4mP+1. The smallest period of a nonzero column of degree D>0 is the least power of two strictly exceeding D. Indeed that power is a period by the bit formula, whereas a period 2^l≤D would give Δ^{2^l}=0 on the column. The least period divides every period.

## Scope

The example demonstrates a limitation of predicting the inverse solution by a linear bound on the degree of its columns, even before imposing the two identifications of the scalar problem. The single-row theorem in inverse.md uses a different hypothesis. No inference is made that a scalar disjoint or singleton window must produce these initial data.
