# A repeated Pascal mask

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use h=2^m≥512, b=h−1, M=h+1, C=2h, T=bC−M. Write f for the four-delay candidate, defined at all nonnegative indices and extended by zero to negative indices. As usual f_0=1. Call a pair p<q with f_p=f_q=1 and p+q=n a representation.

**Claim.** Suppose n>4T. Let d be a positive integer and set

    r=d/gcd(C,d),   L=lcm(8,r).

If 2L≤h−7 and the T+d consecutive bits ending at n have period d, there are at least two representations. This includes every d dividing h²/2, since then r divides h/4. This is an exclusion under a local periodicity hypothesis. No such hypothesis has been proved for a general large n.

## A finite implication

Consider binary functions Y(a,j) of two integer arguments with

    Y(a,j)=E(Y(a,j+1),Y(a+1,j),Y(a+2,j−1),Y(a−1,j+b)),        (1)

where E indicates sum exactly one. For a=1,...,11 write a=2u+e with e=0,1. Define the mask condition

    (e=1 or u odd) and (u AND (j+u+e))=0.                     (2)

Only the low three bits of the second input of AND matter. Negative arguments there can equivalently be reduced modulo 8.

If Y vanishes at all these mask positions, it vanishes identically. Here are details of the small finite part of the implication, checked by `python3 -B axes_period.py` with assertions enabled. The program uses only the standard library.

Take any s divisible by 8. Use cells

    (k,a,j) ↦ Y(a,j+s+kh),   0≤k≤6, 0≤a≤11, −10≤j≤10.

The mask is invariant under this shift of j. In these coordinates the four input displacements in (1) are

    (0,0,1), (0,1,0), (0,2,−1), (1,−1,−1).

Keep a gate only when it lies entirely in the box. With every mask position set to zero, suppose a cell (3,2,j) with −4≤j≤3 is one. For odd j this already contradicts the mask. For even j enumerate all assignments to the following extra cells.

    j=−4    (2,2,−2) (1,11,−5)
    j=−2    (2,2,0) (2,2,2) (2,6,−1)
    j= 0    (1,3,3) (1,4,3)
    j= 2    (3,3,3) (3,6,−1) (4,2,−2) (4,5,−4)

In each of the 4+8+4+16 branches, the checker filters the 16 possible gate rows by the assigned bits and propagates every bit common to all surviving rows. Every branch reaches incompatible values or an empty list. This forces row a=2 to zero at all j, by varying s. With those zeros included in the box, an assumed one at (3,3,j), −4≤j≤3, gives a contradiction by the same propagation without any branch. This forces row a=3 to zero everywhere too. Row a=1 is already zero by (2). If three successive rows a−1,a,a+1 vanish identically, apply (1) in row a to force a+2, and in row a−1 to force a−2. This proves the implication.

The implication uses separate variables per cell. If two cells name the same scalar index the true array still satisfies all the required gates.

## Applying the implication

Extend i ↦ f_{n−i} on 0≤i<T+d to a bi-infinite d-periodic word y. The periodicity hypothesis ensures agreement on the whole specified interval, and d≤CL<T. Applying the recurrence at outputs i=0,...,d−1 gives

    y_i=E(y_{i+C},y_{i+M},y_{i+2},y_{i+T})

for every integer i by periodicity. This word is nonzero. Indeed a T-bit zero interval would propagate forward, and at its preceding index the long input rule forces that bit to be zero too, continuing back to f_0=1. Define Y(a,j)=y_{aM+Cj}. Then (1) holds since 2=2M−C and T=bC−M.

Suppose there is at most one representation at n. At each position (a,j) obeying (2), take two different integers v in [6,h−2] congruent to j+u+e modulo L. This interval has h−7 entries. Each index

    i=aM+(v−u−e)C = 2u+Cv−eb

is nonnegative with 2u+Cv<T, since T=(h−2)C+b and u≤5. The paired square in square.md gives f_i=1 because v>u, the low three bits are correct, and either we are on the second lane or u is odd. Also y_i=Y(a,j) because d divides CL. Both i lie below n/2. If Y(a,j)=1 we have two distinct representations. Thus Y vanishes at all masked positions, so vanishes identically by the finite implication. Since gcd(M,C)=1 this contradicts the nonzero word y.

## A version without periodicity of the word

The implication also limits how long the *same mask* can be missed across successive positions, even by an aperiodic word. This does not show that f supplies the whole mask away from its initial square.

Set Y(a,j)=f_{n−aM−Cj}. Suppose (2) forces Y(a,j)=0 for all 1≤a≤11 and A≤j≤B, where CM+CB<n. Set R=3h+14. For any desired j choose the representative of j modulo 8 in [−4,3] and translate the box so the desired j occurs in its k=3 slice. The largest displacement in the second argument is at most R. The same finite implication gives zero row 2 on [A+R,B−R] and then zero rows 1 through 3 on [A+2R,B−2R]. Gate outputs are valid because their scalar indices are below n.

To force a new zero at (a+2,j) use (1) at (a,j+1). The other required j arguments are j+1,j+2,j+h. This costs at most h positions at the right end for each new row. Thus rows 1 through C are all zero on

    [A+2R, B−2R−(C−3)h].

If this last interval [D,F] has at least h+M+2 entries, it is impossible. The indices aM+Cj for 1≤a≤C and D≤j≤F cover every integer between CM+CD and M+CF, by the complete residues of aM modulo C. That is more than T consecutive zeros in f at nonnegative indices. This proves a bound on missing a prescribed repeated pattern. Its scale in j exceeds the range of the known initial mask.

## One missing row

A stronger bound, with a larger finite verification, is

    lcm(16,d/gcd(C,d)) ≤ h−11.

Under this hypothesis a period d on T+d entries ending at n>4T also implies at least two representations. Set L′ to the left side. Then d≤CL′<T. Use (2) on rows 1 through 19 with the same definition, now reading four low bits. Since 0≤u≤9, choose a single v in [10,h−2] congruent to j+u+e modulo L′. This works because there are h−11 choices. As before, each masked one in Y gives a representation with smaller summand i≡aM modulo C. Two different rows give different smaller summands. Thus under the assumption of at most one representation, we have zeros on every masked cell with at most one exceptional row. If the first eleven rows obey all mask constraints, use the preceding finite implication. Otherwise the omitted row belongs to {1,2,3,5,6,7,9,10,11}.

For each such omission take the box

    0≤k≤12, 0≤a≤19, −19≤j≤19.

As before translate j by s+kh, now for s divisible by 16. Set all required masked zeros outside the omitted row. Impose (1) wherever its four inputs lie in the box. Require at least one 1 at k=6, 1≤a≤3, −8≤j<8. These nine systems are inconsistent. Thus the three full rows vanish by varying s, finishing the proof via (1).

Reproduce this step by `python3 -B axes_robust.py` with assertions on and the CaDiCaL command in the path. Version 3.1.0 was used. Every variable represents one cell. For each gate its output requires one or more inputs, excludes all input pairs and is forced by each of the four singleton assignments. The solver supplies a text LRAT trace. The standard-library Python checker ignores deletions, assumes the negation of each proposed clause in turn and re-derives the conflict by following only already verified clauses that force a literal or give an immediate contradiction. It requires an empty clause. No negative hints or unproved additions are used. In increasing order of the omitted row the run checked 33,536, 38,288, 32,288, 29,589, 29,121, 29,921, 29,921, 25,911 and 28,315 steps. These sizes can depend on the search version. A different verification may generate the same boxes and any checkable unsatisfiability proofs.

The stronger bound also covers the first one. If r is divisible by 16 this is immediate. Otherwise L′=2L and is a multiple of 16, so L′≤h−7 implies L′≤h−16.
