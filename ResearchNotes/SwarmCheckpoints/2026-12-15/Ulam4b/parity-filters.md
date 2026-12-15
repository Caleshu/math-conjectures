# Two parity filters and a uniform obstruction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

These are supplementary results on the unbounded part of the problem. They do not assume a period for the membership word. Throughout let h=2^m≥8, b=h−1, M=h+1, C=2h, T=2h²−3h−1 and r=(T−M)/2=h²−2h−1. Use f from four-delay.md, with its initial 1 and its zero extension at negative indices. All algebra with letters x,L,H below is over the field with two elements. A positive power of x shifts a sequence to the right.

## 1. Both parities in every block

Every block of 2T consecutive entries at nonnegative indices contains at least one 1 of each parity of the index.

Indeed, suppose one parity is absent on [s,s+2T) with s≥0. On the other parity, for each i in [s+T,s+2T−M), the recurrence gives

    f_i = f_{i−2} XOR f_{i−C},

since the other two inputs vanish. For each j of the absent parity in [s+C,s+2T), the output and both inputs of that parity vanish. The remaining inputs must agree. Thus

    f_i = f_{i−2r}    for i in [s+C−M,s+2T−M)

on the other parity. On [s+C−T,s+2T−M) that parity therefore agrees with a 2r-periodic word. All indices needed by the first displayed rule lie in this latter interval since T≥2C. Its output interval has length 2r. Consequently its rule holds on a full period.

Keep the other parity alone and index by half-steps, so the sequence y now has period r and is killed by 1+x+x^h. Since h is a power of two,

    (1+x+x^h)^h + (1+x+x^h) = x^(h²)+x.

Hence y has period h²−1 as well. The greatest common divisor of h²−1 and r divides 2h and is odd, so it is 1. A constant y satisfying the first rule is zero. This forces at least T consecutive zeros in the original interval, which is impossible. The same algebra excludes any nonzero two-sided solution of the homogeneous recurrence supported on one parity, even if periodicity was not assumed.

## 2. A local rule using one parity only

Set L=1+x²+x^C and H=x^M+x^T. Put U=Lf, V=Hf. The identity

    V_i + V_{i−2} + V_{i−C} = U_{i−M} + U_{i−T}                  (1)

is just LH=HL. At every integer i other than 0 the following assertions hold.

* If f_{i−M}=f_{i−T}=0 then U_i=0.
* If f_i=f_{i−2}=f_{i−C}=0 then V_i=0.

They follow from the exact-one rule on the two remaining bits. They also hold for negative i.

If f_i=1 and i>0, then i is M or T, or another 1 occurs at i−a for some

    a in {2,4,C,C+2,2C,M+T,2T}.                                 (2)

For if all those earlier entries are zero then V_i=1 by the rule at i. At i−2 and i−C the second assertion makes V zero. At i−M and i−T the first makes U zero, except possibly for an output at zero. Here 2M=C+2 is used. This contradicts (1). Thus each parity has a path of earlier entries of its own parity with the seven allowed differences, ending at the initial 1 for even indices and at M or T for odd indices.

## 3. A rule using only the opposite parity

With the same convention for x there is a Bézout identity

    1 = G L + x^(3h−5) H,
    G = x^(−6) (L^(h−1) + 1 + x² L).                           (3)

For verification multiply by x⁶. The terms L^h+L give x^(2h²)+x². The terms x² L² give x²+x⁶+x^(4h+2). The terms x^(3h+1) H give x^(4h+2)+x^(2h²). The surviving monomial is x⁶.

Here G is an ordinary polynomial despite its presentation. The exponents in L^(h−1) are precisely 2u+Cv for 0≤u,v<h and u AND v=0. This follows by choosing one monomial from each factor in the binary expansion of h−1. The additional 1+x² L deletes 0,2,4 and adds C+2. Then all exponents are reduced by 6. In particular G has nonnegative exponents and degree 2h(h−1)−6.

For any set J of integers write J+a for its translate. Put J=support(G). Every active i outside J and different from 3h−5 has a strictly earlier active i−a with a odd and

    a in (J+M) union (J+T) union {3h−5,3h−3,5h−5}.             (4)

Indeed (3) gives f=G U+x^(3h−5) V. The two assertions before (2) give precisely the choices in (4), with the noted exceptions for an output at zero. The union in (4) is ordinary union, even where a polynomial product could cancel terms.

## 4. Scope

The arithmetic of (3) uses the same Pascal mask that appears in square.md. It does not give a representation of an arbitrary sum. For example the shifts in (4) are not in general themselves active in f. The mask at the origin and its translate by T would both need to be controlled in a reflected-word application.

For n>4T and g_i=f_{n−i}, whenever g_i=1 and n−i avoids the indicated exceptions, (2) or (4) gives a further 1 at some g_{i+a}. Both implications can be used to enlarge a set of forced zeros in a reflected-word test. By §1, forcing zeros at all sites of either parity throughout 2T consecutive positions suffices for a contradiction, provided the positions reflect to nonnegative indices. A single distinct representation can have a hit on either side of the midpoint and there can also be a diagonal coincidence. These cases cannot simply be treated as disjointness.
