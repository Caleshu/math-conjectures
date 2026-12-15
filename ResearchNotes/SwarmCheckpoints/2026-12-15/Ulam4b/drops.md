# Two possible ways a state can drop to weight two

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary proof. Use h=2^m≥32, b=h−1, M=b+2, C=2b+2 and T=(b−1)C+b. Use f with the four delays 2,M,C,T and the initial bit at zero as in four-delay.md. Write I=(p,p+T] for p≥0. The assumptions here are

    f_p=1,     f_{p+T}=0,      I has precisely two active sites x<y.

They apply whenever the number of ones in a T-bit state drops to two in one shift. The result also applies to the first occurrence of any state of weight two, by two-bits.md and the starting terms.

**Claim.** Only the following two configurations are possible. The offsets in the table are measured from p.

    case    x−p        y−p
      A     T−3b−2     T−M
      B     b          T−C

In either case one of the two spacings p to x and x to y equals T−3b−2. These are necessary conditions. This note does not assert that either case actually occurs. Even a general three-bit bound would not by itself solve the sum problem.

## 1. Paths and three tests

Set a=p+T−x, c=p+T−y and d=y−x=a−c. Then 1≤c<a<T. Since the output at p+T vanishes despite the long input from p, at least one of a,c belongs to {2,M,C}. By one-more.md, consecutive active indices have spacing at most T−h, so a≥h and d≤T−h. In particular a>4.

We use the path argument in state-support.md. From a position below I take steps T−e with e in {0,2,M,C} and stop on first reaching I. Every active site below I has an active successor and hence a path to x or y. If all successors except one are zero, the bit agrees with the remaining successor provided the gate output index is positive. This last condition is automatic for a positive prescribed successor with e>0. Thus a unique path to a seed with every e positive forces activity all the way back. A last step with e>0 into s can be used only if s+e lies in I, since the preceding site must be below I.

For s in {x,y}, let s' denote the other seed. Each applicable row in the following table requires at least one solution of

    s−s' + u + ℓT = t C − w b,
    0≤ℓ≤2,    0≤t≤k+ℓ,    0≤w≤2t,    u in the listed set.        (1)

Here and below parameters are integral. The right side counts t nonzero choices of e, with deficit w b from t copies of C. Put v=−b when s+C is in I, and −2b otherwise.

    test    condition      k       possible u
     2      s+M in I       b−2     0, 2, v
     M      s+C in I       b−2     0, M, −b
     C      s+C in I       b       0, C, 2b

To justify these tests consider paths from each s−kT+u. Their lengths are k+ℓ with 0≤ℓ≤2. Indeed s+u≤p+T and after k−1 steps the position is at most p. The upper bound follows from (k+3)(T−C)>(k+1)T+2b−1. A path ending at s' gives (1). Suppose none can do so.

In the first two rows the starting point with u=v has one path to s. There are b−1 steps, all with e=C if v=−b, or all C except a final M if v=−2b. This follows from the deficit in T+v and the final-step condition. Thus s−kT+v is active. In the third row the point with u=2b has one path to s, with all b choices e=2. For this, the indicated sum 2b at ℓ=0 forces t=b by reducing modulo b and excluding t=0. At ℓ=1 the sum T+2b=(b−1)C+3b forces t≡b−1 modulo b and is too large. At ℓ=2 it is larger than (b+2)C. This gives the third forced bit.

In every row put J equal to the test name, interpreted as a number. From u=0 only the k all-zero choices reach s. From u=J the only lists have exactly one choice J and all others zero. For k=b−2 this follows since T>(b−1)C, and 2 and M admit only their indicated decompositions in at most b−2 steps. For k=b, the sums at ℓ=1 would be T or T+C, exceeding the greatest allowed t C after using t≡−1 or 0 modulo b, respectively. At ℓ=0 the choice C requires t=1 since t≤b. In all cases ℓ=2 gives too large a sum.

Consequently f_{s−jT}=1 for 0≤j≤k. In this induction the output indices stay positive even when u=2b was used to force the preceding bit, since s−(k−1)T≥T−2b. The bit at s+J starts at zero by the no-path assumption in (1), and toggles with each inverse step up through j=k. The two possible active successors are exactly the same position one level later and s−(j−1)T. The initial zero also follows directly since (1) would hold with ℓ=t=w=0 if s+J=s'. The transitions are justified at every intermediate vertex by extending the path to that vertex with zero choices from the indicated starting point.

Now k is odd. At s−kT+J the gate has the two active short parents s−kT and the forced bit above. For the first test the second parent uses M or C, for the second it uses C, and for the third it uses 2. This contradicts the bit just computed and proves the three tests.

## 2. Reducing the separations

If c=1 then a is M or C, so d is b+1 or 2b+1. Use test 2 at x. In (1) ℓ=0 gives a negative sum and ℓ=2 exceeds b C. At ℓ=1 one needs 2t≡−3 or −1 modulo b, hence t≤(b−1)/2. But T−4b−1>(b−1)C/2. This rules out c=1.

For c≥2 use the separation assertion in state-support.md, applicable since the last two bits of I vanish. Except for d=2 write

    d=l C + e b,     e in {−1,0,1,2},     0≤l≤b−1.             (2)

Here l is a spatial parameter, distinct from the exponent m. Positivity of d and d≤T−h give the bounds. In using (1) we repeatedly use the following arithmetic. If a required sum equals L C + J b with J>0, then t≡L modulo b and t>L, so t≥L+b. If J=0 one has t≥L.

For the moment take c≥M. Except for d=2 one has x+C in I, since d≥b. Also c=M or C unless d=2. Indeed if M<c<C then a=C, giving d<b.

* The case e=−1 has l≥1. In test M at x write u=αC−βb with (α,β)=(0,0),(1,1),(0,1). With ℓ≥1 the required sum has L=ℓ(b−1)−l+α, J=ℓ+1−β>0. Thus t>b−2+ℓ. At ℓ=0 the sum can be nonnegative only for l=1, d=M. In this case test C at x with ℓ=0 would require −M, b or b−2, all impossible. Indeed b and b−2 are odd and smaller than M. With ℓ≥1 use (α,β)=(0,0),(1,0),(0,−2) and the same calculation, now with l=1 and t≤b+ℓ.
* For e=0 use test C at x. With the latter list of (α,β), one has L=ℓ(b−1)−l+α and J=ℓ−β. At ℓ=0 one needs l=1. At ℓ=1 the inequality t≥L+b forces l≥b−2. At ℓ=2 it is impossible. Since d≤T−h we obtain l=1 or b−2.
* When c=C and e≥1, test C at y has L=ℓ(b−1)+l+α, J=ℓ+e−β>0. It forces l=ℓ=α=0. The choice e=2 is excluded by test M at y since there J≥1 and t≤b−2+ℓ. This leaves d=b.
* For c≥M with a≥C and d=2 use test M at x. At ℓ=0 the only nonnegative possibility is b, which is impossible. At ℓ=1 the three possibilities T−2, T+b, T−b−2 have L≥b−2 and J>0, and at ℓ=2 they exceed the upper bound.

Thus for c=C only d=b,C,(b−2)C remain. For c=M the list is

    2, C, (b−2)C, l C+b (0≤l≤b−2), l C+2b (0≤l≤b−3).

The upper bounds in the last two families follow from x>p.

Suppose 2≤c<M. Then either c=2 or a=M,C. For 3≤c<M, the near-edge argument of state-support.md restricts d to {2,b,2b,M,C,b+C,T−M,T−C,T−b,T−2b}. With d=a−c this leaves d=2 when a=M, and d=2,b,M when a=C. In the latter case only M is compatible with c<M. Thus c=b, with d=2 or M.

For c=2 and d outside {M,C}, one has f_{p−2}=1 because y has no short active parent, using a>4. Apply the local obstruction of scalar-gap.md at p−2. Since the only possible active site among the five named there is x, we need

    x−p in {b−2,b,2b−2,2b,C}.

The first case gives d=T−b, excluded by d≤T−h. The third gives d=T−2b=(b−1)C−b, excluded by the e=−1 test at x above, which needs only x+C in I. The two offsets b and 2b correspond to d=(b−2)C+2b and (b−2)C+b. This leaves these two families and the local cases d=M,C or x−p=C.


## 3. Variable separations

Consider first the four families

    c=M, d=l C+e b, e=1 or 2, l≥1, within the ranges of §2,
    c=2, d=(b−2)C+e b, e=1 or 2.

In each case x+C and y+2 belong to I. For odd l, put s=y−l T and u=s−e b. From s and s+2 only paths to y are possible. In l steps the sum of choices necessary to reach x would exceed l C. In l+1 steps even T exceeds (l+1)C. From u there is a path to x with l choices C. The only potential other path is to y in l+1 steps with sum T−e b. This requires l=b−2. For e=1 the last step would have to use C. For e=2, which at this l has c=2, it would have to use M or C. Neither is allowed by the last-step condition. Longer paths are too long in all cases, since 2T−2b>b C. It follows that u is active. As in test 2, s is active and s+2 becomes active by toggling l times. This is impossible since u and s are both parents of s+2.

For even l≥2 we have c=M. Write r=b−2−l, odd with 1≤r≤b−4. For e=1 we have x=p+r C+b and T−d=(r+1)C. Put s=x−r T and u=s−b. From s or s+2 only paths to x are possible. Indeed, to y one needs (r+1)C or (r+1)C+2 in r+1 steps, but a final C is not allowed. From u the only path is to y with r copies of C and a final M, going through p. To x the sum T−b in r+1 steps would be too large. Additional steps are excluded by T−b>(r+2)C. This gives the same contradiction at s+2.

### The second even-l case

Suppose e=2. Then x=p+r C, y=p+T−M. Work with the cut [p,p+T), with three seeds p,x,y. Set

    A_k(j)=f_{x−kT+j}.

For −C≤j≤C and k≤r+1 the site x+j belongs to [p,y). A path from x−kT+j to x or p must have k steps with sum j or r C+j respectively. An extra step is impossible since T−C>(r+2)C. A path to y needs k+1 steps with sum r C+j+M. Its last choice must be 0 or 2, since a final M or C puts the penultimate site in [p,p+T). Further steps are impossible since T>(r+3)C.

We have

    f_{p−M−v(T−C)}=1   for 0≤v≤r+1.

At v=0 the gate at y has no active short parent. For 1≤v≤r+1 the starting offset before subtracting vT is vC−M. The sum vC−M=(v−1)C+b cannot reach p in v steps by the arithmetic in §2. To x the sum is negative for v≤r and for v=r+1 it equals b, impossible in v steps. One more step to x or p is too many since T−M−rC>C. To y one needs v C in v+1 steps. Congruence modulo b gives exactly v nonzero choices, all C. The final choice must be zero. Thus the only path begins with the C step leading to the previous active site, and the equality follows by induction. In particular

    A_r(−M)=A_{r−1}(−C−M)=A_{r+1}(b)=1.

At j=0 and k<r the only path is to x with all choices zero, so A_k(0)=1. The equations here have positive output indices since A_r(−M)=1. Also A_{r−1}(−C)=1 by the unique path to p with all C choices. The alternative sum r C−b to y in r steps would have to end in M or C. Thus both A_{r−1}(0) and A_{r−1}(−C) have an active short parent, and

    A_r(0)=A_r(−C)=0.

The bit A_r(−2) is zero by the path test, since the sums to p and y are (r−1)C+2b and r C+b. The gate at A_r(0) now forces A_{r+1}(0)=1.

For k≤r the bits A_k(b) and A_k(2b) vanish. The sums to x would require at least b steps, those to p exceed r C, and those to y are at least (r+1)C with no final C allowed. Therefore A_k(C), initially zero, toggles up to and including level r because of the parents at offset zero. It equals 1 there. Its short parents now vanish, giving A_{r+1}(C)=1 as well. But on this level both offsets 0 and b carry ones, a contradiction.

### The case c=C, d=b

Take s=y−bT, u=s+b. The paths from s and s+C to x would have sums b and C+b respectively in b steps. By reduction modulo b neither is possible, and an extra step would give (b−1)C+2b and b C+2b, again impossible by that reduction. The same computation excludes paths from u to y. From u to x we need 2b in b steps, giving the unique path with every choice 2. The extra step would require (b−1)C+3b and longer paths are again excluded. As in test C this makes u, s and s+C all active, a contradiction.

## 4. Local cases

Write P_j=f_{p+j}, B_j=f_{p−T+j}, D_j=f_{p−2T+j}. To verify any assertion below on negative subscripts of P use the known output P_{T+j} with its three short parents. If the short sum is zero or one the unknown long input is the XOR of the output and this short sum. This inversion is valid at a zero output even for a nonpositive index. All inversions at active outputs have positive indices as detailed below.

* For d=C and c=2,M or C the three zero outputs at x+2,y−b,y+2 each have exactly one short parent. Hence their long parents are active. The last would have the first two as short parents.
* For c=M, d=b the two active sites have no active short parent. Their long parents at p−C and p−M would both be active, which contradicts P_0=1.
* For (c,d)=(b,2) or (2,M), we have P_{−M}=1 and P_{−2}=P_{−b}=P_{−C}=P_{−3b−2}=0. Thus B_{−b}, B_b and B_M are all 1 by the zero outputs at these subscripts on row P. The first two are parents of the last.
* For c=M, d=2 one has P_{−M}=0 and P_{−2}=1. Thus B_b, B_{2b}, B_C are all 1, again impossible.
* For c=M, d=(b−2)C we have x=p+2b. Now P_{−M}=1 and P_{−2}=0. The outputs at b, 2b and 3b+2 on row P are 0,1,0 with short sums 1,0,1, implying three ones on row B. Again the last has the other two as parents.
* For c=2, x=p+C we have P_{−b}=P_{−2b}=0. Thus B_2, B_M, B_{C+2} are all 1, again impossible.

Finally consider (c,d)=(b,M), with a=C. For −5C≤j<0 the active entries of P are exactly at

    −C, −2b, 2−b.

Indeed on the previous cut at the high end, the two ones are at −C and −b relative to p+T. The latter has the former as its parent. The negative sites with short sum one and zero output are −2b and 2−b. This yields the list, and all positive P_j with j≤5C vanish.

Then B_{−b}, B_M and B_{M+2} are 1 by the gates at the same subscripts on P. Since B_{−b}=1 we have p≥T+b. In particular the active P_{−C} is at a positive index and gives B_{−C}=1. Also B_{−2b}=B_0=0 since both P_{−2b} and P_0 have P_{−C} as a parent. The bit B_2 must vanish because B_{M+2} already has B_M as a parent. Directly the B entries at −2,−M,−3b−2,−4b−2 vanish. Hence the zero outputs at −2b,0,2 on B have short sum one and force D_{−2b}=D_0=D_2=1. As the first two are parents of the third this is impossible.

## 5. Conclusion

The surviving possibilities are c=M, d=2b and c=C, d=(b−2)C, precisely A and B in the table. No numerical checks are needed for these implications. In particular, if a weight-two state ever occurs, there must be a run of T−3b−3 zeros somewhere in the orbit. That is shorter than the gap already ruled out in one-more.md.
