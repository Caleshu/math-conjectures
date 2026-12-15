# A support test for an arbitrary state

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary note. Here b is any odd integer at least 7 and

    M=b+2,  C=2b+2,  T=bC−M=(b−1)C+b.

Use the four-delay word f with negative entries zero, initial entry one, and at positive indices the indicator of exactly one 1 among the four entries 2,M,C,T positions earlier.

Let I=[p,p+T) with p≥0, and S={s in I : f_s=1}. Define the signed set L by

    d = 2t + bz − ℓT − c,
    c in {2,0,−b,−2b},   ℓ in {0,1,2},   0≤t≤b−2+ℓ,   0≤z≤2t,

using integer parameters.

**Claim.** For each s in S with s+M in I, there is another s′ in S with s−s′ in L. Also, if S consists of two sites and I ends with two zeros, their positive difference is either 2 or congruent to one of 0,−2,b,M modulo C.

The argument uses the scalar long delay and works without a lower bound on p such as p≥bT. It is a necessary condition on the positions of ones. It does not give a lower bound of two on the number of representations of an arbitrary large sum.

## A path argument

From any integer i<p consider directed steps to

    i+T−a,        a in {0,2,M,C}.

Stop on first reaching I. Such paths terminate, since all steps are strictly positive and at most T. If i is active, it has an active successor by the equation at i+T. Hence an active site must have a path to S. Moreover if all but one of the successors are zero, f_i equals the remaining successor whenever i+T>0, again by that equation.

Fix s with s+M in I and suppose it has no such s′. Put

    x=s−(b−2)T,     y=x+2,
    u=x−b if s+C is in I, and u=x−2b otherwise.

Every path from x,y or u ending in S takes m=b−2+ℓ steps with 0≤ℓ≤2. The lower bound follows from s+2 in I. For the upper bound, (b+1)(T−C)>(b−1)T+2b−1, the largest possible distance to an endpoint. Summing the a values gives 2t+bz with the indicated bounds. Thus any endpoint in S must be s.

From u the required sum of the a values is ℓT−b or ℓT−2b. Only ℓ=1 is possible. If u=x−b all b−1 choices must equal C. If u=x−2b the sum is (b−1)C−b, so the choices equal C except for one M. The last choice must be M in this second case, since the penultimate site for a final C would already lie in I. Conversely these prescribed lists do make paths first reaching I at s. This follows from s+C in I in the first case and s+M in I in the second, since the penultimate site is then below p.

Work backwards along this unique path. Every other successor at each vertex has value zero, as it has no path to S. The prescribed positive successor is i+T−a with a>0, so i+T is strictly positive. Thus every vertex on the path is active, including u. In particular u≥0 and x>0.

From x to s the sum is ℓT, possible only at ℓ=0 with all choices zero. From y it is 2+ℓT, possible only at ℓ=0, with exactly one choice equal to 2. These statements use T>(b−1)C and 2T>bC. For 0≤j≤b−2 put x_j=s−jT and y_j=x_j+2. All x_j are active by the path from x, whose equations have positive outputs since x>0. Also y₀ has bit zero since −2 belongs to L. For each j≥1 the only possible active successors of y_j are x_{j−1} and y_{j−1}. Indeed y_j is reached from y by zero choices, and a path from there to S cannot use M or C. Thus the equation at y_{j−1} gives

    f_{y_j}=1−f_{y_{j−1}}.

As b−2 is odd, y is active. But x and u are both short parents of y, a contradiction.

## Two sites away from the right edge

Assume S consists of two sites, both with M more positions available, and let d be their positive difference. We have d and −d in L. Use c,t,z,ℓ in an expression for d, and primed variables for −d.

If ℓ≥1 then d+c+ℓT≤(b−2+ℓ)C requires ℓ=1, c=−2b and d≤b. The deficit (b−1)C−(d+c+T)=b−d is less than b, so every one of b−1 steps has a=C. Hence d=b. Suppose from now on ℓ=0. If ℓ′=0 then c′−d=2t′+bz′ forces c′=2 and d=2. Otherwise put j=ℓ′ in {1,2}.

Write c=αC−βb with (α,β) respectively (1,2),(0,0),(0,1),(0,2) in the four cases defining L, and likewise for c′. Put e=2t−z, e′=2t′−z′. Addition gives

    (t+t′)C−(e+e′)b
      = (j(b−1)+α+α′)C + (j−β−β′)b.

Consequently t+t′ equals j(b−1)+α+α′ modulo b. It lies between j(b−1)+α+α′−2 and 2(b−2)+j. The lower bound follows from nonnegativity of the deficits and 3b<2C. Thus equality holds with j(b−1)+α+α′, and e+e′=β+β′−j. Now d=(t−α)C+(β−e)b where −1≤j−β′≤β−e≤β≤2. Reducing modulo C gives the stated four residues.

## Near the right edge

Suppose S has two sites s−d and s with 3≤r=p+T−s≤M. We prove that d belongs to

    {2,b,2b,M,C,b+C,T−M,T−C,T−b,T−2b}.

Write A(j)=f_{s−T+j} and B(j)=f_{s−2T+j}. Suppose d avoids the displayed set. Then

    A(0)=A(2)=1,
    A(−b)=A(b)=A(2b)=A(M)=A(C)=0.

For j=0,2,−b apply the gate at s+j, using its value and the three short inputs in I. In order, the outputs are 1,0,0 and the short sums are 0,1,0. For j=b,2b,M,C with j≥r use I directly. If b<r, use the gate at s+b, whose output and all short inputs vanish. All these checks use only the excluded distances and the fact that s is the last site of S.

If d differs from T−C−2, then A(C+2)=0 as well. The gates at A(M), A(C), A(C+2) each have short sum one. The long parents B(M), B(C), B(C+2) must all be active. This is impossible because the last has the first two as short parents.

In the remaining case d=T−C−2, put q=s−T+2. Both q and q+C are active. The positions

    q−b, q−2b, q+2, q+b, q+M, q+C+2

are inactive. Indeed for each position before I apply the gate T positions later, with output and short parents all zero in I. The other positions are zero directly from I. For the checks before I the later offsets from s are among 2−b,2−2b,4 and the required gaps follow from d=T−C−2. The short sums at q+2, q+M, q+C+2 are each one. Their long parents would all have to be active, but the third has the first two as short parents. This rules out the remaining case.

Since T=(b−1)C+b, every distance in the displayed set except 2 has one of the four residues. This finishes the support test.

## Scope

For a state with a 1 at either of its last two sites the second assertion need not be applied. For instance a drop to two ones under a one-position shift guarantees that the new last site is zero, but does not immediately control the penultimate site. No claim of a three-bit bound is made here.
