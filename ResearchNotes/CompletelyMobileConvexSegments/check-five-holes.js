// Verify the proof's actual single-robot moves, not just the proposed matchings.
function verify(n) {
 const seg=[], idx=new Map();
 for(let i=0;i<n;i++) for(let j=i+1;j<n;j++){idx.set(i+','+j,seg.length);seg.push([i,j]);}
 const N=seg.length, bit=i=>1n<<BigInt(i), edge=(i,j)=>idx.get([Math.min(i,j),Math.max(i,j)].join(','));
 const sides=Array.from({length:n},(_,i)=>edge(i,(i+1)%n));
 const disjoint=(i,j)=>{let [a,b]=seg[i],[c,d]=seg[j];return a!==c&&a!==d&&b!==c&&b!==d&&((a<c&&c<b)===(a<d&&d<b));};
 const adj=seg.map((_,i)=>seg.reduce((mask,__,j)=>disjoint(i,j)?mask|bit(j):mask,0n));
 const H0=[0,2,4,6,8].map(i=>sides[i]), initial=seg.map((_,i)=>H0.includes(i)?-1:i);
 let at=initial.slice(), checks=new Set(), moves=0, swaps=0;
 function validate(){
  let mask=0n;for(let i=0;i<N;i++)if(at[i]<0)mask|=bit(i);
  if(checks.has(mask))return;
  if(at.filter(x=>x<0).length!==5)throw Error('hole count');
  const coverage=adj.map(a=>a&mask);
  for(let i=0;i<N;i++)if(at[i]>=0)for(let j=i+1;j<N;j++)if(at[j]>=0&&!(adj[i]&bit(j))&&!(coverage[i]&coverage[j]))throw Error('visibility');
  checks.add(mask);
 }
 function move(a,b){if(at[a]<0||at[b]>=0||!disjoint(a,b))throw Error('illegal move');at[b]=at[a];at[a]=-1;moves++;validate();}
 function relocate(target,reserved){
  const log=[];
  const H=()=>sides.filter(v=>at[v]<0);
  function shift(from,to){move(from,to);log.push([from,to]);}
  for(const f of target)if(at[f]>=0){
   while(H().some(h=>!disjoint(h,f))){
    const h=H().find(h=>!disjoint(h,f));
    if(target.includes(h))throw Error('fixed conflict');
    const b=sides.find(b=>!reserved.includes(b)&&at[b]>=0&&disjoint(b,f)&&H().every(h=>disjoint(b,h)));
    if(b===undefined)throw Error('no buffer');
    shift(b,h);
   }
   const h=H().find(h=>!target.includes(h));
   if(h===undefined)throw Error('no replaceable hole');
   shift(f,h);
  }
  if(H().length!==5||!target.every(h=>at[h]<0))throw Error('target mismatch');
  return ()=>{for(const [a,b] of log.slice().reverse())move(b,a);};
 }
 function local(h,x,a){move(x,a);move(h,x);move(a,h);}
 function checkSwap(x,y) {
  for(let j=0;j<N;j++){const expect=j===x?y:j===y?x:initial[j];if(at[j]!==expect)throw Error('wrong permutation');}
  swaps++;at=initial.slice();
 }
 // Construct a matching of six sides outside all endpoints of x,y.
 function matchingOutside(x,y){
  const banned=new Set([...seg[x],...seg[y]]);
  const E=[];
  for(const s of sides)if(seg[s].every(v=>!banned.has(v))&&E.every(t=>disjoint(s,t)))E.push(s);
  // The greedy order can lose one edge on a wrapping path; exact fallback.
  if(E.length<6) {
   const walk=(i,picked)=>{if(picked.length===6)return picked;if(i===n)return null;const s=sides[i];if(seg[s].every(v=>!banned.has(v))&&picked.every(t=>disjoint(s,t))){const result=walk(i+1,[...picked,s]);if(result)return result;}return walk(i+1,picked);};
   const result=walk(0,[]);if(!result)throw Error('no matching');return result;
  }
  return E.slice(0,6);
 }
 validate();
 const occupiedSides=sides.filter(s=>!H0.includes(s));
 for(let i=0;i<occupiedSides.length;i++)for(let j=i+1;j<occupiedSides.length;j++){
  const x=occupiedSides[i],y=occupiedSides[j],E=matchingOutside(x,y),[h,a,...rest]=E;
  const undo=relocate([a,...rest],[x,y]);local(h,x,a);local(h,y,a);local(h,x,a);undo();checkSwap(x,y);
 }
 // For every diagonal choose four sides on its longer open boundary arc,
 // then two more sides disjoint from them and from the diagonal endpoints.
 for(let x=0;x<N;x++)if(!sides.includes(x)){
  let [u,v]=seg[x];const arc1=Array.from({length:v-u-1},(_,i)=>u+i+1);
  const arc2=Array.from({length:n-(v-u)-1},(_,i)=>(v+i+1)%n);
  const arc=arc1.length>=arc2.length?arc1:arc2;
  const rest=arc.slice(0,8).filter((_,i)=>i%2===0).map((a,i)=>edge(a,arc[2*i+1]));
  const E=rest.slice();
  for(const s of sides)if(seg[s].every(t=>t!==u&&t!==v)&&E.every(t=>disjoint(s,t)))E.push(s);
  if(E.length<6)throw Error('arc matching');
  const [h,a]=E.slice(4,6), undo=relocate([a,...rest],[]);
  const y=at[h];if(!occupiedSides.includes(y))throw Error('not boundary identity');
  local(h,x,a);undo();checkSwap(x,y);
 }
 // The established swaps connect the occupied positions; each initial hole
 // is reachable by a boundary robot without losing the matching property.
 const g=sides.find(s=>H0.every(h=>disjoint(s,h)));
 for(const f of H0){move(g,f);move(f,g);}
 return {n,N,robots:N-5,swaps,moves,distinctHoleSets:checks.size};
}
for(const n of [17,18,19,20,23])console.log(JSON.stringify(verify(n)));
