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
 for(let s=0;s<dual.length;s++){
  const p=[s], C=[], vis=new Uint8Array(dual.length);vis[s]=1;
  function walk(v){for(const [w,j] of dual[v]){
   if(w===s){
    if(p.length<3 || p[1]>v)continue;
    const k=p.length; C[k-1]=j;counts[k]++;
    for(let i=0;i<k;i++)edgeCut[C[i]]=1;
    reached.fill(0);reached[0]=1;q[0]=0;let end=1;
    for(let i=0;i<end;i++)for(const z of a[q[i]])if(!reached[z]&&!edgeCut[edgeIndex.get(link(q[i],z))]){reached[z]=1;q[end++]=z;}
    if(mode==='decagons' && eggs.some(c=>c.every(x=>reached[x])) && eggs.some(c=>c.every(x=>!reached[x])))throw Error("decagon egg-cut below 10");
    size[k]=Math.max(size[k],Math.min(end,n-end));
    for(let i=0;i<k;i++)edgeCut[C[i]]=0;
   } else if(w>s && !vis[w] && p.length<capCut){vis[w]=1;p.push(w);C[p.length-2]=j;walk(w);p.pop();vis[w]=0;}
  }}
  walk(s);
 }
 const maxE=[];
 if(typeof mode==='number'){
  const bit=a.map((_,i)=>1n<<BigInt(i)), ib=new Map(bit.map((b,i)=>[b,i])), adj=a.map(N=>N.reduce((m,x)=>m|bit[x],0n));
  for(let s=0;s<n;s++){
   let S=new Map([[bit[s],0]]);const forbidden=(1n<<BigInt(s))-1n;
   for(let k=1;k<=mode-1;k++){
    const T=new Map();for(const [set,m] of S){
     maxE[k-1]=Math.max(maxE[k-1]??0,m);if(k===mode-1)continue;
     let B=0n;for(let x=set;x;x&=x-1n)B|=adj[ib.get(x&-x)];B&=~(set|forbidden);
     for(let x=B;x;x&=x-1n){const b=x&-x,U=set|b;if(T.has(U))continue;let num=0;
      for(let z=adj[ib.get(b)]&set;z;z&=z-1n)num++;T.set(U,m+num);}
    }S=T;
   }
  }
  if(size.some(x=>x>=mode))throw Error("uniform egg-cut too small");
 }
 return {faces:faces.length,size,counts,maxE};
}
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
// Read the graph files relative to this script, not the working directory.
for(const [name, capFace, capCut, mode] of [
 ['rhombicosidodecahedron',5,9,7],
 ['snub_dodecahedron',5,14,9],
 ['truncated_icosidodecahedron',10,9,'decagons']
]){
 const [head,...e]=fs.readFileSync(path.join(__dirname,'graphs',name+'.txt'),'utf8').trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).map(Number));
 const [n,m]=head;if(e.length!==m)throw Error('edge count');
 const a=Array.from({length:n},()=>[]);for(const [u,v] of e){a[u].push(v);a[v].push(u);}
 const out=replay({a,e},capFace,capCut,mode);
 const expected={
  rhombicosidodecahedron:[0,1,3,4,6,8],
  snub_dodecahedron:[0,1,3,5,7,9,11,13],
  truncated_icosidodecahedron:[]
 };
 assert.deepEqual(out.maxE,expected[name]);
 if(name==='snub_dodecahedron') {
  const classes=[[0,1,38,39,50,51],[2,3,40,41,46,47],[4,6,32,33,48,49],[5,7,24,25,56,57],[8,10,27,29,52,53],[9,11,36,37,42,44],[12,13,19,21,54,55],[14,15,16,17,58,59],[18,20,26,28,43,45],[22,23,30,31,34,35]];
  const vectors=["0001111211","0001111211","0001111211","0000000100","0000000100","0000000000","0000000100","0000000000","1111111200","1111111200"];
  assert.deepEqual(classes.flat().slice().sort((x,y)=>x-y),Array.from({length:n},(_,i)=>i));
  const c=Array(n);classes.forEach((row,i)=>row.forEach(v=>{c[v]=i;}));
  const D=c.map(i=>i===5?2:i===7?4:0);
  assert.equal(D.reduce((x,y)=>x+y,0),36);
  for(let q=0;q<n;q++) {
   const F=c.map(i=>Number(vectors[c[q]][i]));
   for(let v=0;v<n;v++)
    assert(D[v]-a[v].reduce((z,w)=>z+F[v]-F[w],0)>=Number(v===q));
  }
 }
 console.log(name,out);
}
