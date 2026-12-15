# Arbitrary additive corrections through a 210-residue phase

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

**Theorem.** Write L for the exponent lattice and T for the labels
of 1 through 211. Take any abelian group G of order 212 and additive
maps b:L→G and h:L→C210. Suppose the phases h(T) use every residue
once with one extra occurrence of any residue. For every function
F:C210→G, the coloring

    c(x)=b(x)+F(h(x))

fails to be proper. There is no regularity or polynomial restriction
on F. The conclusion includes the base-2 discrete logarithm modulo
211, with arbitrary value at the prime 211, as h.

More generally take h into a cyclic group of order n dividing 210,
with 210/n occurrences per residue and one extra occurrence. This
case follows by the lifting argument at the end of the proof.

The additive correction hypothesis is important. A general coloring
need not have this form, even if it factors through a finite quotient.

## The phase equations

Write G=C53 × K for K=C4 or the Klein group. The letter i denotes
a label index, and the imaginary unit is written as I in plain text.
Put b_i=(Y_i,B_i) and let h_i be its phase, translated by subtracting
the repeated value. For every t in C210 the 211 entries

    b_i+F(t+h_i)

are distinct by the assumed coloring and surjectivity. Also
−b_i+F(t−h_i) are distinct. A collision in the latter list for i,j
would give one in the former at the base point t−h_i−h_j.
The lists have a single missing value each. If
C=Σ_(g∈G) g − Σ_(t∈C210) F(t), the respective missing values are

    C − Σ_i b_i − F(t),      C + Σ_i b_i − F(t).                (1)

Indeed the phases comprise the full group and one extra zero.

Write F=(Y*,B*). For a character η on K, a character τ of C210
of order one or two, a 53rd-root character ψ on C53 and a character
χ on C210, put

    v_ψ(t) = τ(t) η(B*(t)) ψ(Y*(t)),
    m_i = τ(h_i) η(B_i),
    A(χ,ψ) = Σ_i χ(h_i) m_i ψ(Y_i),
    V(χ,ψ) = Σ_t conjugate(χ(t)) v_ψ(t).

Suppose ηψ is nontrivial. Let k and k' be its values on the two
constant terms of (1). Summing this character over each completed
list, multiplying by τ(t) and taking the Fourier coefficient at χ gives

    A(χ,ψ) V(χ,ψ) = −k conjugate(V(conjugate χ,ψ)),
    conjugate(A(χ,ψ)) V(χ,ψ) = −k' conjugate(V(conjugate χ,ψ)).

If V(χ,ψ)≠0 then A(χ,ψ) is nonzero, since the same equation at the
opposite character would otherwise give V(χ,ψ)=0. In this case

    A(χ,ψ) conjugate(A(conjugate χ,ψ)) = 1,
    conjugate(A(χ,ψ)) = (k'/k) A(χ,ψ).                         (2)

In particular |A(1,ψ)|=1 whenever V(1,ψ)≠0.

First use η=τ=1 and any nontrivial ψ. The coefficient V(1,ψ) cannot
vanish, since 210 is not divisible by 53 and the only rational relation
on the 53rd roots has all coefficients equal. Thus all nontrivial
Fourier sums of the 211 Y_i have absolute value one. By Parseval their
multiplicities have sum of squares (211²+52)/53. This is the minimum
for 211 entries across 53 positions. All lists consequently have
length four except one of length three. Translate Y_i so the three-list
is at zero. This preserves all the equations with the constants updated
as in (1) and gives Σ Y_i=0.

## A small congruence with three prime factors

Fix a nontrivial η and take any τ such that V(1,1)≠0. The values m_i
are Gaussian units. By (2), M=Σ m_i is also a Gaussian unit and
conjugate(M)=ε M with ε=η(2Σ B_i)=±1. The same factor ε occurs
for every ψ because Σ Y_i=0. Define

    a_j = conjugate(M) Σ_(i:Y_i=j) m_i,     E=Σ_j |a_j|².

We claim

    E=1 or 421.                                                (3)

In the latter case η has order four, and some four-list contains an
odd number of labels with η(B_i) real. Thus E=1 always holds for
a binary sign, or when each four-list has two labels of each parity.
The case E=1 means the m_i sum to zero on every four-list and to a
unit on the three-list, since an odd number of units cannot sum to zero.

If V(1,ψ)≠0 for every nontrivial ψ, (2) and Parseval already give
E=1. Otherwise the Gaussian sums of v_1(t) grouped by Y*(t) are all
equal to the same nonzero Gaussian integer. This uses cyclotomic
irreducibility over the Gaussian field and V(1,1)≠0.

For each r=3,5,7 let χ have order r. We show that V(χ,ψ)≠0 for
every nontrivial ψ. Were it zero, the sums

    C_(j,s) = Σ_(t:Y*(t)=j, t≡s mod r) v_1(t)

would satisfy that C_(j,s)−C_(j',s) is independent of s for every
pair j,j'. Indeed first group by the 53rd-root phases, using
irreducibility over the field of 4r-th roots. Then subtract two
such coefficients and use irreducibility for the r-th roots over
the Gaussian field. Summing over s shows that each difference is
zero. Thus the total of v_1 over any one residue class modulo r is
a multiple of 53 in the Gaussian integers. The class has even size
210/r<106. The sum of the absolute values of the real and imaginary
parts is even, so a nonzero multiple would require at least 106
terms. All totals vanish, contradicting V(1,1)≠0.

For these χ and ψ, the numbers conjugate(M) A(χ,ψ) are real by (2).
Their products at χ and its inverse equal one. Reduce both identities
modulo 1−ζ_r, with ζ_r a primitive r-th root. This sets χ equal to 1
in the equations, and reduces the coefficients modulo r while retaining
the 53rd-root relation. More explicitly the quotient ring is

    (Z[I]/r)[X]/(1+X+...+X^52).

Indeed the cyclotomic fields of relatively prime orders 4,53,r have
product degree, so the monomials in the standard power bases give the
integral basis for the ring generated by the three roots. Substituting
1 for ζ_r imposes the additional relation Φ_r(1)=r. We may take
ψ(j)=ζ_53^j. Write P(X)=Σ a_j X^j and
P*(X)=Σ conjugate(a_j) X^(−j). In this quotient P=P* and P P*=1.
For the second equality one may take the conjugate of the second factor
in (2), or use its reality.

Use degrees modulo 53. The coefficients of P−P* and P P*−1 are each
constant modulo r. Both polynomial differences have value zero at 1
since Σ a_j=1, so the constants vanish as 53 is prime to r. Combining
the three moduli gives

    a_j ≡ conjugate(a_(−j)) mod 105,     E≡1 mod 105.

The first congruence is equality because every coefficient has modulus
at most four. Thus a_0 is an odd real integer of modulus at most three.
All other squared moduli are even and occur in pairs, so E≡1 mod 4.
It is at most 52·16+9=841. The options are 1,421,841. Equality at 841
would require every four-list coefficient to be four times a unit,
hence their total a multiple of eight by conjugate pairing. This is
inconsistent with a_0=±3 and total one. Finally, if each four-list has
an even number of real phases before the multiplication by conjugate(M),
both components of every a_j off zero are even. Conjugate pairing
gives E≡1 mod 8, excluding 421. This proves (3).

## Klein palette

For each of the three nontrivial sign characters η choose τ to make
V(1,1) nonzero. In fact τ can be chosen consistently, in the form
τ(t)=η(u)^(t mod 2) for a single u in K. To see this, take the signed
totals E_η,O_η of η(B*(t)) over even and odd t. Both are odd since
each parity has 105 members. If their absolute values differ either
choice is allowed. Otherwise the required value η(u) is E_η/O_η.
If at least one choice is free arrange that the three values have
product one. When all are forced their product is already one:
in each parity the product of the three signed totals is 105³ modulo
four. Indeed each is 105 minus twice its negative count, and the sum
of the three negative counts is even. This proves consistency, since
the sign triples of elements of K are exactly the triples of product one.

Now (3) gives E=1 for all three signs. The labels with K coordinates
B_i+(h_i mod 2)u are therefore distinct inside each Y list. This follows
by Fourier inversion on the full lists, and by Parseval on the three-list
where the sum of squares is (9+3)/4=3. Restoring the subtracted constants
gives an additive injection into order 212, excluded by SixAxes.md.

## Cyclic palette

Take K=C4. First assume the total of (−1)^B*(t) is nonzero. Use (3)
with that sign and τ=1. This gives a balanced parity on every full Y
list. For the order-four character η(k)=I^k, at least one τ has
V(1,1)≠0 since the even t alone contribute an odd number of units.
The balanced parity excludes E=421. If τ is nontrivial replace B_i
by B_i+2(h_i mod 2), otherwise leave B_i fixed. Its three nontrivial
character sums on every list have the required magnitudes, giving
the same additive contradiction.

In the remaining case there are exactly 105 t of each parity of B*(t).
The sign with τ(t)=(−1)^t has V(1,1)≠0, by oddness of the separate
even and odd totals. Thus on every full list the signs
(−1)^(B_i+h_i) are balanced, and on the three-list they sum to ±1.
For η(k)=I^k, both choices of τ have V(1,1)≠0, since both the real
and imaginary contributions are sums of 105 signed units of their type.
Let E_+,E_− correspond to τ=1 and τ(t)=(−1)^t.

Within a list let u,v be the sums of I^(B_i) for even and odd h_i,
respectively. Its contribution to E_++E_− is 2(|u|²+|v|²). The sign
condition just proved bounds |u|²+|v|² by eight for a four-list,
and by five for the three-list. Equality at eight requires an even
number of labels with B_i even. To check this, each sign group of
size k in the list is split into two counts x,y of even and odd h_i.
It contributes at most x²+y², since within one h parity the two sign
groups occupy perpendicular axes in the Gaussian plane. On a full list
the two groups have size two, so equality requires each group unsplit,
giving the asserted parity. On the three-list the sizes are two and one.

If one E is one then u+v or u−v vanishes on all full lists, so the
number of even B_i there is even, and (3) gives one for the other E.
If both were 421 their sum would attain the bound 2(52·8+5)=842.
Again every full list would have an even number of even B_i, contradicting
(3). Thus both are one.

For a full list we have u=v=0. For the three-list we have |u+v|=|u−v|=1,
so exactly one of u,v is zero and the other a unit. Consequently the
residual rule

    B(x) + (h(x) mod 2) mod 4,

with the parity bit taken as an ordinary 0 or 1, separates every
translate within each Y list. At either base parity its order-four
sum has the required magnitude by the statements about u,v. Its squared
character is exactly the earlier sign up to the common base sign.
The fixed subtraction used to normalize the repeated phase merely
interchanges the two base parities. Pairing this rule with the original
additive Y would give a proper coloring with additive index 53 and
residual period four. This is excluded by the smaller finite check
in Fourier.md, also covered by SpectralComplete.md.

## Smaller phases and verification

For n dividing 210, replace each h_i by a lift to C210, using all the
lifts once and one extra occurrence as required. Compose F with the
projection. The same list equations hold, even if the lifts themselves
were chosen label by label. For even n their parity is the original
phase parity, so the constructed rules still apply. For odd n choose
τ=1 for every character. Before lifting every total of signs or Gaussian
units is nonzero by oddness, and lifting multiplies it by 210/n.
Thus no parity correction is needed in that case.

Run python3 signbalance.py to check the four-list energy bound and small
integer comparisons. The only other finite ingredients are the additive
test of SixAxes.md and the period-four test at the end of Fourier.md.
None of the spectral inequalities for unrestricted correlations or
the binary fixed-completion calculations is used here.
