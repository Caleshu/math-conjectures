# Excluding short periods at a putative fifth term

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Private proof note. This is a necessary condition on a counterexample, valid at arbitrarily large sum indices. It does not assert that the short periods have to occur.

Use the notation of four-delay.md. Suppose h=2^m≥512, b=h−1, M=h+1, C=2h and T=2h²−3h−1. Let n>4T. If the length T+2h block of the candidate f ending at n has any period q with 1≤q≤2h, there are at least two distinct unordered pairs at n.

Here a period on a block means equality at all pairs of indices in the block differing by q. The proof uses the first few rows of square.md and the first section of parity-filters.md.

## Passing to the circle

Let G_i=f_{n−i}. Extend the specified block of G periodically in both directions. The extended word satisfies the reverse four-input rule everywhere. Indeed the rule is valid at i=0,…,q−1 inside the block, enough for all residues. The extension is nonempty by the T-gap bound. We may also reflect it back to a two-sided solution of the forward rule.

Only the following entries of the prefix f are needed.

    f_{2t}=1  for 0≤t<h and also for h+2≤t<2h, t even.

For the second range take u=t−h, v=1 in square.md. These tested indices are less than both T+2h and n/2. A hit at each of any two of them suffices.

## Even periods

Let q=2d, so d≤h. The periodic word has at least one active even residue by §1 of parity-filters.md. If d≤h/2 the first h tested values of t give at least two hits. If h/2<d≤h they give at least two unless there is just one active even residue modulo 2d. We rule out this last possibility.

Reflect the word to the forward orientation and translate by an even number to place the sole even residue at 0. Write the resulting binary word as F and use

    A_i=F_{2i},  Q_i=F_{2i+M},  r=h²−2h−1,

so A is a single pulse modulo d. With E the indicator of a sum of one,

    A_i=E(A_{i−1}, A_{i−h}, Q_{i−M}, Q_{i−M−r}),
    Q_i=E(Q_{i−1}, Q_{i−h}, A_i, A_{i−r}).

Now x shifts a word of period d forward by one, with calculations over the field of two elements and x^d=1. Write L=1+x+x^h, D=1+x^r. The words

    U=LQ,   V=x^M DQ

are supported on {0,r} and {0,1,h} respectively by the two recurrences. Also V has even weight and

    L V=x^M D U.                                                (1)

The right side has at most two terms. If it has two, their difference is ±r or ±2r modulo d.

If d=h then the input A_{i−h} at 0 is already active, so V_0=0. Hence V=0. Here D=1+x^(−1), so Q is constant. L=x and U is supported on at most two sites, forcing Q=0. At i=1 the first rule would now require A_1=1, a contradiction.

Otherwise put u=h−d, so 1≤u<d. At i=0 neither same-lane input is active and V_0=1. Thus V=1+x or 1+x^u.

* If u=1 then L=1, V=1+x and r≡−2 modulo d. Neither allowed difference in (1) is ±1.
* Suppose u≥2 and V=1+x. The four terms on the left of (1) are 1,x²,x^u,x^(u+1). A collision requires u=2 or u=d−1. The latter would give h=2d−1, impossible. For u=2 the left side becomes 1+x³, while r≡−1.
* Suppose u≥2 and V=1+x^u. The four terms are 1,x,x^(u+1),x^(2u). A collision requires u=d−1, 2u=d or 2u=d+1. The first is impossible as before and the second gives 2h=3d. The last gives x+x^(u+1) on the left and 2u≡1, 4r≡−7 modulo d. Its difference u cannot be ±r or ±2r, since that would make d divide one of 5,9,12,16.

All comparisons here have d>h/2≥256. This completes the even-period argument. It also handles an odd period q≤h by taking the period 2q, since at this point we have a solution on the entire circle.

## A size bound for a periodic solution

The following counting lemma is useful for larger odd periods. Let S be the support of any nonempty periodic solution of the forward four-input equation, modulo an odd q>1. No minimal-period assumption is needed. If |S|≤10 then q≤440.

For the proof, put D₊={0,2,M,C,T} with entries regarded as formal labels, even if some have equal residues. For each s in S and d in D₊ there must be some t in S and e in D₊, e≠d, with

    s+d ≡ t+e  modulo q.                                       (2)

For d=0 take the unique positive input. For d>0 there is either a positive output at s+d or some other active input there. Retain one such directed edge s to t for each choice, with loops allowed. Work in any connected component of the underlying undirected graph. Let it have k≤10 vertices. It contains all the chosen edges out of those vertices.

Represent the five labels by vectors p_d in three dimensions in the given order,

    0,   (1,0,0),   (0,1,0),   (−1,2,0),   (0,0,1).

Their dot products with z=(2,M,T) are the integers d. Put the vector p_d−p_e on the edge (2). The vector sum around any cycle, using a minus sign on a reversed edge, has dot product zero with z modulo q.

Fix a spanning tree. Each remaining edge gives a cycle using that edge and the tree path back to its beginning. Let W be the real span of their vector sums. For every linear functional vanishing on W the largest value it takes on the five p_d must be attained at least twice. Otherwise following the chosen edge for the unique largest d would strictly increase the functional on path sums, contradicting the eventual return to a vertex. Indeed the functional of an edge vector is a potential difference, as all its cycle sums vanish. The same argument holds for the smallest value.

Write the five functional values as 0,a,c,2c−a,t. If a and 2c−a differ, c is strictly between them. Hence 0 and t must be the two endpoints in some order, to avoid a unique extremum. If the two endpoints coincide, then a=c=2c−a and 0=t is necessary. Thus the space of annihilating functionals is contained in the union of three lines, generated respectively by

    (0,1,2),   (2,1,2),   (1,1,0).

A real vector space in this union has dimension at most one. Therefore W has dimension 2 or 3.

Here are explicit determinant bounds. Choose j=2 or 3 independent cycle rows from the fixed tree construction. Every j-column minor of their j by 3 matrix has magnitude at most

    2 binomial(k−1+j,j).                                       (3)

For this, the rows are products of a signed cycle-edge matrix and the edge-vector matrix on the k−1+j edges. Each j-column minor of the first matrix is 0 or ±1. In fact, if the edges not chosen contain a cycle then the restricted cycle rows are dependent. Otherwise those k−1 edges are another spanning tree, and the two tree cycle bases differ by a unimodular matrix. To see integrality, any integer circulation is the integer combination obtained by subtracting the tree cycles with the coefficients on the non-tree edges. A circulation left on a tree is zero. Each j-row minor of the second matrix on any j coordinates has magnitude at most 2. This last bound can also be checked by the finite calculation below. The formula for minors of a product then gives (3).

If j=3, the nonzero determinant kills z modulo q. Since q is odd and the first coordinate is 2, q is at most 2 binomial(12,3)=440. If j=2, the cross product of the two rows is an integer multiple c₀ of one of the three primitive directions above, with 0<|c₀|≤2 binomial(11,2)=110 by (3). Its cross product with z vanishes modulo q, by the vector triple product identity. For direction (0,1,2) this gives q dividing 2c₀. For (2,1,2) it gives q dividing 2h c₀. For (1,1,0) it gives q dividing both b c₀ and T c₀. Since q is odd, h is a power of two, and gcd(b,T)=1, these imply q≤110. This proves the lemma.

## Odd periods above h

Suppose h<q<2h with q odd. Use S={t modulo q : G_{2t}=1} so that its size is the weight of the periodic word. Each point of S gives five translates at distances

    0,   1,   M/2,   h,   T/2

with division by two modulo q. Use minus signs for the reverse rule. At each position the total number of these translates there cannot be exactly one, by the same fact as (2).

Suppose the tested positions gave at most one hit. Let S₀ be the points of S represented by odd integers in [h,q). The remaining l points lie at h and at at most one tested location, so l≤2. For the k points in S₀ the translates by 0,1,h are all distinct. Differences 1 are excluded by parity and the interval length. The differences ±h,±(h−1) modulo q have least absolute representatives of size at least q−h, greater than the diameter of the interval.

There must be at least 3k other translate occurrences covering these 3k positions. The two half-integer labels supply at most 2(k+l). Each exceptional point supplies at most three more from 0,1,h, and the point h supplies at most one. Indeed a difference between h and a point in S₀ can use only the value 1 among these possible label differences, and only one ordered pair of labels has that difference. Thus for l≤1 we have 3k≤2(k+l)+3l and k+l≤6. For l=2 we have 3k≤2(k+2)+4 and k+l≤10. The size lemma gives q≤440, contradicting q>h≥512. This proves the assertion.

## Reproducing the small minor bound

This calculation is optional and uses only the Python standard library.

    from itertools import product, combinations
    P = [(0,0,0),(1,0,0),(0,1,0),(-1,2,0),(0,0,1)]
    E = [tuple(x-y for x,y in zip(a,b)) for a,b in product(P,repeat=2)]
    for i,j in combinations(range(3),2):
        assert max(abs(a[i]*b[j]-a[j]*b[i]) for a,b in product(E,repeat=2)) <= 2
    def det(a,b,c):
        return sum(a[i]*(b[i-2]*c[i-1]-c[i-2]*b[i-1]) for i in range(3))
    assert max(abs(det(*e)) for e in product(E,repeat=3)) <= 2

## Limitation

A period of the forward word need not be small, and eventual periodicity gives no bound here on the position of the transient. Thus the absence of a short period in this particular block cannot establish the full fifth-term exclusion.

## Local version without a periodicity assumption

Let q be odd, let k≥1 and suppose q exceeds both 2 binomial(k+2,3) and 2 binomial(k+1,2). Every interval of (2k+1)T consecutive nonnegative positions of f contains 1s in more than k residue classes modulo q. The same is true for an interval of the reflected f as long as the reflected positions are nonnegative.

To see this for f, start from an active site in the middle T positions, which exists by the gap bound. For every newly seen residue keep one actual active representative. For each of its five labels make the move (2), retaining new representatives only when a new residue occurs. A move has length at most T. If there are at most k residues in the interval, all retained sites needed to make a move are within (k−1)T of the start. In particular they are positive and all the endpoints are still in the interval. No exception to (2) at the root is needed. The resulting graph has the edges required in the size argument and gives its contradiction by (3). That argument only requires the chosen edges, not periodicity of the binary word.

For example, in any 21T consecutive positions with h≥512, and any odd h<q<2h, more than ten residue classes occur.

In any 23T consecutive positions there is another conclusion. Measure residues in steps of two with arbitrary phase, so a site i has label (i−a)/2 modulo q. The occupied classes cannot be confined to the odd integers in [h,q), the class h and at most one of the tested classes. In particular the 1s in that interval occupy at least two distinct classes represented by tested t. Here the tested t are 0,…,h−1 and the even t in [h+2,q).

For a proof, call the odd classes in [h,q) the core. Consider the middle 21T positions, where more than ten classes occur. For each occupied core class there choose an actual active site, and consider its three translates by labels 0,1,h in the rescaled coordinates. Each needs a second occurrence on a different label within the whole 23T interval. A core class cannot supply a second occurrence on labels 0,1,h because the three translates of the core are disjoint. If all three second occurrences came from core classes, they would have to use the two remaining labels, hence two of them would use the same label. Their supplying classes would then differ by a nonzero difference from {0,1,h}, also impossible.

Thus each occupied core class in the middle requires at least one occurrence from an exceptional class. There are at most two exceptional classes under the confinement assumption. All three translates of distinct core classes are disjoint, so each exception supplies at most five core classes. The exception h can supply at most three by the same difference calculation as before. There are at most eight occupied core classes in the middle, contradicting the count there.

The same reasoning works with all signs reversed. A hit modulo q need not occur at the actual prefix index, which is why the local version alone does not rule out an unbounded tail.
