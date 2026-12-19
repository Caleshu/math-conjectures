# Exactly-once classes for compositions and multiset permutations

This follows up on Toufik Mansour's suggestion to test the length-five set-partition classification in two other settings. An occurrence here is an **order-isomorphic subsequence**: the chosen indices are increasing, and every equality and strict inequality among the selected values agrees with the pattern. The host is either a permutation of a fixed multiset of positive integers or an integer composition of a fixed sum.

The full length-five classification is **273 classes among 541 order patterns in each setting**, as proved below. The following restricted list states the result for the patterns from the original set-partition study.

**Restricted theorem.** Among the 52 pattern strings from the set-partition study (the restricted growth words of length five), there are exactly **48 exactly-once equivalence classes** in each setting. The same three classes are nonsingletons:
- `{11121, 11211, 12111}`;
- `{11221, 12211}`;
- `{12232, 12322}`.

The other 45 patterns are singletons. The assertion concerns precisely those 52 strings, not all 541 order patterns of length five. It holds for every multiset and for compositions of every total, not just the finite separating range. The second pair follows by reversing the entire host word.

## Two content-preserving bijections

Write a capped count as min(2, number of occurrences). Equality of capped counts preserves both avoidance and exactly-one containment. For either family below, assign each occurrence to the value b of its repeated symbol. We switch one b at a time. Each switch preserves the multiset of letters and every other level's capped count for **either** placement parameter. Thus we may process the finitely many levels with the old placement at unswitched levels and the new placement at switched levels. The total capped count is unchanged, and the inverse applies the inverse switches in reverse order.

### One greater letter between copies of the minimum

For any r≥2 and 1≤j<r, consider `1^j 2 1^(r−j)`. At level b, freeze the slots of letters below b. In the remaining slots view the word as N copies of b with N+1 gaps populated by letters above b. Keep those greater letters in their original order throughout. A greater letter in gap i (after i copies of b) contributes
`binom(i,j) binom(N−i,r−j)`.
For N<r the count is zero. For N=r only gap j contributes and every letter there has weight one. For N>r a positive weight is at least two, since both exponents are positive and there is a surplus of copies on at least one side. The gaps of positive weight form the interval [j,N−r+j].

Switch from j to j' by permuting gap sizes to send this interval to [j',N−r+j']; for instance, exchange the two set differences in increasing order. Reinsert the greater letters in their unchanged order using the new gap sizes. This is invertible and preserves the capped count at b under the switch. At any smaller repeat level, every altered slot remains greater than that level, so its count is unchanged. An occurrence at a larger repeat level uses only letters above b; their subsequence is fixed. Taking r=4 gives the first three-pattern class.

### One smaller prefix and one greater letter between copies of the middle

Now take any r≥2 and the patterns `1 2^j 3 2^(r−j)`, 1≤j<r. At level b, let a be the position of the first letter below b, and call a copy of b eligible if it follows a. If there is no such a or fewer than r eligible copies, leave the word unchanged at this step. Otherwise let B be the first eligible copy of b. Freeze the prefix through B and every slot occupied by a letter below b. In the remaining slots, view the eligible b's and greater letters as before, now with the first b fixed at B. Use only **internal** gaps for the same interval permutation: [j,N−r+j] lies within [1,N−1]. The ordered subsequence of greater letters is again fixed, and the prefix and N are invariant, so the inverse uses the same frozen slots.

An eligible greater letter in gap i gives `binom(i,j) binom(N−i,r−j)` occurrences with the letter at a as the smaller prefix. No greater letter outside the stated interval contributes any occurrence, since no other choice of smaller prefix can enable more b's than a does. If N>r, every positive contribution therefore already gives at least two occurrences. If N=r, every occurrence must use all eligible b's, so its count at b is the number of lower letters before B times the number of greater letters in gap j. The switch preserves the capped count in both cases.

At any repeat level m<b, the altered slots all stay above m, so nothing changes. At any m>b, the choices of the final r+1 indices (the repeated middle and the single greater letter) correspond via the unchanged subsequence of letters above b. For a particular choice, the number of completions is the number of m-smaller letters before its first selected index. If that first index is in the frozen prefix, the count is unchanged. Otherwise at least two valid smaller letters already occur in the prefix: the letter at a and the copy B. Such a choice therefore gives at least two occurrences both before and after the switch. This proves the claimed capped invariance at every other level. Taking r=3 gives the third class, including the pair in Mansour's original follow-up.

## Finite certificate for all inequivalences

Enumerating every composition of each sum 5 through 18 and counting occurrences by actual five-index subsequences yields 48 distinct signatures, with exactly the three groups above as repeated signatures. For example, sum 18 separates `12324` and `12342` by 999 versus 998; the latter pair agrees for all tested smaller sums. A composition count is the sum of the corresponding fixed-multiset counts over all inventories of that total, so each composition separation also separates the two patterns as fixed-multiset statistics. The bijections prove the equalities for unrestricted size; the finite step supplies only witnesses of inequality, not an extrapolation of equality.

The direct checker below runs with Node.js, with no dependencies.

```js
const assert = (ok) => { if (!ok) throw Error("verification failed"); };
const P = [];
function rgs(s,m) {
  if (s.length === 5) { P.push(s.join("")); return; }
  for (let a=1;a<=m+1;a++) rgs([...s,a],Math.max(m,a));
}
rgs([1],1);
assert(P.length===52);
const id = new Map(P.map((p,i)=>[p,i]));
const counts = Array.from({length:19},()=>new Uint32Array(52));
const cache=new Map(), w=[], occ=new Uint8Array(52);
function idx(a,b,c,d,e) {
  const key=(a<<20)|(b<<15)|(c<<10)|(d<<5)|e;
  if(cache.has(key))return cache.get(key);
  const s=[a,b,c,d,e], t=[...new Set(s)].sort((x,y)=>x-y);
  const i=id.get(s.map(x=>t.indexOf(x)+1).join(""))??-1;
  cache.set(key,i);
  return i;
}
function check(sum) {
  const n=w.length;
  if(n<5)return;
  occ.fill(0);
  for(let a=0;a<n-4;a++)for(let b=a+1;b<n-3;b++)
  for(let c=b+1;c<n-2;c++)for(let d=c+1;d<n-1;d++)
  for(let e=d+1;e<n;e++){
    const i=idx(w[a],w[b],w[c],w[d],w[e]);
    if(i>=0 && occ[i]<2) occ[i]++;
  }
  for(let i=0;i<52;i++)if(occ[i]===1)counts[sum][i]++;
}
function comp(rest,sum){
  if(rest===0){check(sum);return;}
  for(let x=1;x<=rest;x++){w.push(x);comp(rest-x,sum);w.pop();}
}
for(let n=5;n<=18;n++)comp(n,n);
const groups=new Map();
for(let i=0;i<52;i++){
  const s=counts.slice(5).map(row=>row[i]).join(",");
  if(!groups.has(s))groups.set(s,[]);
  groups.get(s).push(P[i]);
}
const nontrivial=[...groups.values()].filter(g=>g.length>1).map(g=>g.join("/")).sort();
assert(groups.size===48);
assert(JSON.stringify(nontrivial)===JSON.stringify(["11121/11211/12111","11221/12211","12232/12322"]));
assert(counts[18][id.get("12324")]===999 && counts[18][id.get("12342")]===998);
console.log(groups.size,nontrivial,counts[18][id.get("12232")],counts[18][id.get("12322")]);
```

## Full classification on fixed multisets: all 541 order patterns

The multiset result extends beyond the 52 strings above. A classical order pattern uses each of the ranks 1 through k for some k≤5, with repetitions allowed. The 541 length-five order patterns form **exactly 273 exactly-once equivalence classes on fixed-multiset permutations**. The next section shows that the same complete classification holds after summing over inventories.

Reversing positions preserves the multiset and gives an occurrence bijection. There are 13 palindromes: their three free positions can have any of the 13 order patterns of length three. Reversal alone therefore gives (541+13)/2 = 277 orbits. Using the lexicographically first pattern of each reversal orbit, the only further mergers are:
- `11121 / 11211`;
- `12232 / 12322`;
- `21222 / 22122`;
- `21223 / 22123`.

The first two follow from the gap switches above. The last two follow by complementing ranks in the first two and then taking reversal representatives. Indeed, for an arbitrary fixed multiset, interchange the smallest and largest distinct values, the next-smallest and next-largest, and so forth. This sends its permutations bijectively to those of a **fixed transformed multiset** and sends occurrences to occurrences of the rank complement. The original equivalence holds on the transformed multiset, so the complemented equivalence holds on the original one. Symmetry of the inventory is not needed.

The checker enumerates 366 positive multiplicity vectors of total 5 through 9 on an initial alphabet of at most five ranks. The exactly-once count signatures on these vectors separate all 273 classes. For example, `21322` and `22132` separate on inventory (1,3,3,2), with counts 676 and 674. As before, the bounded enumeration only supplies separating witnesses. A multiset separation need not survive summation over inventories, so the composition theorem needs its own witnesses.

```js
const assert=(x)=>{if(!x)throw Error("certificate failed")};
const P=[];
for(let x=0;x<3125;x++){
  let q=x,a=[],mask=0;
  for(let j=0;j<5;j++){const d=q%5;q=Math.floor(q/5);a.push(d+1);mask|=1<<d;}
  if((mask&(mask+1))===0)P.push(a.join(""));
}
P.sort();
assert(P.length===541);
const id=new Map(P.map((p,i)=>[p,i]));
const L=new Uint16Array(3125);
for(let k=0;k<3125;k++){
  let q=k,a=[],mask=0;
  for(let j=0;j<5;j++){const d=q%5;q=Math.floor(q/5);a.push(d);mask|=1<<d;}
  a.reverse();
  const rank=x=>{let z=1;for(let y=0;y<x;y++)z+=(mask>>y)&1;return z;};
  L[k]=id.get(a.map(rank).join(""));
}
const M=new Map(), w=[], occ=new Uint8Array(541), seen=[];
function visit(n,mask,key,alphabet){
  if(w.length<n){
    for(let x=0;x<alphabet;x++){w.push(x);visit(n,mask|(1<<x),key+10**x,alphabet);w.pop();}
    return;
  }
  if(mask!==(1<<alphabet)-1)return;
  if(!M.has(key))M.set(key,new Uint32Array(541));
  const out=M.get(key);
  for(let a=0;a<n-4;a++)for(let b=a+1;b<n-3;b++)
  for(let c=b+1;c<n-2;c++)for(let d=c+1;d<n-1;d++)for(let e=d+1;e<n;e++){
    const p=L[625*w[a]+125*w[b]+25*w[c]+5*w[d]+w[e]];
    if(occ[p]===0)seen.push(p);
    if(occ[p]<2)occ[p]++;
  }
  for(const p of seen){if(occ[p]===1)out[p]++;occ[p]=0;}
  seen.length=0;
}
for(let a=1;a<=5;a++)for(let n=5;n<=9;n++)visit(n,0,0,a);
assert(M.size===366);
const G=new Map(), can=p=>[p,[...p].reverse().join("")].sort()[0];
for(let i=0;i<P.length;i++){
  const sig=Array.from(M.values(),r=>r[i]).join(",");
  if(!G.has(sig))G.set(sig,new Set());
  G.get(sig).add(can(P[i]));
}
const pairs=[...G.values()].filter(g=>g.size>1).map(g=>[...g].sort().join("/")).sort();
assert(G.size===273);
assert(pairs.join(",")==="11121/11211,12232/12322,21222/22122,21223/22123");
assert(M.get(2331)[id.get("21322")]===676 && M.get(2331)[id.get("22132")]===674);
console.log({size:M.size,classes:G.size,pairs});
```

## Full classification on compositions of fixed sum

**Theorem.** The 541 length-five order patterns form exactly **273 exactly-once classes on integer compositions of fixed total**. Patterns are equivalent if their numbers of exactly-once compositions agree at every positive total. The classification is the same if the counts are indexed by both total and number of parts, rather than by total alone.

**Equalities.** For each total, sum the fixed-multiset exactly-once counts over inventories of that total. The per-inventory equalities established above prove equality after summation, including the two rank-complement pairs. The rank-complement step need not preserve the sum of each transformed inventory: it proves equality *on each original inventory* by applying an already established equality to the two counts on the same transformed inventory. The resulting equivalences therefore hold for every total, with or without conditioning on number of parts.

**Inequalities.** [The exact checker](check_mansour_fixed_sum_exactly_once.js) starts with one representative of each of the 273 candidate classes. At each total from 5 through 25 it enumerates all compositions, separates candidates by their counts, and discards classes already shown distinct from all others. The cumulative numbers of distinct signatures at totals 20 through 25 are 211, 231, 250, 262, 270, and 273. Thus all inequivalences are proved by finite witnesses. Since these counts aggregate over number of parts, a separation also witnesses inequality for at least one number of parts at the same total.

| Last pair separated | Exactly-once composition counts at total 25 |
|---|---:|
| `12345` versus `32154` | 63,403 vs 63,405 |
| `24134` versus `24314` | 72,646 vs 72,647 |
| `34124` versus `34214` | 81,588 vs 81,587 |

**Enumeration details.** The program lists inventories by nondecreasing partitions of the total. For each inventory it enumerates the distinct orders of its letters; it visits only the lexicographically lesser word in a reversal pair, then counts both orientations, or just one for a palindrome. Once actual letter values are assigned to the ranks of a candidate subsequence, the greedy earliest occurrence is coordinatewise earliest. An alternate occurrence exists exactly when some greedy coordinate can move right without crossing the next greedy coordinate (or right of the final greedy coordinate). In one direction the move directly makes a second occurrence. In the other, the last coordinate where any alternate occurrence differs can move right with its successor unchanged. Counts are capped at two, including when combining the separate choices of actual letter values. This test concerns subsequences, not contiguous blocks. An independent direct five-index enumeration of 2,361,960 concrete matching cases over three letters checked the capped matching routine. An independent backward scan reproduced the six counts in the table.

Run with `node ResearchNotes/check_mansour_fixed_sum_exactly_once.js`. No model or dependencies are needed.

## Relation to prior work

[Jelínek and Mansour, *Wilf-Equivalence on k-ary Words, Compositions, and Parking Functions*, EJC 16 (2009), R58](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r58), Lemma 2.4, proves content-preserving equivalence for **avoidance** of patterns with one minimum, one maximum, and the rest middle letters. It does not give the exactly-once result above. Full occurrence distributions are not equal: on the fixed multiset `{1,1,2,2,2,2,3}`, exactly-two counts for `12232` and `12322` are 6 and 5, respectively. See also [Jelínek, Mansour, Ramírez and Shattuck (2022)](https://arxiv.org/abs/2111.06185) for avoidance of pairs of patterns in the two host settings, a different question.
