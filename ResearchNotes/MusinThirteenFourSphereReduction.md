# Attaining thirteen anywhere forces thirteen on the four-sphere

**Update.** The [seventeen-face bound on the four-sphere](MusinFourSphereSeventeen.md) now combines with this reduction to exclude thirteen everywhere.

**New reduction, not a sharpness claim.** Any nonspherical connected 13-vertex fiber component uses at most three active coordinates. Consequently, a thirteen-face spherical representative of the nonzero class at any dimension gives a thirteen-face representative S4 → S2 via Musin's vertex-link model. The same necessary implication holds for a geometric example by the pyramid comparison. This proves a necessary condition for higher-dimensional or geometric attainment, not that a base example exists or lifts to those settings. It follows up on the [thirteen-face lower bound](MusinSpernerThirteen.md).

**Edge compression.** Musin's [coordinate-count lemma](https://arxiv.org/html/2007.08715v8#S3.SS4) gives sum of alphabet sizes ≤13. Each active direction has at least three edges. If it supports a triangular face, its three sides suffice. Otherwise any edge in that direction has two incident rectangles, whose opposite parallel edges occur on distinct other lines (an edge and an opposite parallel edge determine the rectangle). Coordinate compression, as in [the thirteen-face lower bound, §2](MusinSpernerThirteen.md#2-reducing-the-alphabet-sizes), preserves or increases the number of ambient Hamming edges separately in each direction. Fixing the tuple and polygon conventions of that note, write \(V\) for the number of vertices, \(E\) for the number of edges, and \(F_3\) for the number of triangular faces. The formula \(\chi=V-E/2+F_3/4\) follows by counting edge–face incidences, so \(V=13\) and \(\chi\le0\) imply \(2E\ge52+F_3\). Thus enumerate ideals of size 13 in the alphabet boxes, requiring at least three edges in each direction. For q≥5 every upper bound is at most 22; for q=4, the only bounds ≥26 (required by Euler characteristic) are:
- (2,2,2,6): 27.
- (2,2,2,7): 30.
- (2,2,3,6): 27.
- (2,3,3,5): 26.

**The two boxes with at most two triangles.** For a nonspherical component, 2E≥52+F3. Thus (2,3,3,5) requires F3=0 and (2,2,3,6) has F3≤2. For any coordinate, each unordered pair of values occurs on an even number of triangular faces, by counting incidences of edges with that pair (rectangles contribute twice). Hence either there are no triangles, or exactly two using the same triple in one direction. The two must be on distinct lines, as a triangle is determined by its tuples. If a value-pair occurs on an edge and in no triangle, it occurs on at least three distinct lines: the two distinct rectangles incident to any such edge go to two distinct other lines. The projection graph on the s values is connected, so absent triangles there are at least 3(s−1) edges in this direction. In the direction with two triangles there are at least s distinct used pairs, since the projection graph contains a triangle. Its three special pairs each occur on at least two edges, all other pairs on at least three. This still gives at least 3(s−1) edges. Summing forces E≥3(13−4)=27, eliminating (2,3,3,5). In (2,2,3,6) the exact ideal calculation has **no** size-13 ideal with directional counts at least (3,3,6,15), eliminating it too.

**The boxes with three binary colors.** Slice by the remaining color. With m vertices a slice lies in the 3-cube and can contribute at most g(m) binary edges, where g for m=1..8 is (0,1,2,4,5,7,9,12) (enumerate the 256 subsets, or take complements in the cube). There must be at least nine binary edges total. A binary direction confined to one slice would need a cycle on the base of that slice: all its i-edges have two rectangles, so the 2-regular active-line graph lies in the remaining two binary coordinates. Its cycle must have four active lines, requiring all eight vertices of that slice. If all binary edges are in that same slice, at a vertex incident with binary edges these edges are closed under adjacency in its cyclic link, since no rectangle links a binary edge to another slice and no triangle mixes directions. So the whole component would lie in that slice, impossible. With seven nonempty slices, the only partition reaching nine binary edges is (7,1,1,1,1,1,1), impossible by confinement. With six nonempty slices the only possibilities are:
- (8,1,1,1,1,1): all binary edges would be in the one slice, excluded above.
- (7,2,1,1,1,1): at most one binary direction occurs outside the large slice, confining the other two to size seven.
- (6,3,1,1,1,1): equality requires both possible binary edges on the 3-set. There is no internal square at either, and with only one other nontrivial slice an edge there cannot have two distinct external rectangles.
- (6,2,2,1,1,1): equality requires an edge at both 2-sets. Neither can have an internal square. Their edge must have rectangles to both of the other nontrivial slices, so both 2-sets use the same binary direction, confining the other two to size six.
- (5,4,1,1,1,1): equality requires four edges in the 4-set, hence a square using two directions. The other binary direction is confined to size five.
- (4,4,2,1,1,1): equality requires both squares and a binary edge in the 2-set. This edge must lead by rectangles to both squares, so they share that direction. If they share both directions the third is absent; if they have different second directions, each second direction is confined to size four.
Thus both profiles are impossible. Together the four exclusions prove the combinatorial claim.

**From fibers to maps.** In a map realizing thirteen over a facet, the product-framed fiber has a component with nonzero stable class. That component needs at least thirteen vertices: for up to eleven this was shown componentwise in the [original disproof](MusinSpernerNineFaceSharpness.md), and the [twelve-vertex exclusion](MusinSpernerThirteen.md) also applies componentwise, using the vertex link if at most three coordinates vary. Thus the chosen component is the entire 13-vertex fiber and is nonspherical. If the target dimension exceeds two, one of the facet colors is fixed. Apply [Musin’s Lemma 3.5](https://arxiv.org/html/2007.08715v8#S3.SS3) to its common source vertex, preserving the count and the nonzero stable framed class, until the target is a two-sphere. For a geometric example, [Musin’s pyramid comparison](https://arxiv.org/html/2007.08715v8#S2) first gives a spherical representative, whose count is exactly thirteen by the lower bound.

AI-assisted proof, separately checked; not peer-reviewed or Lean-formalized.

**Exact checker.** Enumerates downward ideals in topological numeric order (proper coordinatewise predecessors have smaller indices) and counts each edge toward the lower tuple. The cube bounds come from its 256 subsets; the possible slice sizes are the partitions of thirteen into six or seven positive parts bounded by eight.
```js

function maxDown(bounds,N=13,L=null){
 const dims=bounds.length,mult=[1]; for(let i=1;i<dims;i++)mult.push(mult.at(-1)*bounds[i-1]);
 const size=mult.at(-1)*bounds.at(-1),point=Array.from({length:size},(_,j)=>bounds.map((b,i)=>Math.floor(j/mult[i])%b));
 const rank=point.map(p=>p.reduce((a,b)=>a+b,0)),pred=point.map((p,i)=>p.map((v,j)=>v?i-mult[j]:-1).filter(j=>j>=0));
 const present=new Set([0,...mult]); const choices=point.map((_,i)=>i).filter(i=>!present.has(i));
 let best=-1,num=0,opts=[],nodes=0;
 function go(ix,k,E){
  nodes++;
  if(k===N){let z=Array(dims).fill(0);for(let i of present)for(let j=0;j<dims;j++)z[j]+=point[i][j];if(z.some((x,j)=>x<(L?L[j]:3)))return;num++;if(E>=best){if(E>best){opts=[];best=E;}if(opts.length<10)opts.push([...present].map(i=>point[i]));}return;}
  for(let j=ix;j<choices.length;j++){let v=choices[j];if(pred[v].every(i=>present.has(i))){present.add(v);go(j+1,k+1,E+rank[v]);present.delete(v);}}
 }
 go(0,dims+1,dims);return {bounds,best,num,opts,nodes};
}
function partitions(n,k,min=2){
 if(!k)return n===0?[[]]:[];
 let out=[];for(let i=min;i*k<=n;i++)for(let r of partitions(n-i,k-1,i))out.push([i,...r]);return out;
}

for(let d=4;d<=6;d++)for(let s=2*d;s<=13;s++)
 for(const b of partitions(s,d))console.log(b.join(""),maxDown(b).best);
if(maxDown([2,2,3,6],13,[3,3,6,15]).num!==0)throw Error("2236");
const g = Array(9).fill(0);
for (let mask=1; mask<256; mask++) {
 let e=0,k=0;
 for(let v=0;v<8;v++) if((mask>>v)&1) {
  k++;
  for(const bit of [1,2,4]) if((v&bit)&&((mask>>(v^bit))&1)) e++;
 }
 g[k]=Math.max(g[k],e);
}
console.log(g.slice(1));
for(const k of [6,7]) console.log(partitions(13,k,1).filter(p=>p.at(-1)<=8&&p.reduce((sum,v)=>sum+g[v],0)>=9));
```
