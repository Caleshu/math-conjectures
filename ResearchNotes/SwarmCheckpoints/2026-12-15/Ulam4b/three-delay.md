# Three-delay part of the Cassaigne–Finch problem

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private research draft. This is a proposed computer-assisted proof. It has not had external review. Its precise scope is all of Conjecture 1.1(a) in the residue class 3 modulo 4, and the occurrence and position of the fourth even term in 1.1(b). It does not claim exclusion of fifth terms. The two verification programs are core.py and bands.py. Run each under CPython 3.11 or newer with assertions enabled. They require only the standard library.

## 1. Problem and reduction

Take b ≡ 3 mod 4, b≥7, d=b+1=hq, where h=2^m≥4 and q is odd. We use ordinary Ulam sequences with distinct summands. Finch's 1992 Conjecture 3, restated by Cassaigne and Finch in 1995 at p. 50 as Conjecture 1.1, specifies the three even elements 4, 2b+4, 4b+4 and, only for q=1, one more equal to 4b²+2b−4. Cassaigne and Finch proved their 1 mod 4 case. The 1995 statement already includes the requirement that there be no fifth even.

Use D={2,b+2,2d}. Put f_i=0 for i<0, f_0=1, and for i>0 set

    f_i = [sum_{a in D} f_{i-a} = 1].

This generates the membership of odd numbers b+2i under the proposed even set 2D. It is valid until a further even is inserted. For the value 2b+2n, the odd pairs are indexed by p<q' with p+q'=n and f_p=f_{q'}=1. Distinct even pairs contribute once each at n=4,b+4,2b+4. No other source of representations exists.

The start can be checked directly. Through index 2b+4 the even indices present are 0,2,…,2b. The odd indices present are b+2+4j through 2b+3, by the recurrence. For n<0 or n=0 no pair contributes. For even n with 2≤n≤2b the choices from even indices alone give one at n=2 and n=4, and at least two from n=6 on. At 4 the extra even pair prevents uniqueness. At 2b+2 use smaller indices 2 and 4, and at 2b+4 use 4 and 6. For odd n there is nothing before b+2, a single pair at b+2, and a pair plus an even pair at b+4. From b+6 through 2b+3 one can use b+2 and b+6 as the respective odd indices. Thus below and through this range precisely the desired even terms occur. The calculation is a simultaneous induction on the integer value since all summands are positive.

For q=1 put n*=2b²−2. For q≥3 put K=(2h+9)d. The claims we prove for odd pairs are

* For q=1 and 2b+5≤n≤n*, there is exactly one pair if and only if n=n*.
* For q≥3 and n≥2b+5, there are at least two pairs.

The first statement implies that the fourth even is 2b+2n*. In the notation of §6 of the 1995 source the shift is y_{2d+i}=f_i, the upper sum is n*+4d, and the strict lower cutoff is n>b+4. Together with the direct start this also gives Conjecture 6.1 there. The second statement implies no further even and hence eventual periodicity, since a deterministic finite window of length 2d generates the odds and cannot reach the zero state. Indeed, after any last 1 a new 1 occurs 2d steps later if all intervening terms vanish. The same argument with a last 1 before a gap forbids any 2d consecutive zeros at nonnegative indices.

## 2. Array of the three-delay recurrence

Write F_z(t)=f_{bz+2t}. Canonical coordinates use 0≤t<b and integer z. They are unique since 2 is invertible modulo b. Negative z in canonical coordinates gives f=0, including z=−1 since an odd index below b is absent. The wrap is F_z(t+b)=F_{z+2}(t). For 1≤t≤b and z≥0 the recurrence takes the form

    F_z(t)=E(F_z(t−1),F_{z−1}(t−1),F_{z−2}(t−1)),

where E is the indicator that exactly one argument is 1.

Here is a common formula on the ranges 0≤z≤2h+1 if q≥3 and 0≤z≤2h−1 if q=1. All positions in the description are restricted to that range. At t=0 all z except 1 mod 4 are present, with one change for q=1. In that case, for z>h take all z except 0 mod 4. At t=1 take {0,1}. At t=2s with s≥1 take

    4j      if j is a binary submask of s and 2j<s,
    4j−1    if j is a binary submask of s and 2j>s.

At t=2s+1, s≥1, replace each point for 2s by itself and the two following positions.

To prove this, every internal length-three interval of the t=0 word has at least two ones. Thus t=1,2 give {0,1} and {0,3}. In an even row the indicated points have separation at least three. Consequently the next row indeed consists of triples. A triple starting at z alone produces z and z+4 in the following row. Starts at distance four cancel the common endpoint. Distance three is possible only across the center, when the two inner endpoints both disappear. Equivalently use Pascal addition modulo two separately on the two sides. More explicitly, for a start 4j on the left, the two outputs correspond to j and j+1 at stage s+1, and the same holds with a shift of −1 for a start on the right. Each retains its side unless 2(j+1)=s+1 on the left or 2j=s+1 on the right. These two exceptions occur together by submask complementation and give the two suppressed inner endpoints at distance three between starts. At the boundary for s odd the two possible contributions to an even central coefficient are equal by symmetry, so that both cancel. When s is even and positive the coefficient at the center already vanishes. The binary submask test is Pascal parity by factoring (1+X)^s in characteristic two. A positive s cannot have j=s/2 as a submask.

It remains to check t=b=2(d/2−1)+1. For q≥3 the submasks j=0,…,h/2−1 are all present in s=d/2−1 and are on the left. They supply the triples starting at 4j. For z≤2h−1 no further triple intrudes, since j=h/2 is not a submask. For q=1 the same submask range splits between j<h/4 and j≥h/4, shifting each triple on the right one place left. In either case F_z(b)=F_{z+2}(0) throughout the required range. With F_0(0)=1 and F_1(0)=0 this verifies the formula in increasing index order.

## 3. Counting all lengths of the common prefix

For sums use n=bw+2r, 0≤r<b. In our range w≥1. For ordered pairs let the two canonical coordinates be (z,t),(y,u). Then for k=0 or 1,

    z+y+2k=w,     t+u=r+k b.

The total ordered count includes the possible diagonal. Hence exactly one unordered distinct pair is equivalent to ordered count 2 or 3, and two or more correspond to count ≥4.

For q=1 the upper cutoff n* means w≤2h−4 or w=2h−3 and r≤h/2−2. Equality occurs precisely at w=2h−4,r=h−2. Every summand then has z,y<2h. For q≥3 we first treat w≤2h, using only summands with z,y<2h as a lower bound. The common starting condition is w≥3, or w=2 and r≥3, or w=1 and 2r≥qh+4.

Here are details of the fixed-point verification in core.py. The bit order is least significant first. Write r=Rh+r0 and w=Wh+w0, and similarly t=Th+t0, z=Zh+z0 and u=Uh+u0, y=Yh+y0. All low parts have m digits with leading zeros allowed. Z and Y are 0 or 1. The two equations above become

    z0+y0+2k=w0+cz h,       Z+Y+cz=W,
    t0+u0+k=r0+ct h,        T+U+ct=R+kq.

Start one path for each k with carries 2k,k. At each pair of input digits of w0,r0 the path guesses the digits of z0,t0. The digits of y0,u0 are forced modulo two and the new carries are the integer quotients. Carry along a membership test for each summand. Its state after two digits stores the parity of t, the residue v of z modulo four, the preceding digit of t, an increment carry for v=3, a submask comparison flag, and flags for the low time being zero, being all ones, and the low spatial index being zero. The comparison uses j=floor(z/4)+[v=3]. Its incoming digit aligns with the preceding time digit of s=floor(t/2). Reject a set bit of j lacking its mate in s. Otherwise remember the bit of j at the highest 1 of s, or a special flag for s=0. For j a submask of positive s that bit is 0 exactly when 2j<s. This realizes §2, including t=1 and the special t=0 word. Dead submask comparisons with low time zero are retained until the upper time bits are known.

The two summand tests can be sorted as an unordered pair of states because the continuation counts are invariant under swapping them. Each branch still counts with multiplicity. Intern each tuple of k, both carries and both tests. At a fixed input prefix store the sparse vector of multiplicities truncated at four. Truncation commutes with nonnegative sums and products followed by truncation. Track also the digit place capped at 4 and the values of w0, its in-length complement, r0 and its complement capped at 3,4,3,2 respectively. Before the last digit these counters and the last digit also decide the half-interval tests. Every reachable vector with counters is explored once. Every transition is considered as a possible end of the low part from m=2 on if q≥3, or m=3 if q=1.

For q=1 the terminal test simply uses zero upper time blocks and excludes all-ones low time. For q≥3 group upper time blocks into {0},{1},[2,q−2],{q−1}. For T≥2, positions z<2h can only be on the left, and j<h/2 for those positions. Thus T=2 represents all such T for membership. When T=q−1 exclude t0=h−1. For two block intervals [a,b'],[c,d'] the multiplicity of the upper equation at N=R+kq−ct is

    min(4,max(0,min(b',N−c)−max(a,N−d')+1)).

This and the flags R=0, R=q−1, and comparison to floor(q/2) give finitely many signatures. All occur already at odd q≤21. To check the reduction, the inner difference plus one is the minimum of b'−a+1, d'−c+1, b'+d'−N+1 and N−c−a+1. Apart from lengths, these are ±R plus a multiple of q and an integer of absolute value at most 6. The two potentially varying ramps for a long interval start or end at most five steps from a boundary. More explicitly, the rising term is R+(k−i)q+1−ct−c0−a0 with a0,c0 in {−1,0,1,2}, and the falling term is −R+(i'−k)q+1+ct+b0+d0 with b0,d0 in {−2,−1,0,1}. When both R and q−R are at least 9 each is already ≤0 or ≥4. For q>21 replace q by 21, preserve R if R≤8, preserve q−R if q−R≤8, otherwise use 9,10,11 to retain the comparison to floor(q/2). This preserves all truncated counts and flags.

For speed the checker packs the 43 signatures into 24-bit fields. The verified number of interned nodes is 5659. Each contributes at most 4×2×16×4 per field, so there is no inter-field carry. The full search visits 22,797 states with counters. The frontier becomes empty at depth 11, proving closure for arbitrary m. This is not a test up to a chosen exponent.

## 4. A bounded-width calculation for q≥3

The remaining checks use bands.py. We describe the exact finite reduction, including the parameter pumping steps, here. Define the table of F_z(t) on 2h−4≤z≤2h+13 and 0≤t≤b. For the first six rows use §2. Form each further row in increasing z by taking F_z(0)=F_{z−2}(b) and applying the recurrence in t.

Divide the time coordinate into q blocks, t=Bh+x with 0≤x<h. For h>64 rows of the table are obtained from h=64 by repeating the segment of offsets 32 through 47 in each block a total of 1+(h−64)/16 times. For q>33 use q=33 and repeat the pair of blocks 16,17 a total of 1+(q−33)/2 times. Spatial row labels here are relative to 2h.

Here is a proof of these rules. At offsets z−2h=−4,−3,−2,−1,0,1 respectively the six initial rows have the following supports, obtained from §2.

* t=0 or h−1, plus x in {h−2,h−1} when B≥1.
* x=h−1.
* t=0, plus x=h−1 when B≥1.
* t=0 or B=1.
* t=0, or B=1 with odd x, or odd B≥3.
* Both B and x odd.

Hence both repetition rules hold on these rows. On the finite representative tables the program checks exact 16-periodicity within x=24,…,61 for h=64 and two-block periodicity on B=10,…,32 for q=33. The repetitions preserve the initial and last columns. Every adjacent pair of columns of a repeated word, including across the new seams, already occurs in the old word. This verifies the recurrence on every added part and preserves the wrap equation at t=0. By uniqueness of the successive rows, pumping gives precisely the required table. The two operations commute. Thus only h=4,8,16,32,64 and odd q from 3 to 33 are needed.

### 4.1. Finishing the early sums

For n≤2K we have w≤4h+20, with a possible extra value 4h+21 only at b=11, since 2K/b=4h+18+(4h+18)/b. For w>2h use the following candidate pairs. Choose z and u. Put k=[u>r], t=r−u+kb, y=w−z−2k. Require z>y and F_z(t)=F_y(u)=1. These conditions give distinct summands and distinct unordered pairs for distinct (z,u), by the unique coordinates. Write A for the times in [0,b) within seven units of one of 0,h,2h,3h,4h,d−3h,d−2h,d−h,d.

* For 2h+1≤w≤2h+9 take z in the table and u in A. Use 0≤y≤13.
* For 2h+10≤w≤4h take z=2h+2,…,2h+8 and u in {0,h−1,2h−1}. Use 0≤y<2h.
* For 4h+1≤w≤4h+20, including the extra value at b=11, take z,y both in the table and u in A.

For every candidate the valid r are a mask of b bits. The two shifts of the row mask by u or u−b give the two carry cases. The union of the intersections with the masks accumulated earlier must cover all r. This is checked by anchors.

Here is a detailed reduction of the anchor tests. It suffices to lift each pair used for a representative to a genuine pair, preserving distinctness.

First reduce q to 33 if q>33, with h fixed. Write r=Rh+s, 0≤s<h. Preserve R when R<16, preserve q−R when q−R≤8, and otherwise replace R by 16+(R mod 2). Keep s. Normalize an anchor as u=Ih+e with 0≤e<h before doing any carry calculation. Because h≥4, we have I∈[0,5] or I∈[q−5,q−1]. Lifting the anchor keeps its offset from the beginning or end of the time interval. It preserves u>r and gives an injection on distinct anchors. The block of t is

    R−I+kq+floor((s−e−k)/h),  k=[u>r],

where the floor is −1 or 0. For a middle R this block is at least 10 in both problems and has unchanged parity. To see this, for a low anchor k=0, and for a high anchor k=1. If R<16, a low anchor gives either the same nonnegative block or one at fixed distance from the end, and a high anchor gives the same block. If q−R≤8, a low anchor gives a block at fixed distance from the end. A high one gives either a fixed small block or a block at fixed distance from the end. In all cases blocks at fixed distance from the end are at least 10 in the representative and the original. The within-block offset is unchanged, so §4 gives the same table entries. For small y≤13 outside the table use §2. At a far-end anchor the large-time membership is fixed by u modulo h since y<2h−4 and the relevant j is less than h/2.

Next reduce h to 64 if h>64. Preserve s when s<32, preserve h−s when h−s≤16, and otherwise replace s by 32+(s mod 16). Use the original anchor label u=Ih+e, with I among 0,…,4 or q−3,…,q and |e|≤7. The comparison u>r is preserved. In t the offset to normalize is s−e−k. Its adjustment is from −8 to 7. In the middle case it lies in [24,h−10] and maps to [24,54] with the same residue modulo 16. For a retained low s the adjusted offset either wraps at the beginning or stays below 39. For a retained high s it either wraps at the end or stays within 24 of the end. The offset in the new block, if there is a wrap, is within eight of a boundary. In every case §4 preserves the corresponding table entry. In particular the periodic region runs from 24 to h−3 after insertion, and the first 32 and last 16 offsets are preserved literally or by distance to the end. The same argument applies to the anchors themselves. Representative labels lift injectively, with coincidences among the listed anchor centers independent of h. For y≤13 the test outside the table at u uses the same small u or uses a large u with fixed residue modulo 8, by §2.

For the middle range of w we also reduce v=w−2h when h>64. For 10≤v≤h use 12+(v mod 4), for h<v<h+12 retain v−h, and for v≥h+12 use 64+12+(v mod 4). Indeed y=v−(z−2h)−2k always lies in [0,2h−2]. At u=0 membership means y is not 1 mod 4. At u=2h−1 membership means y is not 3 mod 4. At u=h−1 the missing class is 3 mod 4 for y<h−1 and 2 mod 4 for y≥h−1. These tests follow directly from §2. In the first v range y≤h−2 and in the third y≥h+2. In the second the distance to the cut is preserved. The first and last ranges of w in the list of candidate pairs retain their offsets from 2h and 4h respectively, so that all row tests and strict order comparisons are preserved.

## 5. Excluding a unique pair at any later sum, q≥3

Suppose n>2K and at most one unordered pair occurs. Write G_z(t)=f_{n−bz−2t}. At all coordinates used below it satisfies

    G_z(t)=E(G_z(t+1),G_{z+1}(t+1),G_{z+2}(t+1)).

The output indices in the original f recurrence are positive since n>2K. At indices from 0 through K at most one coincidence F=G=1 is possible. Distinct indices give distinct pairs since each is less than n/2.

First use z=2h−1,…,2h+8 and 0≤t<2h. The corresponding indices do not exceed K. The routine strip computes all possible ten-bit G columns backwards from time 2h−1, allowing the two new upper bits to be arbitrary on each step. It keeps a flag if either of the first two bits was nonzero at a time from 1 through 2h−1, and the least number of coincidences for each state with flag, discarding costs above one. In all cases no flagged state survives. For h=64 the program checks equality of the entire state dictionary after processing offset 48 and after offset 32 in each block. Therefore the same backwards transitions over 47,…,32 can be repeated arbitrarily. Changes of q beyond 33 leave the first two blocks unchanged. This proves vanishing of the first two rows on 1≤t≤2h−1 for every parameter.

Now descend through z=2h−2,…,0. If the next two rows vanish on times 1 through 2h−1, then G_z is constant on 0 through 2h−1. Each such F row has at least two ones there. For residues 0 and 2 use t=0,2h−1. For z=4j+1 use t=2j+1,2h−1. For z=4j−1 use t=0,2j. Thus every constant is zero. In particular rows 0 through 3 vanish on this interval.

If there is any remaining nonzero entry on rows 0 or 1 at times in [2h,b), let r be the greatest such time and z0 the least such row at r. For the next h+4 times the two rows vanish, first by maximality and then by G_z(b+t)=G_{z+2}(t). The wrapped times satisfy t≤h+3≤2h−1. Inductively at time r+j the first nonzero entry on rows z≥0 is at z0+2j. Indeed the two initial zeros in a new column force the remaining zeros successively until the first 1 is forced by the preceding column. Denote the two bits following this leading 1 by B_j,C_j. Then

    B_{j−1}=1−B_j,     C_{j−1}=[1+B_j+C_j=1].

In particular C_j=B_j up to j=h+2. If B_j=0 then B_{j+1}=1 forces C_j=0. If B_j=1 then B_{j+1}=0 and B_{j+2}=1 force C_{j+1}=0 and hence C_j=1. For one phase e in {0,1}, the leading 1 is followed by two ones at every j≡e mod 2 in that range.

The routine moving checks both phases and both z0 choices. It counts F hits at (z0+2j+a,r+j) for j in {0,1,h−1,h,h+1,h+2,h+3}. Use a=0 and additionally a=1,2 if j≤h+2 and j≡e. At least two hits occur. The tests reduce as in §4.1, with shifts by 0,1 or h plus an offset of absolute value at most three. For the q reduction a middle R moves by at most two blocks and a crossing of b can occur only in the retained last blocks. For the h reduction the extra adjustment after wrapping is at most four, since b=qh−1. Small z before wrapping needs only the low two time bits at times at least 2h, and after wrapping at j=1 the only wrapped time is 0. A crossing of b subtracts b and adds two to z. For j=0,1 the small z values are ≤7 after any wrap. Otherwise all rows have offsets in [−4,13] from 2h. All tested indices are at most (2h+9)b+2h+4≤K, and are distinct since the step between successive leading indices is 2d>2b. The recurrence for the two following bits uses indices still less than 2K. This contradicts the single allowed coincidence.

Consequently G vanishes at rows 0,1 throughout 0≤t<b. Rows 2,3 now vanish too by the reverse rule for t≥1 and by the initial interval at t=0. The indices bz+2t in these four rows cover every integer from b through 4b−2. This supplies a forbidden block of at least 2d consecutive zeros in f, since n>2K. It closes the proof for q≥3.

## 6. Remaining issue

For q=1 the fourth even contributes a fourth delay T=2b²+b−2. The preceding reverse rule then has the extra input f_{n−bz−2t−T}. The strip, constant rows and moving-front proof cannot be carried over without controlling that input. The fourth term itself does not suffice to prove regularity.
