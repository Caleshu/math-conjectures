# A parity identity at a sum with few representations

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplement. Let b≥7 be odd, M=b+2, C=2b+2, T=bC−M and f the four-delay index word with its zero extension at negative indices. Use D={2,M,C,T}, E={0}∪D. For a set A let U_A(n) count pairs i<j in A of sum n. Write F for the support of f and H for the set of positive i with exactly three active inputs among i−D. All pair counts in this note refer to indices.

## Detection by triples

For n>0 let m=n+2M and write e=[n even and n/2 in F]. Then

    U_H(m) ≤ 3 U_F(n) + e.                                      (1)

Indeed a member i of H has two or three short inputs in F at offsets from {2,M,C}. For a pair i<j in H with i+j=m, compare the active short labels at i with 2M minus the active short labels at j. Each set has size at least two in the same three-element universe, since 2+C=2M. Choose a common label a. This produces p=i−a and q=j−(2M−a) both in F with p+q=n. For each fixed unordered distinct pair {p,q} there are at most three unordered pairs {p+a,q+2M−a}. For p=q the middle choice is diagonal and the other two choices give the same unordered pair. This proves (1).

In particular a singleton at n requires U_H(n+2M)≤4, or at most three for odd n. If p<q is the only pair and q−p>4b, the precise count can be computed by testing the three displayed candidates and, if e=1, the candidate {n/2+2,n/2+C}. They are distinct under this separation hypothesis. Whenever the intersection of short labels in the proof of (1) has size one, both H entries have exactly two active short inputs and an active T input. Otherwise there would be at least two common labels.

## Relation to earlier and later counts

Define I_F(t)=[t is even and t/2 lies in F], also zero for t<0. Put v=sum_{a in E} I_F(m−2a). An exact binary identity at m=n+2M is

    U_H(m) + [m in H]
       ≡ U_F(n+2M) + U_F(n+2b) + U_F(n)
         + U_F(n−2b) + U_F(n−2(T−M))
         + sum_{a,c in E, a<c} I_F(m−a−c) + floor(v/2)   (mod 2).  (2)

For a set A use the ordinary generating series A(x) with 0/1 coefficients. By the rule at positive indices, the coefficients of E(x)F(x) reduced modulo 2 are those of 1+H(x). Squaring two integer series congruent modulo 2 gives congruent series modulo 4. Now

    A(x)^2 = A(x²) + 2 sum_{j≥0} U_A(j) x^j.

In comparing the squares at m one must keep track of the diagonals. If m is even, the contribution E(x²) F(x²) at m is the full integer count v of representations of m/2 as a+c with a in E and c in F. The diagonal on the other side is v mod 2. Subtracting the diagonals and dividing by 2 gives floor(v/2). For odd m both diagonals vanish. All other contributions come from the off-diagonal sums in the two factors, whose product has coefficient divisible by 4. The additional indicator at m on the left is the pair using zero in the support of 1+H(x).

The bound (1) and identity (2) allow a test using the support of triple inputs and five ordinary sums. They have not been used to prove the required lower bound in the tail, since several terms in (2) are unconstrained and establishing a lower bound on U_H itself also remains difficult.
