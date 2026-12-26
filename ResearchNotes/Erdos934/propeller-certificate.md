# Erdős #934: compact propeller witness and edge-deletion checks

Source convention: [Erdős #934](https://www.erdosproblems.com/934) and [Cambie et al.](https://arxiv.org/html/2103.11898). A qualifying graph here has maximum degree at most four and **its own** line graph has diameter at most three, i.e. any two edges have endpoints at distance at most two. Distances are not inherited from a larger graph after deleting edges.

## A hand-check for the 60-edge graph
The named graph is the previously published propellor Pr₁₀(1,4,3,2) in [Potočnik and Wilson §13.1](https://arxiv.org/html/1608.04158#S13.SS1), not a new graph construction. Take A_i, B_i, C_i with i modulo 10, with edge types A_iA_(i+1), C_iC_(i+2), A_iB_i, B_iC_i, B_iA_(i+4), B_iC_(i+3). It has 30 vertices all of degree four. For edge e=ab, compute S=V minus the union of the two closed radius-two balls around a and b. Qualification for e says exactly that S is independent. Cyclic translation gives these six check rows:
- A0-A1: B3, B4, C2, C5, C8.
- C0-C2: A5, A8, B3, B6, C1.
- A0-B0: A7, B2, B8, C4, C7.
- B0-C0: A2, A6, A8, B1, C9.
- B0-A4: A7, B2, B8, C6, C9.
- B0-C3: A2, A6, A8, B9, C4.
Checking each row against the six edge formulas is enough. For example, A_2 and B_7 are each distance two from A_0; A_2 has no neighbor at distance two from A_0, while B_7 has one, C_0. Thus the graph is **not distance-regular**, and its existence is not subsumed by a classification confined to distance-regular graphs.

## Proper subgraphs do not supply the next large examples
For a fixed ambient graph, precompute for every disjoint pair of edges the sets of one or two *intermediate edges* for every line-graph walk of length at most three between the pair. If no such intermediate set survives a current deletion set and both endpoints in the line graph (the original pair of edges) survive, then every qualifying subgraph of that current graph must delete at least one edge of that pair. Branch on the two deletions; removing additional edges cannot restore the lost short walk. Adjacent edge pairs require no test.

This exhaustive branch check shows:
- No proper qualifying edge-subgraph of the 60-edge propeller has 40 or more edges. Under the cyclic shift, the six initial deletions are representative; with at most 20 deleted edges the searches respectively visit 24,987; 23,592; 25,113; 21,573; 23,035; and 17,749 states.
- No proper qualifying edge-subgraph of the 70-edge Odd graph KG(7,3) has 47 or more edges. The permutations of the ground set are transitive on its edges, so one initial deletion suffices. With at most 23 deletions it visits 110,403 states.
- This applies only to taking subgraphs, not to adding replacement edges or constructing new graphs. The old 53-edge construction obtained by subdividing one edge of the incidence graph of PG(2,3) does qualify (also reproduced independently), so the next search below the 60-edge witness should not just delete edges from either known high example.

## Reproduction
Run the accompanying `erdos-934-propeller-checker.js` with Node.js. The proper-subgraph tests should report found=false throughout. The 60-edge witness check uses the 30-vertex bitset. The 35-vertex Odd graph test uses only the edge-mask routine, which uses BigInt.

```js

function graph(n,a,b,c,d){
 const E=[],N=Array(3*n).fill(0);
 function add(x,y){if(x===y||N[x]>>y&1)return;E.push([x,y]);N[x]|=1<<y;N[y]|=1<<x}
 for(let i=0;i<n;i++){
  add(i,(i+a)%n);add(2*n+i,2*n+(i+d)%n);
  add(i,n+i);add(n+i,2*n+i);add(n+i,(i+b)%n);add(n+i,2*n+(i+c)%n);
 }
 return {E,N};
}
function qualifying({E,N}){
 const reach=N.map((m,i)=>N.reduce((z,a,j)=>m>>j&1?z|a:z,m|(1<<i)));
 return E.every(([a,b])=>{let s=reach[a]|reach[b];return E.every(([x,y])=>(s>>x&1)||(s>>y&1));});
}
function run(n){
 let out=[], c=0;
 for(let a=1;a<n;a++)for(let b=1;b<n;b++)for(let j=1;j<n;j++)for(let d=1;d<n;d++){
  let g=graph(n,a,b,j,d);if(g.E.length!==6*n)continue;
  c++;if(qualifying(g))out.push([a,b,j,d]);
 }
 return {c,out};
}
function proper(E,reps,cutoff){
 const n=E.length,B=E.map((_,i)=>1n<<BigInt(i)), A=E.map(([a,b])=>E.map(([c,d])=>a===c||a===d||b===c||b===d));
 const R=E.map((_,i)=>E.map((_,j)=>j).filter(j=>A[i][j]&&i!==j));
 let con=[];
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(!A[i][j]){
  let W=new Set;
  for(let p of R[i]){if(A[p][j])W.add(B[p]);else for(let q of R[j])if(A[p][q]&&!A[i][q])W.add(B[p]|B[q])}
  con.push([B[i],B[j],B[i]|B[j],[...W]]);
 }
 const out=[];
 for(let r of reps){
  let memo=new Set,ct=0;
  function f(rem,c){
   if(memo.has(rem))return false;memo.add(rem);ct++;
   const bad=con.find(([i,j,ij,W])=>!(rem&ij)&&W.every(w=>w&rem));
   if(!bad)return true;
   if(c===cutoff)return false;
   return f(rem|bad[0],c+1)||f(rem|bad[1],c+1);
  }
  out.push({e:E[r],found:f(B[r],1),states:ct});
 }
 return out;
}
function kg(){
 let X=Array.from({length:128},(_,i)=>i).filter(i=>i.toString(2).replaceAll("0","").length===3),E=[];
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)if(!(X[i]&X[j]))E.push([i,j]);
 return E;
}
const G60=graph(10,1,4,3,2);
console.log(qualifying(G60),proper(G60.E,[0,1,2,3,4,5],20));
console.log(proper(kg(),[0],23));
```
