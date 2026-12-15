# A missing residue modulo three forces a period

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private supplementary proof for h=2^m≥512, b=h−1, M=b+2, C=2h and T=bC−M. Use the exact four-delay candidate f from four-delay.md. Every index here is an index of an odd Ulam candidate. The notation E means that the argument sum is exactly one.

**Claim.** Let n>4T and suppose there are at most one unordered pair of distinct active indices summing to n. Every interval of 5T+2C consecutive positions in [0,n] contains an active site in each of the three classes modulo three.

More precisely, a missing residue on any such interval forces the word to be periodic from an interior position onwards, with a period 3T for even m or T+2 for odd m. The forced periodic word with the missing residue gives at least two pairs at every sum at or after the end of the interval.

## 1. Deriving a period

Suppose an interval of length D=5T+2C ending at a≤n misses a class. Put G_i=f_{a−i} for 0≤i<D. There is c modulo three such that G_i=0 whenever i≡c. Throughout the interval, whenever all entries in the equation are available,

    G_i=E(G_{i+2},G_{i+M},G_{i+C},G_{i+T}).

Every such output has positive original index. A zero output cannot have just one active input and two active inputs force a zero output even if other inputs have not been specified.

### Even m

Here b≡0, the three short delays are 2 modulo three and T≡1. Use i≡c+1. For 0≤i<D−T we have G_i=G_{i+T}, as all three short inputs vanish. For 0≤i<D−3T set

    s_i=G_{i+T+2}+G_{i+T+M}+G_{i+T+C}.

Then G_i=[s_i=1], by the equation at i+T where G_{i+2T}=0. The three short inputs at i+2T are copies of those in s_i by the equality on c+1. Thus

    0=E(s_i,G_{i+3T}).

If s_i≤1 then G_i=G_{i+3T}. In general G_i≤G_{i+3T}. For 0≤i<D−4T−C equality holds in every case. Indeed if s_i≥2, apply the inequality at i+T+e for e=2,M,C. At least two short inputs at i+4T are active, so G_{i+4T}=0. This is G_{i+3T}.

It follows that G_j=G_{j+3T} for 0≤j<T. For j≡c this is given and for j≡c+1 it has just been proved. For j≡c+2 compare the equations at j and j+3T. Their long inputs vanish and their short inputs agree by the equality on c+1. This yields the period 3T on [0,4T).

### Odd m

Now M≡0, C≡T≡1. Write H=T+2=b(2h−1), divisible by three. For i≡c+2 put B_i=G_i. At i, i+M and i+2 the equations give

    G_{i+2}=B_i XOR B_{i+M},
    B_i XOR B_{i+M}=E(B_{i+M} XOR B_{i+2M}, B_{i+2M}, B_{i+H}).

Here 2M=C+2. These identities hold for 0≤i<D−T−M. If B_{i+M}=0 and B_{i+2M}=1 then B_i=0. Otherwise B_i=B_{i+H}. In particular there is no pattern 101 along the three sites i,i+M,i+2M, and B_i≤B_{i+H}.

For 0≤i<D−2T−M−2 there is equality. Otherwise B_i=0, B_{i+H}=1, B_{i+M}=0, B_{i+2M}=1. The inequality at i+2M gives B_{i+H+2M}=1, and the exclusion of 101 at i+H gives B_{i+H+M}=1. But an increase at i+M would require B_{i+2M}=0.

This proves G_j=G_{j+H} for 2≤j<T+2. The class c vanishes, the class c+2 uses the equality, and the class c+1 uses the XOR identity at j−2 and the equality at j−2,j−2+M. Thus a block of length T+H has period H, ending two positions before a in forward order.

## 2. Periodic extension

In either case a block of length T+d has period d, and d is divisible by three. Here d=3T or T+2 respectively. A periodic extension to both sides satisfies the homogeneous four-input rule everywhere, because all phases are tested on the block. The original f continues to agree with the extension by determinism of its T-entry state. The extension is nonzero by the T-gap bound, and a residue still vanishes modulo three.

Consequently for the sum n at hand, there is a nonzero d-periodic word y satisfying the reverse equation at all integers and agreeing with f_{n−i} at 0≤i<T+d. In the odd case the two forward steps after the end of the block are included in this argument. Denote the missing class of y by c again. We need a pair at two different smaller indices i where y_i=f_i=1. All tests use 0≤i<2T<n/2.

## 3. Two fixed finite implications

We describe the exact checks in missing_three.py. There are two separate tests according to m modulo two. They use CaDiCaL to find proof traces, with the positive unit-propagation hints checked from the axioms in axes_robust.py. For a gate E with a full input list, impose the following clauses. An active output needs an active input, an active output forbids any pair of active inputs, and each singleton input configuration forces an active output. For a partial list impose only the pair prohibitions. A list of marked Boolean cells is allowed at most one occurrence of a one, counting repetitions. The sequential encoding uses a running flag. At each position the flag is set if either the preceding flag or the current bit is one, and the two cannot both be one. These are implications, which suffice because a list with at most one occurrence always admits the true running flags. Each test asserts at least one of its target cells is active and derives a contradiction.

### Even m, a three-input word

Since T≡1 modulo three and d=3T, define a T-periodic word p by choosing for each residue modulo T its representative i≡c+1 modulo three and taking p_i=y_i. This is well defined. We have y_i=p_i for i not in class c because y_{i+T}=y_i on the chosen class. Evaluating at i+T where y_{i+2T}=0 gives

    p_i=E(p_{i+2},p_{i+M},p_{i+C})

for every residue modulo T.

For t=0,16,…,h, consider the cells

    X(z,r)=p_{bz+2(t+r)},      0≤z<32,   −8≤r≤35.

Their three inputs are X(z+j,r+1) with j=0,1,2. For each cell let i=bz+2(t+r) and mark it once for each of i and i+T which is nonnegative, outside class c and active in f. All the scalar indices being tested are distinct. Within the first list this follows by reducing modulo b since the time range has length less than b. The second list is separated from the first by size. A repeated mark on the same cell therefore charges two different indices. The target cells have z=0,1 and 0≤r≤15. At h=1024 the 65 choices of t and three choices of c give 21 distinct marked lists. All give a contradiction, proving that every target cell is zero.

All larger even m have the same tests. Use the lifting in four-delay.md §C, with representative 1024. Keep t if t<512, keep h−t when t≥h−96, and otherwise use 512+((t−512) mod 192). These are multiples of 16. Since h−1024 is divisible by 192, reduction preserves residues modulo three and the time phases modulo 64. The middle case keeps the entire required interval of times within the repeating part at the representative. Near the right end any crossing of b is retained and uses row z+2. Near zero negative times use row z−2 at the corresponding time near b. In the first list for z=0,1 those negative-time entries are absent since the scalar indices are negative or odd below b. The second list uses the two known rows at negative z in four-delay.md. Hence all the marks lift.

It follows that p_{bz+2t}=0 for z=0,1 and all 0≤t≤b+1. This gives the same conclusion on rows 2 and 3 at time zero by the wrap. Row 0 with its zero outputs forces row 2 to vanish at times 1,…,b−1, then row 1 likewise forces row 3. Thus all C consecutive scalar indices from b through 3b+1 vanish. The reverse three-input equation propagates that interval indefinitely to smaller indices, contradicting the nonempty periodic word.

### Odd m, a folded equation

Put L=2h−1, so d=bL. For R=0,16,…,2h−16 take the cells

    Y(q,r)=y_{b(R+r)−Mq},     −4≤q≤8,    −16≤r≤16.

Since T≡−2 modulo d, their inputs are Y(q−1,r+j) for j=−1,0,1 and Y(q+1,r+1). Set to zero the cells in one residue of r modulo three. Indeed b≡1 and M≡0, so one such residue is absent. Take all three possibilities in the test. Mark a cell when the scalar index reduced modulo d to [0,d) is below T and active in f. Distinct cells give distinct residues, first by reducing modulo b then using the range of r. The target cells have q=0,1 and |r|≤8. At h=512 there are nine distinct mark lists, each tested with three possible zero classes. The resulting 27 tests give a contradiction. The centers and the period L in r thus force the two entire rows q=0,1 to vanish. Then all rows q≥2 vanish by their role as the fourth input of zero-output gates with no other active inputs. Every integer has a representation b(R+r)−Mq with q≥0 since gcd(b,M)=1. This contradicts nonemptiness.

For the mask lift first reduce R+r−q modulo L to u in [0,L). The number to reduce is bu−2q. If negative, add bL, and ignore any residue at least T. For q≤0 use the prefix formula at time −q, row u. For q>0 use time b−q, row u−2, adding L to that row if there was a negative value. As in period-bc.md the submask test uses the half-time h/2−1−floor(q/2). Its dependence on the spatial coordinate, apart from the center comparison, is modulo 32 because floor(q/2)≤4. Keep R if R<32. For 32≤R≤h−32 use 32+(R mod 32), and for h+32≤R≤2h−32 use 544+(R mod 32). In those two ranges there is no wrap of u and the side of the center is fixed for positive q. At q<0 the spatial label is beyond the last positive-time point. At q=0 the same two ranges fix the side in the time-zero formula. For |R−h|<32 retain the displacement from h, and for R>2h−32 retain the displacement from 2h. At these boundaries all the comparisons, including the wrap and the cutoff at T, are preserved. This proves the lift of all the tests.

## 4. Verification and scope

Run the following with Python assertions enabled and CaDiCaL on the path.

    python3 -B missing_three.py odd even
    python3 -B missing_three.py compare

With CaDiCaL 3.1.0 the first command checked 4,741 proof steps for the odd case and 32,059 for the even case. The second is an additional diagnostic comparing the lifted lists to direct scalar computations at h=2048 and h=4096. No proof depends on those sample comparisons.

The conclusion restricts potential failures and uses no assumption that the tail is periodic before encountering the gap. It leaves open the case in which every interval in question has all three residues active. For n+1<5T+2C the asserted interval condition is vacuous.
