# Initial and refreshed distance certificates on finite tori

The [monotonicity lemma](./ProppAztecAlternatingDistanceMonotonicity.md) gives two sufficient tests from any earlier snapshot. A black hole survives through length L if its reverse alternating distance already exceeds L. More generally, a black vertex's partner is untouched if its two labels already sum to more than L.

On 24 tori of side 96 and 12 tori of side 160, the initial labels certified 5,521 of 8,423 survivors through length 3, 42 of 2,583 through length 7, and none of 1,213 through length 11. From length 23 onwards the initial labels could certify no untouched site. The following replay refreshes both labels after the largest odd cutoff not exceeding L/2. The 36 sampled tori contained 264,192 black sites in total. These are finite empirical counts, not an asymptotic estimate.

| Target L | Snapshot cutoff | Certified surviving holes | Actual surviving holes | Certified untouched since snapshot | Actually untouched since snapshot |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 5521 | 8423 | 222039 | 238114 |
| 7 | 3 | 1150 | 2583 | 207120 | 244955 |
| 11 | 5 | 420 | 1213 | 199004 | 249913 |
| 15 | 7 | 252 | 743 | 194642 | 253405 |
| 23 | 11 | 124 | 346 | 191078 | 256707 |
| 31 | 15 | 55 | 193 | 179221 | 257987 |
| 39 | 19 | 24 | 120 | 173752 | 259010 |
| 47 | 23 | 15 | 82 | 169237 | 259817 |
| 63 | 31 | 4 | 43 | 165021 | 260927 |

At L=63 refreshed labels certify 4 of 43 survivors and 165,021 of the 260,927 sites actually untouched since cutoff 31. Thus recomputing partially recovers the reach of the bound at late cutoffs but still misses most surviving holes. Every applicable certificate was checked directly against the same sampled trajectory; no violations occurred.

Run the [reproducible sampler](./simulate-propp-aztec-midpoint-distance.cjs) with Node.js (pass `--initial` to test the initial labels instead). Seeds 20261271 and 20261371. The sampler counts shortest prefixes and selects using integer counts and a seeded generator with rejection sampling. It advances each trajectory through length 63, not necessarily to a perfect matching. The six per-row output columns are certified untouched, actually untouched, certified survival, actual survival, snapshot hole count, and maximum finite reverse distance among snapshot holes.
