# A lower limit for a finite density obstruction

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Let X be a finite set of vertices of B_211 and let α(X) be its
independence number. Then

    α(X)≤5    implies    |X|≤212 α(X).

In particular any 1061 vertices contain six independent vertices.
A proof of χ≥213 solely by exhibiting a finite X with
|X|>212 α(X) must therefore use at least 1273 vertices. This is
specific to that kind of certificate. It gives no lower bound
of 1273 on the size of a general uncolorable subgraph.

Suppose a counterexample exists and take k≤5 minimal. By deleting
vertices take |X|=N=212k+1 and α(X)=k. The upper bound 213 colors
forces equality in this last assertion since N>213(k−1). The graph
on X is connected, since otherwise the smaller independence numbers
of the components give the result by addition. For any nonempty
independent set of j vertices its closed neighborhood in X has size
at least 212j+1. Indeed deleting the neighborhood leaves independence
number at most k−j. Throughout we work on exponent vectors in L;
the same argument applies to the integers by the graph definition.

## Twenty independent choices of a cut

Fix one of the twenty primes p between 106 and 211. Use the published
213-coloring as in vector.py, keeping the first 27 weights fixed.
On the 191 labels supported on those axes the omitted 22 residues
include 197,198,202. Assign the 19 singleton primes other than p to
the remaining 19 residues. The color increment across each step in
the p direction may independently be any of 197,198,202, as a
function only of the starting p exponent. In fact each clique x+T
contains precisely one label in the next layer and all others in
the current one, so this rule always gives a proper coloring.

At an arbitrary cut between consecutive p layers call the upper
part of X the tail. Choose increment 197 at this cut. Keeping the
other choices fixed, the tail can be translated in the color cycle
C213 by 1 or 5. For the lower part, change the same cut
from 197 to 198 or 202 and translate all colors to keep the tail
fixed. With the color cycle read in the opposite orientation this
again gives changes 1 and 5 on the chosen part.

For either chosen part let s(z) be the color counts there in a
base coloring with these allowed changes, M(z) the deficit of
the total count in X from k at z. Each M(z) is nonnegative and
Σ M=k−1. The two changes imply

    Σ_z (max(s(z),s(z−1),s(z−5))−s(z)) ≤ k−1.

For level sets S_j={z:s(z)≥j}, this says that the sum of the
boundaries b_j=|(S_j+{0,1,5})∖S_j| is at most k−1.

### Boundary estimate on the cycle of 213

If S has boundary b≤4, then either

    |S|≤b(b−1)/2     or     |C213∖S|≤b(b+1)/2.

The empty and full sets are immediate. There are at most b runs
of occupied positions, hence also at most b runs of vacancies.
The larger side has a run of at least five. If it is the vacant
side, cut the cycle just after such a run so that S occupies
only integer positions from 0 to 207. Then no addition by 1 or
5 wraps. In each residue modulo five occupied by S there is a
boundary point above the last member by the shift 5. Hence there
are at most b occupied residues. Starting at an empty residue,
number the next five as 1,...,5 so the last is empty. Write s_i
and b_i for the numbers of members and boundary points in each.
Then s_i−s_(i+1)≤b_(i+1) by the shift 1. The j-th occupied
residue in this order therefore has at most b−j points by summing
to the empty last residue. This proves the first bound.

If the larger side is occupied, use the same argument on the
vacancies as a finite subset of the integers lying in [5,212].
Now count the inner boundary of that vacancy set, namely vacancies
whose predecessor at step 1 or 5 is occupied. Its size is b.
Each active residue has an inner boundary point by the shift 5.
With an empty residue first the vacancy counts satisfy
s_i−s_(i−1)≤b_i. Thus the reverse j-th active residue has at most
b−j+1 points, proving the second bound.

### A balanced cut on each prime

Summing the level estimates shows that either the chosen part has
at most (k−1)(k−2)/2≤6 members or it has at least 213−k(k−1)/2≥203.
For the first conclusion use Σ b_j(b_j−1)≤(Σ b_j)(Σ b_j−1).
For the second it suffices to have one large level.

A single p layer has at most 210k vertices, because restricting
to that layer has a proper 210-coloring, as in Mixing.md. This
uses the discrete logarithm modulo 211 on labels through 210,
replacing the omitted prime p with 211 if needed. There must be a cut with both parts large. Otherwise take the
first layer whose addition to the lower part makes it large, so
the sets strictly below and strictly above this layer are both
small. At the two cuts bounding the layer, changes of the p
increment can be made independently, keeping the central layer
fixed up to common color translation. Take base increment 197 at
both cuts. The upper tail may move by 0,1,5 and the lower tail
by 0,−1,−5 in any combination.

In the deficit inequality, the two nonnegative increases at a
given color can now be maximized independently. Hence all boundary
sizes of levels of both tails together sum to at most k−1, where
the lower tail uses the reversed orientation. Since both tails
are small, they contain at most (k−1)(k−2)/2 vertices in total.
But the central layer contains at most 210k, leaving at least
2k+1 outside, a contradiction for 1≤k≤5. Thus the two parts can
be chosen with at least 203 vertices each. This excludes k=1.

## The distance contradiction

Choose such a cut separately for each of the 20 primes. Use D(x,y)
for the Hamming distance between the twenty bits describing sides
of the cuts. With two independent uniform vertices,

    E D ≥ 40·203·(N−203)/N².                                    (1)

To bound this from above, let B_j be the graph ball of integer
radius j in X about any fixed vertex. Whenever α(B_j)=l<k, its
next ball contains the closed neighborhood of l independent
vertices, hence has at least 212l+1 vertices. By minimality of
k it must have independence number greater than l. Once a ball
has independence number k the next ball contains all of X.
Consequently |B_j|≥212j+1 for 0≤j≤k, with B_k=X.

Each graph edge changes at most two of the bits because its
reduced numerator and denominator each contain at most one
prime above 105. Summing the graph distance tail probabilities
therefore gives

    E D ≤ 2 Σ_(j=0)^(k−1) (1−(212j+1)/N)
        = 212k(k+1)/N < k+1.

For 2≤k≤5 the lower bound (1) decreases with k, and at k=5 it
is 40·203·858/1061²>6. This proves the result.

All numerical inputs beyond these inequalities are the elementary
prime counts and the two maps verified in vector.py. The proof
does not need a search for X or for maximum independent sets.
