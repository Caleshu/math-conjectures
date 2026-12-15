# An elementary reflection obstruction for the published phase map

> **Working draft.** AI-assisted research snapshot. Not an independently verified proof of the unrestricted problem. [Public checkpoint index](../README.md).

Use h in C213 from Wang–Wang Appendix A, reproduced in vector.py.
Its two omitted phases on T are 101 and 202, whose sum is 90
modulo 213. In the first alternative of Transitive213.md an additive
coordinate Y:L→F53 would obey

    Y(n)+Y(m)=S whenever h(n)+h(m)=90 modulo 213.

We show it vanishes on at least 172 labels. This makes the required
correction impossible.

Use the representatives h(n) between 0 and 212. Write x=Y(2) and
b_n=Y(n)−h(n)x in F53, so b_(2n)=b_n whenever n≤105 since no wrap
occurs in those pairs for this map. In the proof below, this identity
is needed only at actual pairs whose phases differ by one without
wrap. For products mn≤211 we have

    b_(mn)=b_m+b_n + [h(m)+h(n)≥213] x,

since 213≡1 modulo 53. Put R=S−90x and a=b_3. Each pair of labels
whose ordinary phase sum is exactly 90 gives the sum R for its two
b values. The short list of pairs suffices for the whole argument.

* The pairs (1,114), (8,67), (16,117), (128,28) show that
  b_57=b_67=b_117=b_7=R.
* The pairs (70,7), (140,135) give b_35=0, b_135=R.
  Hence b_5=−R−x and 3a=2R−x.
* The pair (9,208) gives b_13=R−2a−x. Also b_19=R−a−x from b_57.
* The pairs (99,133), (198,207) give b_133=b_207.
  The first is b_7+b_19+x=2R−a. For the second, first use
  (184,147) to get b_23=−R−a−x, since b_147=a+2R+x.
  Now b_207=b_9+b_23=a−R. Thus 3R=2a.
* The pair (51,162) gives b_17=R−5a−3x. From the fixed point
  (85,85) we obtain 2b_85=R. But b_85=b_5+b_17+x=−5a−3x.
  Therefore 23R+8x=0 by 3a=2R−x.

Together 3R=2a and 3a=2R−x give 5R+2x=0, hence 3R=0 by comparison
with the last equation. So R=x=a=0. Once x=0 the b values are just
the Y values and satisfy ordinary additivity.

We already have zero weights on 2,3,5,7,13,17,19,23,67. The following
further pairs again have ordinary phase sum 90. In order they give
the listed additional zero prime weights, using only additivity.

| Pair | Prime |
|---|---|
| 121 and 50 | 11 |
| 123 and 25 | 41 |
| 88 and 93 | 31 |
| 23 and 148 | 37 |
| 43 and 143 | 43 |
| 116 and 120 | 29 |
| 59 and 60 | 59 |
| 29 and 122 | 61 |
| 86 and 146 | 73 |
| 11 and 158 | 79 |

The 100 labels with prime factors through 13 and the blocks for
17,19,23,29,31,37,41,43 give 159 labels. The blocks for 59,61,67,73,79
add 13. A common correction depending on h can only choose from 53
different first-coordinate values, so at least five of the 213
phases have the same correction. Summing over all 213 base phases,
at least 172·5 entries would land in that one coordinate. Capacity
is 213·4, which is smaller.

Consequently the conclusion of Transitive213.md for this published
phase is that F must depend only on h modulo 71. The argument uses
the specific weights in vector.py, with no swap of singleton labels.
