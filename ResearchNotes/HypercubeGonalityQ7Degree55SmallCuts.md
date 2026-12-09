# Degree 55: four small-boundary cases

These four cases form part of the [lower bound of 56](HypercubeGonalityQ7LowerBound56.md). The two-pair base has seven extras, adjacent pair/triple has five, and the two boundary-51 shapes have four. For the first two, handle heavy piles by symmetry and full replay: for T={3,5},{3,12},{3,7}, set each vertex v to seven when affordable and enumerate multisets of the remaining extras with exact q-reduction. The other two families start nonheavy (capacity at most six). Use the common two-upper start and H4 restricted burn from the published degree-54 companion. It applies with ≤9 chips in H4 and burns at least two upper vertices; if one upper x remains with k weight-four vertices, the cut costs ≥7+k and x requires ≥7−k. In all cases weight one has no base, and unburned weight-one vertices see ≥6−s higher burned neighbors with s unburned weight-two. Remaining weight-three vertices see ≥7−k once weight two is gone; weight-four vertices see ≥7−j when j weight-three vertices remain. Use these to close the downward burn.

## Two pairs

H4 has ≤7 chips and no base. A lone residual upper vertex requires ≥7 at k=0, so all upper vertices burn. At most k=2 vertices remain at weight four, spending ≥3 each. At most one weight-three vertex has base two, the rest at most one.
* k=2 leaves at most one extra. At most two wt3 resist, and if two resist the extra is spent. Then wt2 has cap ≤2 and sees ≥3; with one resistor it has cap ≤3 and sees ≥4.
* k=1 leaves ≤4. At most two wt3 resist, since one needs ≥1 extra and the rest ≥2. Two leave ≤1, so at most one wt2 can resist three higher neighbors and wt1 ignites it; both wt3 have cap ≤5. One leaves ≤3, so at most one wt2 resists four, and wt1 ignites it. A remaining wt3 can hold six only by spending all four extras not on weight four, so the last wt4 has exactly three and burns from six neighbors. With zero wt3 resistance, at most one wt2 resists five and wt1 ignites it.
* k=0 allows at most two wt3 resistors (costs ≥2, ≥3, ≥3). Two leave ≤2, so wt1 burns and any residual wt2 sees ≥5 against at most four chips. One leaves ≤5, and with s>0, wt1 burns since 6−s>5−2s. A wt2 still resisting afterwards uses at least four, leaving the wt3 capacity at most five; it burns then wt2 burns. Zero wt3 resistance allows at most two wt2 resistors, each using ≥3. With no wt2 resistor and one wt1 holding ≥6, zero ignites it after the other weight-one vertices burn. Otherwise wt1 ignites the remaining wt2.

## Adjacent pair/triple

The base is ≤3 at weight two, ≤1 at weight three, and four singles at weight four. H4 has ≤9 chips. A residual upper x with k=0 or 1 needs ≥6 chips, above its capacity of five. If k=2, x needs ≥5 and spends all extras, so neither weight-four vertex can hold the required two chips. Thus all upper vertices burn. At most two weight-four vertices resist, each needing two extras.
* k=2: at most one extra remains, so at most one wt3 can resist its two or more higher neighbors. If one does, all wt2 have cap ≤3 and see ≥4. If none does, all wt2 see five with cap ≤4.
* k=1: at most three extras remain. At most one wt3 resists, using at least two extras. If one does, at most one wt2 resists four higher neighbors, consuming the leftover extra. If none, at most one wt2 resists five, needing at least two extras. Weight one ignites it either way.
* k=0: at most one wt3 resists, using ≥3. It leaves at most two extras, so at most two wt2 resist four, needing at least one each; wt1 burns, then wt2 sees ≥6 with capacity ≤5. If every wt3 burns immediately, at most two wt2 resist five, needing ≥2 each, and wt1 ignites them. All remaining wt3 or wt4 then burn.

## Three pairs

H4 has no base and ≤4 extras. All upper burn; at most one wt4 resistor spends three, leaving one extra. If that wt4 remains, at most one wt3 can resist: a vertex with base three (all three pairs are in it) can hold three, but then every other wt3 has base ≤1. Without such a vertex, only one wt3 with base two can spend the remaining extra to resist. Thus wt2 all burn from ≥4 against capacity ≤3, then the higher layers finish. If all wt4 burns, j≤2 wt3 resist (at most one needs just one extra, the rest at least two). If j=2 at most one extra remains, and at most one wt2 resists three, ignited by wt1. If j=1 at most three extras remain and at most one wt2 resists four, ignited by wt1. If j=0 at most one wt2 can resist five. Capacities never reach seven.

## Two pairs inside the added triple

Base ≤3 at wt2, ≤1 at wt3, and four singles at wt4. H4 holds ≤8, so a residual upper x would need ≥6, above its capacity of four. At most k=2 wt4 vertices can resist, paying two each. If k=2, no extras remain, so wt3 and then wt2 burn immediately. If k=1, one wt3 may resist, with base one and both remaining extras; then wt2 has cap ≤3 and sees ≥4. With no wt3 resistor, at most one wt2 resists five, ignited by wt1. If k=0, at most one wt3 resists, using at least three extras. At most one wt2 can then resist four, spending the last extra. If no wt3 resists, at most two wt2 resist five, needing two each, and wt1 ignites them. All higher vertices then finish.

The [one-pair case](HypercubeGonalityQ7Degree55OnePair.md) deals separately with the base at ten extras and its isolated companion.

The [exact checker](check-q7-degree55-small-cuts.cjs) passed 166,244 divisors for T={3,5}, 158,243 for T={3,12}, and 274 for T={3,7}. For each v with 7−B(v) affordable, fix its threshold pile at seven and enumerate every multiset of the remaining extras. A standard exact Dhar reduction found an empty reduced sink in every case. Counts can include repetitions if more than one vertex meets threshold; they report checked placements, not distinct configurations.
