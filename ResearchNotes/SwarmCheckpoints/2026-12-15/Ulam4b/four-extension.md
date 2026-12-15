# Four delays, the next interval

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

This private research draft continues four-delay.md. It addresses the interval 3T<n≤4T, with the notation and prerequisites of that file. In particular b=h−1, h a power of two, M=b+2, C=2b+2, T=2b²+b−2. The four-delay membership word f has the initial 1 at index zero. The claim here is at least two distinct unordered pairs with different summands in f for every n in this interval. For 8≤h≤256 this follows from the earlier all-index result. For h in {512,1024,2048,4096} use bases in four_extension.cpp. It generates the recurrence through 4T, takes all p≤5b with f_p=1, and for every n in the interval verifies at least two f_{n−p}=1. These p are below n/2.

## 1. The two free rows and the known row

Suppose h≥8192. Write n=3T+bw+2r with 0≤r<b. This determines an integer w uniquely, with −1≤w≤2b. We first take 1444≤w≤2b. Use 0≤z<1440 and 0≤t≤15 and put

    p=b(w−z)−2t,     j=bz+2(r+t).
    A(z,t)=f_p,      U(z,t)=f_{3T+j},
    V(z,t)=f_{2T+j}, B(z,t)=f_{T+j}.

Here p ranges within (0,T), so A is given by the three-delay formula. All these p are distinct by reducing modulo b, and are less than n/2. Since p+3T+j=n, every A=U=1 supplies a distinct smaller summand.

Write E for the indicator of exactly one true entry. For t≥1 and z≥2 the recurrence implies

    V(z,t) = E(V(z,t−1),V(z−1,t−1),V(z−2,t−1),B(z,t))
    U(z,t) = E(U(z,t−1),U(z−1,t−1),U(z−2,t−1),V(z,t)).

These are necessary conditions without any hypothesis on the period. In particular the values of U and V at time zero may be left free. We will force a hit on each of two disjoint intervals of z using only A and B.

## 2. Uniformity of the two known arrays

For the low side of A put y=w−z and suppose 5≤y≤h−20. At t=0 the bit is [y≠1 mod 4]. At 1≤t≤15 use the three-delay formula at row y−2 and time b−t. The half-time s is h/2−e with 1≤e≤8. Every relevant start is left of the central cut. A prospective start 4l has l<h/2, so the test that l is a binary submask of s depends only on l mod 8 and e. Thus the mask for this z depends only on y mod 32. The checker uses the representative y=2048+(w mod 32)−z at h=8192.

For h+5≤y≤2b, the t=0 bit is [y≠0 mod 4]. At positive t every relevant start is on the right. The starts 4l−1 and their triples use the same test as the low-side pattern at y+1, with l<h/2. Indeed y−2≤2h−4, so no right start with l=h/2 contributes. Thus this side uses the low masks with phase w+1 mod 32.

For B let B_z(v)=f_{T+bz+2v}, so B(z,t)=B_z(r+t). The checker uses 0≤z≤1680. For all h≥8192 these rows on 0≤v≤b are obtained from h=8192 by inserting copies of the 1024 columns 7100,…,8123. To see this, the input A_z(v)=f_{bz+2v} is in the low spatial part of the three-delay formula. Once v≥7000, the prospective submask indices are at most 421, and the time test depends only on v modulo 1024. The two starting rows B_{−2} and B_{−1} have supports {0,1,b} and {1} respectively by the end calculation of four-delay.md §C. In particular insertion preserves these rows including their endpoints.

The checker tests 1024-periodicity over [7000,8191] for every B_z at the representative. Use

    B_z(0)=B_{z−2}(b),
    B_z(v)=E(B_z(v−1),B_{z−1}(v−1),B_{z−2}(v−1),A_z(v)).

Insertion preserves both the endpoint equations and all adjacent column transitions, proving the assertion by uniqueness. A crossing of b uses B_z(v+b)=B_{z+2}(v). Positions beyond the checked z range are never needed in a crossing.

To reduce a time r, preserve r if r<7100, preserve b−r if b−r≤64, and otherwise use 7100+((r−7100) mod 1024). This preserves the test for crossing b after every increment from 0 to 16. It preserves all required B entries because in the middle case the shifted representative is at most 8139. In the last case the shift either wraps to a fixed small time or remains at a fixed distance from the end, with the same residue modulo 1024. The checker also uses this reduction on the shifted time of §4 below.

## 3. A finite exclusion test with no initial state supplied

Here is pseudocode for Dp::run. It tests a half-open interval of z with a fixed choice of the masks A and B. Assume there are no hits there. Keep the two preceding columns of U,V, initially empty with heights −1. A column of height a stores times 0,…,a. Keep all possible states with the current heights.

* At z set c=min(15,1+min(previous heights)).
* From each state choose the two time-zero bits freely. Compute the new V column through time c, then U through c, by §1. These computations only need times through c−1 in the preceding columns.
* Discard the branch if U and A coincide at a 1 at any of the computed times, including zero. Keep the last two columns, merging identical states. If no state remains, return z+1 as the exclusive end of a successful interval.
* When the number of states exceeds the chosen limit, reduce the newer height by one and truncate both columns to at most that height. Merge identical states again. Repeat until within the limit.

No actual no-hit solution is lost under truncation. Indeed its projected state is still in the list and every later computation uses only retained bits. Height zero on both columns leaves at most 16 states, below either limit. The storage omits time 15 after its test, since a subsequent column can need at most time 14 from its predecessors. Dp::run reports failure when no contradiction was reached, with no conclusion inferred from such a report.

The implementation packs four words of 15 bits each in one 64-bit integer. For three known bits besides a current bit x, the new bit equals x if their sum is zero, 1−x if it is one and zero otherwise. The table in launch computes eight steps from a toggle mask and an enable mask, then up to seven more by a second lookup. The masks are obtained from the exclusive OR and intersection of the two previous columns, together with the extra input. Full states are compared on hash collisions. The limits 176 and 1450 only affect when information is dropped.

For every r in [0,8191) and every w mod 32, the checker verifies the following. Use the high masks starting at z=0. Run the test, restart at the successful exclusive end and run again, obtaining two disjoint successful intervals with final exclusive end P. Use the low masks starting at z=P+24 and likewise obtain two successes with exclusive end at most 1440. A mask of B is reused at another r only after an exact comparison through the end used. When w−h≥P+4, every z of the first two intervals has w−z≥h+5, hence the high calculation applies. Otherwise z≥P+24 gives w−z≤h−21 and the low calculation applies. Each pair of successes supplies two different p's.

## 4. The short remaining range

For −1≤w<1444 rebase as

    n=2T+b(2b+1+v)+2s,   0≤s<b.

If r>0 then v=w and s=r−1. Otherwise v=w−2 and s=b−1, with w≥1 from n>3T. Thus −1≤v<1444. Try a from 6 to 236, j odd from 1 to 15, and put

    u=b−j,  k=[u>s],  t=(s+j) mod b,
    q=b(2b+1−a−2k)+2u,   p=T+b(v+a)+2t.

Then p+q=n−T, p≥T and q+C<T. The last inequality follows already at a=6. The checker tests f_q and B_{v+a}(t). Every active q here is strong in the sense of four-delay.md §B since u is a positive even time and the three children are in the following triple, all below T. The code also checks the three children directly. The active q test lifts at fixed a,j,k, since the row is within 240 of 2h, the half-time is h/2−(j+1)/2, and the right-hand submask index is a fixed bounded positive distance below h/2. All such comparisons are unchanged for h≥8192. The t test lifts by §2. Distinct choices of a,j give distinct q by unique coordinates. Two passing choices yield two pairs for n by the one-step transport argument of four-delay.md §B.

At the representative there are 53 cases without two such choices. For those use the low masks directly with w=v+2[s=b−1], r=(s+1) mod b, z<min(1440,w−4). The checker verifies w≥6 and two successes as in §3. Here 5≤w−z≤1445, entirely on the low side. The reduction of s in §2 also preserves the entries at r+t for 0≤t≤15, since for s<b−1 this adds at most 16 to s and for s=b−1 the new r is zero. Thus the supplementary checks lift as well.

## 5. Dependencies and scope

Compile with C++17, 32-bit int and 64-bit unsigned integers, and leave assertions enabled. The only library used is the C++ standard library. From this directory run

    clang++ -O3 -std=c++17 four_extension.cpp -o four_extension
    ./four_extension 0 14
    ./four_extension 15 24
    ./four_extension 25 31

The three invocations together cover all 32 phases. The initial one also runs the finite bases. With no arguments the executable does the entire check at once. This proves an additional interval uniformly, conditional on the earlier proof and verification of the finite calculation. At n>4T a further unconstrained row is needed if the same approach is used. Repetition of the calculation at any fixed number of layers would still leave the unbounded tail open.
