# A propagating edge and a period test

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary proof for h=2^m≥512, b=h−1, M=b+2, C=2h, T=bC−M. Let f be the candidate four-delay word and let n>4T. All pairs below are distinct unordered pairs with unequal summands.

**Period test.** Suppose a block of T+d consecutive entries ending at n has period d. Put

    l = d / gcd(d,b).

If l is even and l≤h/2, or l is odd and l≤h/4, there are at least two pairs of active indices summing to n. For example d can be an arbitrary divisor of b times an integer up to h/4. No restriction on the odd part besides the displayed size conditions is needed.

Extend g_i=f_{n−i} on 0≤i<T+d periodically with period d in both directions, and call the extended word y. It is nonzero by the T-gap bound. It satisfies the reverse recurrence everywhere, using the equations for g at i=0,…,d−1. A coincidence y_i=f_i=1 on [0,T) gives a smaller summand, since i<n/2. Suppose there is at most one.

## 1. The two rows and their propagation

Put L=2h−1, so T=bL−2, and define for integers t,z

    X_t(z) = y_{tT+bz} = y_{b(z+tL)−2t}.

Each row has period l. Writing E for the indicator that the sum is one, the equations are

    X_t(z) = E(X_{t+1}(z), X_{t−1}(z+C−1), X_{t−1}(z+C), X_{t−1}(z+C+1)).  (2)

This uses T+2=b(C−1), T+M=bC and T+C=b(C+1).

We have X_0 identically zero. Indeed the index bz has f_{bz}=1 on 0≤z≤h except for 1 modulo 4 and on h<z≤2h−2 except for 0 modulo 4. When 4 divides l, every residue modulo l occurs at least twice in the first range unless it is 1 modulo 4, and every residue 1 modulo 4 occurs at least twice in the second. This holds even for l=h/2, since the latter residues lie in [1,l−3] modulo l. For l twice an odd integer, l<h/2, and the first four occurrences of each residue are in [0,2h−2]. Their parities agree so only one of the two ranges can exclude any, and it excludes at most two of them. For odd l≤h/4 the first four occurrences can all be taken in the low range, giving at least three hits.

We have X_2=X_1 by (2). Also X_1 is nonzero. If both rows X_0 and X_1 vanish, (2) makes X_t vanish for all t≥0. Every integer is tT+bz for t≥0 and some z, because gcd(T,b)=1.

Here is the propagation used below. Write S for the support of X_1. Let r≥0, a∈S and σ=+1 or −1. Assume that for every j=1,…,2r the residue of a+σj modulo C contains no member of S. Then

    X_{2r+1}(a−rC+σr)=1,
    X_{2r+2}(a−rC+σr)=[r even].                                  (3)

For the proof, a site in row 2r+1 or 2r+2 at z vanishes if S misses every interval [z+uC−u,z+uC+u] with 0≤u≤r. This follows by induction from (2), as a one in row t+1 must have a one either in row t or among the three displayed entries in row t−1. The assertion (3) at r=0 is X_2=X_1. At r>0 set z=a−rC+σr. Row 2r at z vanishes by the interval observation since all the tested residues are in the excluded list. Among the three inputs in rows 2r−1 and 2r the only potentially nonzero site in each row is z+C−σ. Indeed for either other position all the tested residues again lie in the excluded list. At z+C−σ the two values are 1 and [r−1 even] by induction. Apply (2) at times 2r and 2r+1 to get (3).

## 2. Positions that give a pair

Write N=h/4. For 1≤t<h/2 the low prefix has the following active indices bq−2t. For 0≤j<N with j AND floor(t/2)=0 one can take

    q = 4j+2+v     or    h+4j+1+v,
    v = 0 for t odd,     v=0,1,2 for t even.                       (4)

Indeed the canonical time is b−t, with half-time h/2−1−floor(t/2). Its submasks are j and N+j for the indicated j. The first is on the left and the second on the right, and the canonical row is q−2. This is §2 of three-delay.md. The indices in (4) lie in [0,T), including the end cases. If X_t(z)=1 and any such q is congruent to z+tL modulo l there is a pair.

For odd l≤N the two families at t=1 each cover every residue modulo l. For l twice an odd integer with l<h/2, the two families at t=1 jointly cover every residue, since each has N consecutive steps of four on its parity and l/2≤N. The same happens at t=2. Indeed (4) includes 8j'+2 and 8j'+3 for 0≤j'<N. For the first half of that range use the first family and for the rest the second. Each parity is covered since gcd(l,8)=2. Thus even a single member of S gives two pairs, using X_2=X_1 for the latter case. Entries for different t cannot coincide since they have different residues modulo b.

Now let P be the largest power of two dividing l, with P≥4. We use two consequences of (4).

* At t=1 each residue q that is 1 or 2 modulo 4 is covered at least twice. Each relevant family has N entries and the step four runs through l/4≤N/2 residues. Hence S is confined to 0 and 1 modulo 4 since L≡−1 modulo 4.
* Let A be a power of two with 4≤A≤P and set t=floor(2A/3). A value q satisfying

      ((q−1) AND (2t)) = 0                                       (5)

  modulo 2A, meaning the AND uses only the low bits below 2A, can be realized by (4) in the given residue modulo l as long as q has been chosen in that residue. To see this, t<h/2. For odd t, (5) allows q≡1,2 modulo 4 and for even t all four residues. Choose in (4) the offset 1,2,3 or 4 having that residue. Then j modulo A/2 must equal floor(((q−1) mod 2A)/4), since h is divisible by 2A. This satisfies the submask condition because the bits of 2t above its two lowest bits are floor(t/2). Increasing j by A/2 changes q by 2A. In 0≤j<N one obtains exactly h/(2A) successive choices. If A<P this gives at least floor(h/l)≥2 actual representatives in the given residue modulo l since gcd(2A,l)=2A. If A=P this gives at least floor(h/(2l))≥1 since gcd(2A,l)=P. At A=P the congruence for (5) can be chosen on either lift of q modulo P to modulo 2P, since l/P is odd.

## 3. Narrowing the support

Suppose S is confined to 0 and 1 modulo A, initially A=4. With t=floor(2A/3), put r=floor((t−1)/2). We have

    t≡1 or 2 modulo 4,     A+r=2t,     2r<A−1.

If t is even then r is even, so (3) gives a one at time t for either parity of t. For a site a≡A+ε modulo 2A, with ε=0 or 1, take z=a−rC+σr. Since L=C−1 and C≡0 modulo 2A,

    z+tL−1 ≡ t−1+ε               modulo 2A for σ=+1,
             ε+[t even]           modulo 2A for σ=−1.             (6)

In each case this has zero AND with 2t. Indeed t has alternating binary digits from its leading 1 down to its last bit, so both t and t−1 have zero AND with 2t. The other two possibilities at odd t are 0,1, and at even t they are 1,2.

Take A<P. If S contains either residue A or A+1 modulo 2A, take the rightmost occupied residue of that pair and any representative a in S. The next 2r residues modulo 2A are empty by 2r<A−1 and the assumption on S. In particular they are empty modulo C as required in (3). Taking σ=+1 forces X_t(z)=1. Equations (5),(6) give at least two pairs. This contradiction confines S to 0,1 modulo 2A. Iterate up to A=P.

For A=P, choose the leftmost and rightmost occupied residues among 0 and 1 modulo P. They exist and may agree. Use a representative from S of the leftmost with σ=−1 and of the rightmost with σ=+1. In both cases (3) applies by the same separation. Now (6) specifies the required lift of z+tL modulo P to a class modulo 2P. So (5) gives at least one pair for each edge. The two classes of z differ modulo P if r>0 since the separation is 2r or 2r+1 and both are less than P. If r=0 then P=4 and t=2. The class of z+tL modulo 4 is either 2 or 3. For either one (4) allows both the low and high families with j even. Each supplies a lift modulo l since the step eight has greatest common divisor four with l and h/8≥l/4. These supplies have distinct values of q. Thus there are always two distinct pairs, the final contradiction.

## 4. What uses the period

The edge calculation (3) works without a period whenever the relevant entries satisfy (2) and row zero vanishes throughout the backward calculation. The proof of the period test used the period to obtain that row and to lift entries of the active prefix into the needed congruence classes. In the general tail problem neither condition is known. This test does not exclude longer periods merely because one of their divisors is small.

## 5. Covering the odd l up to h/2 by a finite calculation

Here we strengthen the period test to every l≤h/2. The extra part uses the finite integer calculation in wave_odd.py. The separate wave_check.py checks sample arithmetic in §§1–3, which do not need computer assistance.

Suppose h/4<l<h/2 with l odd. Again X_0 vanishes. Indeed the first four representatives of each class in [0,2h−2] have distinct residues modulo four. At most two are untested. Therefore X_2=X_1 and there exists z with X_1(z)=1. Fix such a z in [0,l). We also have X_4(z)=1. In fact in (2) at time 2 the sum of the last three inputs is at most one, and it is the same sum at time 3. The two equations thus toggle the bit twice by the same amount. The same implication holds at any occupied site of X_1.

For t=1,…,8 count possible matches using (4) at position z+jC+x, for 0≤j≤3 and −j≤x≤j. Use shifted positions only for t=1,2,4 and use every time at j=x=0. In (4) put s=0 for the low family and s=1 for the high one. Then

    q = sh+4a+2−s+v,   0≤a<h/4,   a AND floor(t/2)=0.

The required congruence for this q is q≡z+jC+x+tL modulo l. Define

    N_i = floor((z+ih)/l),   i=0,…,16.

Set i=2t+2j−s. For each integer k from N_{i−1}+1 through N_i put r=(z−kl) mod 32. Count one match when

    r≠0   and   r+x ∈ {4u+2−s+v+t : 0≤u<8, u AND floor(t/2)=0},   (7)

using the same v choices as (4), taking the union over them. This defines a lower bound D_t(j,x) by adding the counts of both families. Indeed 0≤z+ih−kl<h and the right-hand set in (7) lies in [1,31]. Thus adding x leaves the value in its same block of 32. Adding eight times that block number to u gives a. Since floor(t/2)≤4 this preserves the AND test, and the equality is

    z+ih−kl+x = 4a+2−s+v+t.

This gives the required q. The matches for fixed t,j,x are distinct, and different t's use different indices modulo b.

Write c(j,x)=D_1(j,x)+D_2(j,x)+D_4(j,x) and c=c(0,0). Necessarily c≤1. For each j=1,2,3 in turn, the check first verifies

    c(j,x)+c≥2    for every −j≤x≤j.

When c(j,x)<2 it also verifies that kl≠x modulo 32 for k=N_{2j}−1,N_{2j},N_{2j}+1. This rules out jC+x≡0 modulo l, since any quotient (jC+x)/l must lie in that range, and C is divisible by 32. Thus X_1(z+jC+x)=0. Indeed if this site were active, the two base counts would either already supply two pairs at the shifted site, or supply one there and a different one at the central site. In the latter case distinct residues give distinct matches at any common time.

The established zeros through j force X_t(z)=1 up through t=2j+2. For these times the three other inputs in the steps from X_1(z) to X_t(z) vanish by the interval observation in §1. The required positions of row one are z+kC+x with 1≤k≤j and |x|≤k. So we may add the central D_t counts at the newly reached times, omitting t=4 which was already included. Stop checking this case as soon as the total is at least two.

Only N and the residues of l,z modulo 32 are used. For completeness, let α=h/l and β=z/l. Then 2<α<4, 0≤β<1. To list all floors N_i=floor(β+iα), first use every open interval between consecutive rational numbers of denominator at most 16 in [2,4]. Take α at its midpoint. The order of the fractional parts of −iα for i=0,…,16 is fixed in that interval, since two can agree only at one of the listed rationals. Between consecutive such fractional parts, including 1 as the upper endpoint of the last interval, take β at the midpoint as well. The floors are constant in each resulting region. If any expression is exactly integral, increase both parameters by sufficiently small positive amounts, retaining all the floors and the required strict upper bounds. Thus no boundary case is lost.

The script obtains 995 distinct floor vectors using exact rational arithmetic. It considers each vector with all 16 odd residues of l and all 32 residues of z. Of these, 3,804 have c≤1. The second match is reached at time 3,5,6,7,8 in respectively 3,004,564,104,16,116 of those cases. This completes the period test for all l≤h/2.

The calculation uses the homogeneous periodic extension only under the stated period assumption. It is independent of all finite exponent tests and does not establish that the period assumption must hold.
