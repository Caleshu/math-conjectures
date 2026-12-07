# The seven-cube has divisorial gonality at least 53

The parity-class construction gives the upper bound 64. This strengthens the previously published lower bound of 49. It uses a new compression argument and exact checks of 225 terminal orbits. The remaining divisor arguments are written proofs. [Published starting point](https://github.com/Caleshu/math-conjectures/blob/59cdccc66a2b021f4e1de295b293583abe95a2a9/ResearchNotes/HypercubeGonalityQ7LowerBound49.md)

## The remaining small cuts all contain a closed neighborhood

Define an egg to be a connected vertex set on which there is a nonzero global +√7 eigenvector of Huang’s signed adjacency matrix, supported on that set. Every set with at least 65 vertices contains an egg, by the dimension argument and restriction to one connected component using the maximum Rayleigh quotient. This is exactly the spectral step used in the published bound. [Huang](https://annals.math.princeton.edu/2019/190-3/p06)

Suppose a cut of size at most 52 has an egg on each side. Its smaller side W has at most 16 vertices by edge isoperimetry. The binary edge bound at sizes 17–20 is 53, 56, 59, 60. For sizes 21–32 the earlier bound 48+(m−16) suffices, and for sizes 33–64 the bound is at least 64. Let C be the component of W containing an egg, so |∂C|≤52. A set supporting a global eigenvector cannot lie in a proper coordinate face. An outside vertex obtained by flipping the fixed bit of a nonzero support vertex would have precisely one nonzero summand in its eigenvector equation. Since C is connected and meets both sides of each coordinate, it has an internal edge in every direction. [Edge isoperimetry](https://arxiv.org/pdf/1612.06680#page=3)

Down-compress along each coordinate until a downset results. A compression leaves the edge count in its own direction unchanged and never decreases the edge count in another direction. For parallel fibers with sizes p and q in {0,1,2}, their contribution in the other direction is their intersection size, raised to min(p,q) by compression. Each nontrivial compression decreases the total Hamming weight. Thus all directions remain represented, and the compressed family contains the empty set and all seven singletons. Put r=|C|−8, so r≤8. The r additional sets are pairs or triples. A four-set would require eleven additional sets including its subsets of size at least two. Three distinct triples would require at least six distinct pairs, since each two triples share at most one pair. Thus at most two triples occur. Counting internal edges as the sum of set sizes gives |∂C|≥42+3r−4. If r≥5 this exceeds 52. Therefore |C|≤12.

The unique-neighbor bounds 7,10,12,12,10,6 from the published proof apply to the smaller parity side of the support. For support of size at most 12, only sizes a=1,2,6 can occur. If a=2 or 6, all 12 vertices of C are the a vertices and the 12−a uniquely adjacent vertices they force. Thus C has only 12−a internal edges, contrary to |∂C|≤52. For a=1 the support contains the closed neighborhood of its unique vertex. After translation write W=N[0]∪T.

Let r=|T|≤8, a be its number of weight-two vertices and s its number of odd vertices. The number of new internal edges is 2a+e(T), and |∂W|=42+7r−2(2a+e(T)). Since 2a+e(T)≤(r−s)(2+s), r=5 is impossible. If r=6,7,8, the new edge count must reach 16,20,23, respectively. The unrestricted internal-edge bounds e(T)≤7,9,12 force a≥5,6,6, respectively. For r=6 or 7 this leaves at most one odd vertex, with at most three weight-two neighbors. Hence 2a+e(T)≤2r+3, too small. For r=8 at most two vertices are not weight two. Two odd ones give e(T)≤6. One odd and one other even give at most four. Thus 2a+e(T)≤22, again too small.

For r≤4 the same edge count leaves exactly the following types. For r=3 at least six new edges are needed, so either all three additions have weight two, or there is one odd vertex adjacent to both weight-two additions. For r=4 at least nine are needed, which requires one odd vertex and three weight-two neighbors. An odd vertex outside the closed neighborhood adjacent to weight two has weight three.

| Additions to the closed neighborhood | Boundary | Extra chips at degree ≤52 |
|---|---:|---:|
| None | 42 | 10 |
| One weight-two vertex | 45 | 7 |
| One vertex of weight at least three | 49 | 3 |
| Two weight-two vertices | 48 | 4 |
| A weight-two vertex and an adjacent weight-three vertex | 50 | 2 |
| A weight-two vertex and a nonadjacent vertex of weight at least three | 52 | 0 |
| Three weight-two vertices | 51 | 1 |
| Two weight-two vertices and a weight-three vertex adjacent to both | 51 | 1 |
| Three weight-two vertices and a weight-three vertex adjacent to all three | 52 | 0 |

## Exact cut facts used in burning

Let H_h be the subgraph induced by weights at least h. For h=3 and h=4 call weight-at-least-(h+1) vertices the upper vertices of H_h. The previous special-path argument supplies seven edge-disjoint paths within H_h between each upper vertex and all-ones. The same argument also gives edge connectivity at least three for H_4: a cut below three cannot split the upper vertices and a weight-four vertex has three neighbors above it.

The checker below gives twelve edge-disjoint units between the two sides of any cut with at least two upper vertices on each side. It checks 195 orbits for H_3 and 30 for H_4. The source representative paired with all-ones has weight h+1 through six, and the two opposing vertices are grouped by their joint coordinate counts with that representative. To see that twelve is tight, take a pair of adjacent upper vertices as one side. In a burn restricted to H_h the size of the cut between burned and unburned vertices is bounded by the number of chips held on unburned vertices in H_h.

## Rank zero for the boundary divisors

For each cut, it is sufficient to consider the outside boundary divisor plus the allowed extras. Firing W carries the inside boundary divisor to the outside one. An empty sink from which the whole graph burns certifies rank zero. [Dhar’s algorithm](https://arxiv.org/html/2407.05158)

### Closed neighborhood, with up to ten extra chips

The base B is two chips on each weight-two vertex. First deal with heavy weight-two vertices, those with at least seven chips. If there are two, both use five extras. Fire them both. They are independent and send at most two chips to any one neighbor. H_4 has no chips, weight-three vertices have at most two, and the lower layers then burn. If there is one heavy weight-two vertex, fire it. At most L≤5 original extra chips were elsewhere. The total in H_3 is at most L+5≤10, the total in H_4 is at most L, and each weight-three vertex received at most one chip in this firing. After the firing all capacities are at most six. In particular a core vertex has at most L≤5.

For the single-heavy case, burn in H_3 from one of two adjacent empty upper vertices. Such a pair exists because there are 22 disjoint edges along a fixed coordinate with at least four ones in the other six coordinates. At most ten chips lie in H_3 and fewer than 22 upper vertices are occupied. The twelve-edge property leaves at most one unburned upper vertex. If it were x and there were k unburned weight-three vertices, the cut would have size 7+4k−2a, with a≤k the number of those adjacent to x. Thus k≤1. The vertex x would need seven chips if k=0 and at least six if k=1, contradicting its capacity at most five.

At most one weight-three vertex can now resist four neighbors, since to do so each requires at least three of the L leftover extras. If one resists, there are at most two leftover elsewhere, and the fired vertex itself has at most two chips (the original pile used at most seven extras if at least three were left for the resisting vertex). At most one weight-two vertex can resist, by holding two of the leftovers. Weight one then burns from at least five higher neighbors with capacity at most three, followed by weight two, the resisting weight-three vertex, and zero. If no weight-three vertex resists, at most one weight-two vertex can resist its five higher neighbors. Such a vertex either uses three leftovers or is the fired vertex with five chips, in which case L=0. Hence weight one burns from at least five higher neighbors if a weight-two vertex resists. With no weight-two resistance, at most one weight-one vertex can hold six chips, requiring all five leftovers plus one chip from the firing. Zero ignites that last vertex after the others burn.

Now assume no weight-two vertex has seven chips initially. If some other vertex does, fire it once. It used at least seven extras, so the remaining divisor has form B+R with total extras at most ten and every vertex has at most six chips. This also holds if no vertex was fired. Start the same H_3 burn from an adjacent empty upper pair. The twelve-edge property leaves at most one upper vertex x unburned. If x remains, the cut calculation above forces exactly one unburned weight-three neighbor y of x, with at least six chips at x and at least three at y. At most one extra chip remains elsewhere. All weight-two vertices burn from at least four higher neighbors and at most three chips. Then y sees six burned neighbors and holds at most four chips. It burns, then x burns. Lower layers are immediate.

When all upper vertices burn at the start, let j be the number of unburned weight-three vertices, at most two since each needs four extras. If j=2, at most two extras remain elsewhere. At most two weight-two vertices can resist, since each requires at least one extra to resist its at least three higher burned neighbors. Next weight one, zero and weight two burn, followed by weight three. If j=1, at most six extras lie elsewhere. If s weight-two vertices still resist, each uses at least two extras. When s≥1, every weight-one vertex sees at least 6−s higher burned neighbors against at most 6−2s chips and therefore burns. When s=0, at most one weight-one vertex can hold six, and zero ignites it after the others burn. At most one weight-two vertex can still resist its six or more burned neighbors, and it must be adjacent to the unburned weight-three vertex and have capacity six. If that weight-three vertex can also resist its six burned neighbors, the two adjacent vertices both hold six chips. Fire that pair once. The total extras were all on the pair. Afterwards both vertices are empty and the outside neighbors receive one chip, with at most eight chips in H_3 and capacity at most one there. The twelve-edge property and singleton calculation again burn all of H_3. Below it the capacities are at most three on weight two and one on weight one and zero. Restart at an empty upper pair.

If j=0, consider the terminal unburned set in the whole cube. Let s be the number of unburned weight-two vertices and A the set of unburned weight-one vertices. Every unburned weight-two vertex has at least three extras and an unburned weight-one neighbor, since all its five higher neighbors have burned and its capacity is at most six. If s=0, at most one weight-one vertex can resist six higher neighbors. Zero then has at most four chips and burns from the other six, so there is no residual set. If s>0 then A is nonempty and each member holds at least 6−s chips. This gives 3s+(6−s)≤10, hence s≤2. When s=2, two or more vertices in A would use at least eight extras beyond the six used at weight two. If A has one vertex, both resistant weight-two vertices need four extras each, and that vertex in A needs four, also too many. When s=1, two or more vertices in A are impossible since each would need at least five extras. With one in A, the weight-two vertex needs four extras and zero must burn, since at most one chip is left at zero and six weight-one vertices have burned. The weight-one vertex therefore needs six extras. This uses the full ten extras on the two adjacent vertices, both with capacity six. Fire the pair once. Afterwards H_3 has at most five chips, each on a different weight-three vertex. All higher vertices burn, then weight three burns. The lower layers have capacities at most three at weight two and one at levels zero and one, so the burn finishes.

### Closed neighborhood with one weight-two addition, up to seven extras

The base has at most two chips at weight two, at most one at weight three, and none elsewhere. If a weight-two vertex has at least seven chips, fire it. At most two original extras were elsewhere. In H_4 at most two chips remain, so it burns by edge connectivity. At most one weight-three vertex can resist four neighbors, requiring both leftover chips, a base chip and one received chip. If so all weight-two vertices have capacity at most two and see at least four higher burned neighbors. They burn, then the remaining weight-three vertex burns. With no weight-three resistance, all weight-two vertices burn from five higher neighbors. The lower layers burn. If a weight-three vertex has at least seven initially, fire it. At most one original extra remains elsewhere, and there are at most five chips in H_4. The seven-path property burns all upper vertices, and every weight-four vertex has at most two chips. All lower layers then burn by their higher neighbors. If another vertex has at least seven, it has all seven extras. Fire it to distribute one extra per neighbor. After these reductions the remaining case has at most seven extras above the stated base and all capacities at most six.

Burn H_4 from an adjacent empty pair of upper vertices. If the upper subgraph has no adjacent empty pair, its occupied vertices form a cover of size at most seven. The cover must consist of the seven weight-six vertices. Indeed if one weight-six vertex is empty then its six weight-five neighbors and all-ones exhaust the cover, while any different weight-six vertex has weight-five neighbors outside that cover. In the all-weight-six cover case start at a weight-five vertex and burn through an empty weight-four neighbor to another weight-five vertex. Thus two upper vertices burn. The twelve-edge cut property leaves at most one upper vertex unburned. If one remains alongside k weight-four vertices, the cut is at least 7+3k−2k=7+k. The only possibility at this budget is a singleton with seven chips, which is excluded.

There can be k=0,1,2 unburned weight-four vertices, requiring at least 3k extras. If k=2, at most one extra remains, so at most one weight-three vertex can resist its at least two higher neighbors. If one resists it uses that extra and weight two burns from at least four higher neighbors. Then weight three and four burn. If k=1, at most four extras remain, and there can be j=0,1,2 resisting weight-three vertices, each using at least two extras. If j=2 no other extras remain and weight two burns from at least three higher neighbors. If j=1 at most two extras remain and at most one weight-two vertex can resist four higher neighbors. Weight one burns from at least five higher neighbors, then weight two and the remaining weight-three vertex burn. If j=0 at most one weight-two vertex can resist, using three extras, and weight one ignites it. In all of these k=1 cases the weight-four vertex burns after the low layers, since its capacity is at most six.

If k=0, each resisting weight-three vertex uses at least three extras, so j≤2. With j=2 at most one extra remains, hence at most one weight-two vertex resists. Weight one burns, then weight two, then each weight-three vertex burns from all seven neighbors and at most five chips. With j=1 at most four extras remain. At most two weight-two vertices resist, each using at least two extras. If one or more resist, weight one burns from at least four higher neighbors and at most two chips. If none resists, weight one burns from six higher neighbors. After this, a weight-two vertex can still resist only with six chips and adjacency to the resisting weight-three vertex. It then uses all four remaining extras, and the weight-three vertex has at most four chips and sees six neighbors. It burns, then that weight-two vertex burns. If j=0, at most two weight-two vertices can resist, each holding at least three extras. If one or more resist, weight one burns from at least four higher neighbors and at most four chips, with strict inequality because one resistor leaves at least five neighbors and two leave at most one extra chip. If none resist, at most one weight-one vertex can hold six, and zero ignites it. The whole cube burns.

### Other shapes in the cut table

An isolated addition u of weight at least three contributes a full pile of seven chips at u to the inside boundary divisor. Fire the closed-neighborhood part separately. With no weight-two addition this reduces to B with at most 7+3 extras. With one separate weight-two addition it reduces to the one-addition case with seven extras.

For two weight-two additions, the outside base has at most two chips at weight two, at most two at weight three, and none above. Only one weight-three vertex can have base two. With four extras, start in H_4. All its upper vertices burn by the seven-path property. At most one weight-four vertex resists, leaving at most one extra. At most one weight-three vertex can then resist, and it must use that last extra. If it does, weight two burns from at least four higher neighbors. If every weight-four vertex burns immediately, at most one weight-three vertex can resist, since one vertex needs at least two extras and any other needs at least three. This leaves at most two extras and at most one weight-two resistance, which weight one ignites. If every weight-three vertex burns, at most one weight-two vertex can resist with three extras and weight one again ignites it. Any remaining weight-three and weight-four vertices now burn.

For the shape with one weight-two addition and an adjacent weight-three addition, the outside base has at most three chips at weight two, one at weight three, one at weight four and none above. The four weight-four base chips and two extras give at most six in H_4. All upper vertices burn by the seven-path property. A weight-four vertex can resist only by using both extras. If that happens, the weight-three layer burns from at least three higher neighbors and capacity at most one, followed by the weight-four vertex. Otherwise the weight-three layer burns from four higher neighbors and capacity at most three. A weight-two vertex can resist only by using both extras and holding five. Weight one ignites it.

For three weight-two additions, there is one extra and no base chip above weight three. H_4 burns. A weight-three vertex may resist only with three base chips and the extra. In that case weight two burns from at least four higher neighbors and capacity at most two. If there is no resistance, weight two burns from five higher neighbors. Lower layers burn as well.

For a weight-three addition adjacent to two or three weight-two additions, there are at most one extra and four base chips at weight four. Above weight four there is no base. All upper vertices of H_4 burn by the seven-path property, and weight-four capacities are at most two, below their three higher neighbors. If there are two weight-two additions, the weight-three capacity is at most three, including the extra. With three weight-two additions it is also at most three because there are no extras. Weight two has capacity at most four. All the remaining layers burn.

## Conclusion

A positive-rank divisor of degree at most 52 would give a legal egg-separating firing cut by the same nested firing argument as in the published six- and seven-cube proofs. Its smaller side must be one of the shapes in the table. The divisor at that step is equivalent to one of the rank-zero divisors just handled, which is impossible. Hence 53≤gon(Q7)≤64. Priority for the bound is unverified. [Harp et al., Theorem 4.1](https://arxiv.org/pdf/2006.01020#page=3)

## Verification

The runnable high-layer checker below passed all 225 orbits. An independent exact depth-first augmenting-path implementation, with explicit source and sink nodes, passed all 5,673 terminal choices in H_3 and 702 in H_4 without symmetry reduction on the opposing pairs. A separate exact face count considered 401,930 selections of up to eight pairs and found dimension-seven boundary minima 42, 45, 48, 51, 52, 55, 58, 59 and 62 for sizes 8 through 16. Independent seven-cube arithmetic gave minimum 53 over sizes 17 through 64. A separate generic Dhar reducer found a rank-zero witness in all 206,016 test instances. These included every two-location allocation of the full extra budget for the closed neighborhood and the one-addition shape, plus seeded placements on twelve representative cuts. The analytical rank argument covers all configurations, including those outside that replay.

## Runnable checker

Save the code as `check-q7-high-layer.cjs`, then run `node check-q7-high-layer.cjs 3` and `node check-q7-high-layer.cjs 4`.

```js
const vertices = Array.from({ length: 128 }, (_, v) => v);
const weight = v => v.toString(2).replaceAll("0", "").length;
const layer = Number(process.argv[2] ?? 3);
if (layer !== 3 && layer !== 4) throw Error('Use layer 3 or 4');
const core = vertices.filter(v => weight(v) >= layer + 1);
const neighbors = vertices.map(v =>
  Array.from({ length: 7 }, (_, i) => v ^ (1 << i)).filter(w => weight(w) >= layer)
);
const size = 128;
const matrix = new Int8Array(size * size);
for (const v of vertices) {
  if (weight(v) < layer) continue;
  for (const u of neighbors[v]) matrix[size * v + u] = 1;
}

function hasTwelvePaths(a, b, c) {
  const residual = matrix.slice();
  const queue = new Int16Array(size);
  const parent = new Int16Array(size);
  const top = size - 1;
  for (let flow = 0; flow < 12; flow++) {
    parent.fill(-1);
    queue[0] = top;
    queue[1] = a;
    parent[top] = top;
    parent[a] = a;
    let head = 0;
    let tail = 2;
    let end = -1;
    while (head < tail && end < 0) {
      const v = queue[head++];
      for (const u of neighbors[v]) {
        if (parent[u] >= 0 || residual[size * v + u] === 0) continue;
        parent[u] = v;
        queue[tail++] = u;
        if (u === b || u === c) {
          end = u;
          break;
        }
      }
    }
    if (end < 0) return false;
    while (parent[end] !== end) {
      const v = parent[end];
      residual[size * v + end]--;
      residual[size * end + v]++;
      end = v;
    }
  }
  return true;
}

let checks = 0;
const top = size - 1;
for (let w = layer + 1; w <= 6; w++) {
  const a = (1 << w) - 1;
  const seen = new Set();
  for (const b of core) {
    if (b === a || b === top) continue;
    for (const c of core) {
      if (c <= b || c === a || c === top) continue;
      const patternCounts = Array(8).fill(0);
      for (let i = 0; i < 7; i++) {
        const pattern = ((a >> i) & 1) * 4 + ((b >> i) & 1) * 2 + ((c >> i) & 1);
        patternCounts[pattern]++;
      }
      const key = patternCounts.join(",");
      if (seen.has(key)) continue;
      seen.add(key);
      if (!hasTwelvePaths(a, b, c)) throw Error("Cut of size below twelve");
      checks++;
    }
  }
}
if (checks !== (layer === 3 ? 195 : 30)) throw Error("Unexpected orbit count");
console.log(checks + " terminal orbits with at least twelve paths");
```
