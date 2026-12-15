# Reversible step words and the uniform odd block

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Continue Separable.md, SinglePrime.md, Three.md, Alternating.md and
ShortCycles.md. A necessary condition for a separable index Y to have
arbitrary four-color residuals is as follows. On the whole integer
lattice the only possible nonaffine coordinate is 2. Its sequence of
steps has least period n satisfying
    7 ≤ n ≤ 53^6,
and its six-letter words within a least period are distinct. The
weights of the 106 odd numbers ≤211 cannot have two in every residue.

## Forward and reflected equations

Write Y_i for the prime-2 contribution at exponent i, a_i=Y_(i+1)−Y_i.
For k=0,...,7, use the multiset B_k of additive weights of odd integers
through floor(211/2^k), and write W_k for the sum of the corresponding
powers of a primitive 53rd root ζ. The sizes b_k are
    106,53,26,13,7,3,2,1.
Let C denote the sum of the entries in all eight multisets modulo 53.
Every forward and backward seven-letter word in the steps must meet
the same relative group-occupation conditions. The backward form comes
from a reflected clique x−T211, taking the starting index minus the
indices there. Both forms therefore use the same B_k, with no additional
symmetry hypothesis on the coloring.

For a forward window, before subtracting the initial Y_i the required
equation at ζ is
    Σ_(k=0..7) W_k ζ^(Y_(i+k)) + ζ^(−C−Σ b_k Y_(i+k)) = 0.
This follows from the first moment and the one missing index. Crucially
b_0,b_1 vanish modulo 53. If B_0 is nonuniform, then W_0≠0 by the
minimal polynomial. Given the six steps a_(i+1),...,a_(i+6), normalize
Y_(i+1)=0 by a common shift. All terms except W_0 ζ^(Y_i) are known,
so a_i is determined. If B_0 is uniform but B_1 is nonuniform, the
same proof with W_1 gives a unique previous step from any five.
This also holds for reflected words.

In particular whenever W_0 or W_1 is nonzero, the sequence is periodic.
The length-six states, or length-five in the second case, lie in a finite
directed graph with unique predecessors and successors at every state
that occurs. Each orbit is a directed cycle and the successive states
within one least period are distinct. The earlier results exclude
periods 1 through 6 as appropriate.

## Both blocks uniform

If B_0 and B_1 are both uniform, removing them leaves an injective
list of 52 residues starting two layers later. For any two consecutive
distinct steps x,y, the three shifted blocks in each of
    B_2, x+B_3, x+y+B_4
    B_2, y+B_3, x+y+B_4
must be mutually disjoint and internally injective. The reverse test
uses exactly the reflected cliques described above. A nonconstant
schedule always has at least one such change. The weights mentioned
here are actual prime weights, and B_1 must be injective as well.

In b0b1.cpp assign the successive odd primes. Normalize W(3)=1 in
additive weight notation, allowed by the distinct labels 1,3 in B_1.
Each product is inserted when its last prime has been assigned, using
its weight after division by that prime, including for repeated factors.
Test multiplicity ≤2 in B_0 and injectivity in B_1. Keep a bit mask of
possible steps, requiring injectivity in the first two displayed blocks
and, from prime 11, at least one distinct partner for the three-block
tests. This is necessary for every step that appears. Any appearing
step in a nonconstant bi-infinite sequence occurs next to a distinct
step somewhere. The counts after 3,5,7,11,13,17,19 are
    1,43,1160,3186,449,50,0.
Thus the simultaneous uniformity is impossible.

## B_0 uniform but B_1 nonuniform

Here all steps have distinct five-letter states within a period of at
least seven. The test b0cyc.cpp looks for the necessary words. Since
B_0 contributes two everywhere, B_1 plus the remaining shifted B_2
through B_7 have multiplicity ≤2. The B_1 term has been aligned to
zero shift by beginning one layer later. Consequently every word
x_1,...,x_k of length k≤6 has the partial multiset
    M=Σ_(j=1..k) [x_1+...+x_j + B_(1+j)]
contained in the same multiset 2J−B_1 of total size 53, where J has
one entry everywhere. This holds also for every reversed word.
All the partial multisets M taken together therefore have pointwise
maximum with total size ≤53. The inequality is still necessary when
only products of primes so far assigned are used for the B_j.

Normalize the weight of 3 to one since 1,3,9 cannot all coincide.
The two masks lo and hi represent multiplicities ≥1 and ≥2. The
function push enforces capacity two under insertion, combine also
uses the assigned part of B_1, and trace takes the pointwise maximum
and tests its size and capacity. First check each step alone. From
prime 13 onward check both orientations of every pair of steps.
Keep a symbol only if it starts a word of length eleven beginning
with a change and having seven different consecutive length-five
states. Such a word in the forward or reversed sequence must exist
for every symbol by the cycle condition. Along it keep accumulating
the maxima for forward subwords of length two through six ending
at the new symbol, and the longest reversed word at that endpoint of
length at most six. The latter includes its shorter prefixes because
all multiplicities are nonnegative. Omitting a length-one test in a
partial maximum would only weaken pruning. The routine may also use
additional candidate steps that will eventually be discarded.

The numbers after 3,5,7,11,13,17 are
    1,50,2368,98930,1002,0.
This proves the claimed restrictions.

## Reproduction

With assertions on, use
    clang++ -O3 -std=c++17 b0b1.cpp -o b0b1
    clang++ -O3 -std=c++17 b0cyc.cpp -o b0cyc
    ./b0b1 0 53 14 5 > b0b1.log
    ./b0cyc 0 53 9 118 4 4 > b0cyc.log
Require DONE in each log and compare the second columns with the counts
above, starting at row 1. The time caps in seconds can be raised for
a slower machine. The earlier b0.cpp was an exploratory test with weaker
pruning and is not used.

The result does not treat longer cycles with B_0 nonuniform, and the
assumption of an index separable by prime is still essential.
