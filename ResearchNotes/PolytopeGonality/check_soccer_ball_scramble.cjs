function replay({a,e}, capFace, capCut, mode) {
 const n=a.length, faces=[], link=(u,v)=>Math.min(u,v)*n+Math.max(u,v);
 for(let s=0;s<n;s++) {
  const p=[s], seen=new Set(p);
  function walk(v) { for(const w of a[v]) {
   if(w===s) {
    if(p.length<3 || p[1]>v)continue;
    if(p.some((u,i)=>p.some((r,j)=>j>i+1 && !(i===0 && j===p.length-1) && a[u].includes(r))))continue;
    const root=a.findIndex((_,i)=>!seen.has(i)), q=[root], reached=new Set([...p,root]);
    for(let i=0;i<q.length;i++)for(const y of a[q[i]])if(!reached.has(y)){reached.add(y);q.push(y);}
    if(q.length===n-p.length)faces.push(p.slice());
   } else if(w>s && p.length<capFace && !seen.has(w)){p.push(w);seen.add(w);walk(w);seen.delete(w);p.pop();}
  }}
  walk(s);
 }
 const edgeIndex=new Map(e.map(([u,v],i)=>[link(u,v),i])), incident=e.map(()=>[]), dual=faces.map(()=>[]);
 for(let i=0;i<faces.length;i++){const c=faces[i];for(let j=0;j<c.length;j++){
  const u=c[j],v=c[(j+1)%c.length];incident[edgeIndex.get(link(u,v))].push([i,u<v?1:-1]);
 }}
 if(n-e.length+faces.length!==2 || !incident.every(z=>z.length===2))throw Error("face list");
 for(let i=0;i<incident.length;i++){const [[u,x],[v,y]]=incident[i];if(u===v || dual[u].some(([w])=>w===v))throw Error("dual not simple");
  dual[u].push([v,i,-x*y]);dual[v].push([u,i,-x*y]);}
 const sgn=new Int8Array(faces.length), bfs=[0]; sgn[0]=1;
 for(let i=0;i<bfs.length;i++)for(const [j,,s] of dual[bfs[i]]){
  const want=sgn[bfs[i]]*s;if(sgn[j] && sgn[j]!==want)throw Error("orientation");
  if(!sgn[j]){sgn[j]=want;bfs.push(j);}
 }
 if(bfs.length!==faces.length)throw Error("dual disconnected");
 for(let v=0;v<n;v++){
  const L=new Map(a[v].map(j=>[j,[]]));
  for(const c of faces){const i=c.indexOf(v);if(i<0)continue;const x=c[(i+c.length-1)%c.length],y=c[(i+1)%c.length];L.get(x).push(y);L.get(y).push(x);}
  const q=new Set([a[v][0]]);for(const x of q)for(const y of L.get(x))q.add(y);
  if(q.size!==a[v].length || [...L.values()].some(x=>x.length!==2))throw Error("vertex link");
 }
 const eggs=mode==='decagons'?faces.filter(c=>c.length===10):[];
 if(mode==='decagons' && (eggs.length!==12 || new Set(eggs.flat()).size!==n || n!==120))throw Error("egg partition");
 const size=Array(capCut+1).fill(0), counts=Array(capCut+1).fill(0), edgeCut=new Uint8Array(e.length), reached=new Uint8Array(n), q=new Uint8Array(n);
 const bounded=new Set();for(let s=0;s<dual.length;s++){
  const p=[s], C=[], vis=new Uint8Array(dual.length);vis[s]=1;
  function walk(v){for(const [w,j] of dual[v]){
   if(w===s){
    if(p.length<3 || p[1]>v)continue;
    const k=p.length; C[k-1]=j;counts[k]++;
    for(let i=0;i<k;i++)edgeCut[C[i]]=1;
    reached.fill(0);reached[0]=1;q[0]=0;let end=1;
    for(let i=0;i<end;i++)for(const z of a[q[i]])if(!reached[z]&&!edgeCut[edgeIndex.get(link(q[i],z))]){reached[z]=1;q[end++]=z;}
    if(mode==='decagons' && eggs.some(c=>c.every(x=>reached[x])) && eggs.some(c=>c.every(x=>!reached[x])))throw Error("decagon egg-cut below 10");
    if(2*end===n)throw Error('unexpected balanced cut');
    bounded.add(reached.reduce((v,b,i)=>b===(end<n/2?1:0)?v|(1n<<BigInt(i)):v,0n));
    size[k]=Math.max(size[k],Math.min(end,n-end));
    for(let i=0;i<k;i++)edgeCut[C[i]]=0;
   } else if(w>s && !vis[w] && p.length<capCut){vis[w]=1;p.push(w);C[p.length-2]=j;walk(w);p.pop();vis[w]=0;}
  }}
  walk(s);
 }
 return {faces:faces.length,size,counts,bounded};
}

function soccer(g) {
 const {a}=g,N=a.length,B=a.map((_,i)=>1n<<BigInt(i));
 const {size,counts,bounded}=replay(g,6,9,"paths");
 const pop=x=>{let z=0;for(;x;x&=x-1n)z++;return z;};
 const maximal=[];
 for(const x of [...bounded].sort((a,b)=>pop(b)-pop(a)))if(!maximal.some(y=>(y&x)===x))maximal.push(x);
 const d=a.map((_,i)=>{const D=a.map(()=>-1),q=[i];D[i]=0;for(let j=0;j<q.length;j++)for(const u of a[q[j]])if(D[u]<0){D[u]=D[q[j]]+1;q.push(u);}return D;});
 const eggs=new Map();
 for(let u=0;u<N;u++)for(let v=u+1;v<N;v++){
  const pair=B[u]|B[v]; if(maximal.some(c=>(c&pair)===pair))continue;
  function walk(x,p,m){if(x===v){eggs.set(m,p);return;}
   for(const y of a[x])if(d[y][v]===d[x][v]-1)walk(y,[...p,y],m|B[y]);}
  walk(u,[u],B[u]);
 }
 const L=[...eggs].sort((x,y)=>x[1].length-y[1].length);let nodes=0;
 function canHit(forb,k,L) {
  nodes++;if(!L.length)return true;if(!k)return false;
  const score=new Int16Array(N);
  for(const [,p] of L)for(const i of p)score[i]++;
  let packed=0n,ct=0,min=Infinity,val=-1,chosen=0n;
  for(const [mask,p] of L){
   const avail=mask&~forb;if(!avail)return false;
   if(!(avail&packed)){packed|=avail;if(++ct>k)return false;}
   let cnt=0,sum=0;for(const i of p)if(avail&B[i]){cnt++;sum+=score[i];}
   if(cnt<min||(cnt===min&&sum>val)){min=cnt;val=sum;chosen=avail;}
  }
  const seq=[];for(let i=0;i<N;i++)if(chosen&B[i])seq.push(i);seq.sort((a,b)=>score[b]-score[a]);
  if(k<=2){let biggest=0;for(let i=0;i<N;i++)if(!(B[i]&forb))biggest=Math.max(biggest,score[i]);if(biggest*k<L.length)return false;}
  for(const i of seq){
   forb|=B[i];if(canHit(forb,k-1,L.filter(([m])=>!(m&B[i]))))return true;
  }
  return false;
 }
 if(canHit(0n,9,L))throw Error("there is a nine-vertex hitting set");
 return {cyclesByLength:counts,maxSmallerSide:size,maximalSmallerSides:maximal.map(pop),eggs:L.length,nodes};
}

const fs=require("node:fs");
const path=require('node:path');
const [head,...e]=fs.readFileSync(process.argv[2] || path.join(__dirname,'graphs','truncated_icosahedron.txt'),"utf8").trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).map(Number));
const [n,m]=head;if(n!==60||m!==90||e.length!==m)throw Error("unexpected graph size");
const a=Array.from({length:n},()=>[]);for(const [u,v] of e){a[u].push(v);a[v].push(u);}
console.log(soccer({a,e}));
