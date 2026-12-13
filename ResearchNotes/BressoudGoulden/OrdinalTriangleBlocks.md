# Ordinal sums of directed triangles and single vertices, with one singleton

**Theorem.** Start with any ordinal sum of directed 3-cycles and individual vertices: all arcs between distinct blocks point forward in the block order. Give each vertex multiplicity two. Add a vertex \(x\) of multiplicity one, with **arbitrary** incident arcs. The tournamented major-index polynomial is unimodal, for any number of blocks. In particular no cycles are required: the transitive ordinary core is covered for every choice of the neighbors of \(x\).

This is a complete theorem for that family, not a resolution of the [unrestricted major-index conjecture](https://github.com/1337isnot1337/solved-conjectures/issues/1263). The focused MathResearchLab swarm found the single-triangle resolution identity. The proof below iterates it and certifies a common sign comparison without restricting the incidences at \(x\).

## 1. Replace a directed triangle by three linear orders

Set \(z=q^2\), \(R=1+z+z^2\), and \(F_T=\sum_w q^{\mathrm{MAJ}_T(w)}\). For a triangle \(a\to b\to c\to a\) in one block, let \(F_0,F_1,F_2\) denote the enumerators after replacing it by the forward orders \(abc,bca,cab\), with no other arcs changed. Then
\[
R F_T=z(F_0+F_1+F_2).
\]

To prove this, fix a word and the order \(\lambda\) of its last occurrences on the three doubled letters. Take as reference weight \(q^H\) the score when the triangle arcs are oriented forward along \(\lambda\). In a pair projection of length four ending in \(v\), flipping \(u\to v\) to \(v\to u\) changes the score by
\(\sum_{i=1}^3 i(y_{i+1}-y_i)=4y_4-\sum_i y_i=2\), where \(y_i\) indicates \(v\). Thus relative to the reference, the weight for any orientation \(U\) of the block is \(z^{b_U(\lambda)}\), where \(b_U\) counts its backward arcs.

At least two of the triangle vertices have the same incidence at \(x\). Swapping these labels pairs the words without fixed points. It preserves the reference score: all ordinary vertices outside the triangle see its three vertices uniformly, the arcs to \(x\) agree on the swapped labels, and the reference arcs inside the triangle are transported with the last-occurrence order. The swap takes the cycle to its reverse, giving one and two backward arcs on the two words. Thus their joint contribution is \(q^H z(1+z)\). In the three transitive resolutions the same word pair sees all six forward orders once, so its joint contribution summed across the resolutions is \(q^H(1+z)R\). This proves the identity, including mixed incidences at \(x\).

For \(t\) cycle blocks, apply the identity to each block in turn. With \(U\) ranging over the \(3^t\) resolutions, counted with multiplicity,
\[
R^t F_T=q^{2t}\sum_U F_U.
\]
Every ordinary core \(U\) is now transitive, and the number \(b\) of outneighbors of \(x\) is the same in each.

## 2. Cancel before bounding, not after proving unimodality

Use the [transitive subset expansion](ThreeArbitraryOutneighbors.md#exact-deletion-expansion), with no restriction on \(B\), the outneighbor set in the transitive rank order \(0,\ldots,n-1\), where higher ranks beat lower ranks. For \(k=|S|\), put
\[
a(S)=2\sum_{i\in S}i-k(k-1),\quad
E_k=\prod_{j=1}^k[2j]_q,\quad O_j=\prod_{i=1}^j[2i-1]_q,\quad C=[n]_z!.
\]
The identity is \(q^b F_U=\sum_{k,S:|S|=k} q^{k+a(S)+3|B\setminus S|} C E_k O_{n-k}\). Its derivation from the last-letter recurrence does not use the former bound on \(b\).

The kernel \(K_{k,t}=(C/R^t)E_kO_{n-k}\) is a polynomial with nonnegative integer coefficients. In fact \(C\) has \(\lfloor n/3\rfloor\) factors indexed by a multiple of three, and \([3j]_z/R=[j]_{z^3}\). As \(t\le\lfloor n/3\rfloor\), cancel directly in the kernel before taking any differences. In particular the factor \(R^t\) is not being canceled from an already unimodal sum, which would not justify the conclusion.

For each \(k\), let \(G_k=\sum_{|S|=k}q^{a(S)}\) be the Gaussian binomial \({n\brack k}_z\). The possible extra shifts lie in \(\mathcal R_k=\{0,3,\ldots,3(n-k)\}\), allowing each individual subset to choose any of them. Let \(\ell_k,u_k\) be the coefficientwise minimum and maximum of \(q^e(1-q)K_{k,t}\) over \(e\in\mathcal R_k\), and let \(v_k\) be the coefficientwise maximum of \(q^e(1-q)^2K_{k,t}\). Coefficients outside the support are zero. Define
\[
L=\sum_k q^k G_k\ell_k,\qquad U=\sum_k q^k G_k u_k,\qquad V=\sum_k q^k G_k v_k.
\]
Each \(P_U=q^bF_U/R^t\) has first differences between \(L,U\) and second differences at most \(V\). Therefore the average of the \(P_U\) has the same bounds. If \(A=\min\{j:L_j<0\}\), \(Z=\max\{j:U_j>0\}\), a negative difference followed by a positive difference must have indices \(A\le i<j\le Z\); an empty sign set rules it out at once. The certificate proves \(V_j\le0\) for \(A<j\le Z\), precluding such a pair. Hence the sum, and its monomial translate \(F_T=q^{2t-b}\sum_U P_U\), are unimodal, including ties. The estimates are uniform over every block placement and incidence pattern; running the certificate does not enumerate the \(3^t\) resolutions.

## 3. Finite exact certificate and both ends of the range

The [small-core result](TenVertexSingletonComponents.md) covers \(n\le9\) and the [orientation-independent bound](OneSingletonCutoff.md) covers \(n\ge50\). The [checker](check-ordinal-triangles.cpp) and its [receipt](ordinal-triangles-receipt.txt) cover every \(10\le n\le49\) and \(0\le t\le\lfloor n/3\rfloor\).

The starting first-difference polynomial is \((1-q) C O_n/R^t\); consecutive kernels differ by the multiplicative ratio \((1-q^{2k+2})/(1-q^{2(n-k)-1})\). Gaussian products and these polynomial ratios are computed by the exact coefficient recurrence \(y_j=p_j-p_{j-a}+y_{j-b}\) for a factor \((1-q^a)/(1-q^b)\). Before the triangle cancellation the unshifted degree after adding \(q^kG_k\) is \(2n^2-2(n-k)\). The degree after cancellation, an allowed shift and two differences is at most \(2n^2+n-4t+2\). This bounds the full comparison range, not merely a window near a predicted peak.

As in the [prior envelope checker](ThreeArbitraryOutneighbors.md#simultaneous-certificate-for-all-ranks), 512-bit residues preserve every comparison: each of the signed coefficients compared has magnitude at most \(4(2n+1)!/2^n<2^{511}\). Indeed \(\sum_k\binom nk K_{k,t}(1)\) is at most the total word count \((2n+1)!/2^n\), and an envelope of shifted first or second differences has coefficient magnitude at most four times the corresponding kernel mass. Intermediate polynomial ratios can be carried out modulo \(2^{512}\) because their denominators have constant coefficient one.

Run from this directory:
~~~~sh
c++ -std=c++17 -O3 check-ordinal-triangles.cpp -o /tmp/check-ordinal-triangles
/tmp/check-ordinal-triangles
~~~~


An independent [subset-recurrence check](check-ordinal-triangle-identity.py) matched every coefficient in 150 cases, including mixed incidences and two triangle blocks. This checks the resolution identity by a different formula; the 420 envelope checks supply the universal certificate in the intermediate range.
