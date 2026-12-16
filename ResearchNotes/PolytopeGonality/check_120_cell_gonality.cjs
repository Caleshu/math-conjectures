// Coordinates in Z[phi], scaled to circumradius 2. Pair [a,b] means a+b*phi.
const V=[];
for(let i=0;i<4;i++)for(const s of [-1,1])V.push(Array.from({length:4},(_,j)=>[i===j?2*s:0,0]));
for(let b=0;b<16;b++)V.push(Array.from({length:4},(_,j)=>[(b>>j&1)?1:-1,0]));
const t=[[0,0],[1,0],[0,1],[-1,1]];
function perm(p){
 if(p.length<4){for(let i=0;i<4;i++)if(!p.includes(i))perm([...p,i]);return;}
 if(p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2)return;
 for(let b=0;b<8;b++)V.push(p.map(i=>t[i].map(x=>i && (b>>(i-1)&1)?-x:x)));
}
perm([]);
const n=V.length,check=(b,msg)=>{if(!b)throw Error(msg);};
check(n===120&&new Set(V.map(x=>x.flat().join())).size===n,"vertices");
const dot=(x,y)=>x.reduce(([p,q],[a,b],i)=>{const [c,d]=y[i];return [p+a*c+b*d,q+a*d+b*c+b*d];},[0,0]);
check(V.every(x=>dot(x,x).join()==="4,0"),"radius");
function nonpositive(a,b){
 if(a<=0&&b<=0)return true;
 if(a>=0&&b>=0)return false;
 return a>0?a*a<=5*b*b:5*b*b<=a*a;
}
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
 const [p,q]=dot(V[i],V[j]);
 check(nonpositive(2*p+q-2,q-2),"no pair closer than the edges");
}
const a=V.map(x=>V.flatMap((y,j)=>{const [p,q]=dot(x,y);return p===0&&q===2?[j]:[];}));
check(a.every(N=>N.length===12),"regularity");

// The polar 120-cell has one vertex per tetrahedral facet of the 600-cell.
const nei=a.map(x=>new Set(x)),T=[],I=new Map();
for(let u=0;u<120;u++)for(const v of a[u])if(v>u)for(const w of a[u])if(w>v&&nei[v].has(w))
 for(const z of a[u])if(z>w&&nei[v].has(z)&&nei[w].has(z)){
  I.set([u,v,w,z].join(),T.length);T.push([u,v,w,z]);
 }
const A=T.map(()=>[]),faces=new Map();
T.forEach((t,i)=>t.forEach((_,j)=>{
 const s=t.filter((_,k)=>k!==j).join(),v=faces.get(s);
 if(v===undefined)faces.set(s,[i]);else v.push(i);
}));
check(T.length===600&&faces.size===1200,"dual counts");
for(const c of faces.values()){
 check(c.length===2,"triangle incidence");const [u,v]=c;A[u].push(v);A[v].push(u);
}
check(A.every(N=>N.length===4&&new Set(N).size===4),"dual regularity");
const reached=new Set([0]);for(const i of reached)for(const j of A[i])reached.add(j);
check(reached.size===600,"dual connectivity");
const p=["0","352000","533600","-5847200","-4923950","35559565","8748706","-95568151","13026278","123236107","-42288936","-84506859","39276584","34063881","-19016876","-8479061","5571970","1296719","-1044846","-109901","126702","2537","-9644","399","420","-37","-8","1"].map(BigInt);
for(let s=0;s<A.length;s++){
 let x=A.map(()=>0n);
 for(let k=p.length-1;k>=0;k--){
  x=A.map(N=>x[N[0]]+x[N[1]]+x[N[2]]+x[N[3]]);
  x[s]+=p[k];
 }
 check(x.every(v=>v===0n),"annihilator column "+s);
}
const div=Array(p.length-1).fill(0n);
for(let j=div.length-1;j>=0;j--)div[j]=p[j+1]+4n*(div[j+1]??0n);
check(p[0]+4n*div[0]===0n,"root 4");
function bin(n,k){let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v;}
for(let k=0;k<div.length;k++){
 let t=0n;for(let j=k;j<div.length;j++)t+=div[j]*bin(j,k)*3855n**BigInt(j-k)*1000n**BigInt(div.length-1-j);
 check(t>0n,"Taylor coefficient "+k);
}
// Quaternion conjugation is just a compact way to specify the chip certificate.
const idx=new Map(V.map((x,i)=>[x.flat().join(),i]));
const mul=([a,b],[c,d])=>[a*c+b*d,a*d+b*c+b*d];
const fm=[[[0,0,1],[1,1,-1],[2,2,-1],[3,3,-1]],[[0,1,1],[1,0,1],[2,3,1],[3,2,-1]],[[0,2,1],[2,0,1],[3,1,1],[1,3,-1]],[[0,3,1],[3,0,1],[1,2,1],[2,1,-1]]];
function quat(p,q){return fm.map(row=>row.reduce(([x,y],[i,j,s])=>{const [u,v]=mul(p[i],q[j]);return [x+s*u,y+s*v];},[0,0])).map(z=>z.map(v=>v/2));}
const C=V.map(u=>V.map(v=>idx.get(quat(quat(u,v),u.map(([a,b],i)=>i?[-a,-b]:[a,b])).flat().join())));
const reps=[0,20,40,41,42,43,44,56,58,170,171,179,190,191,199];
const weights=[20,20,20,20,60,60,60,60,60,30,60,20,30,60,20], chips=[6,3,0,0,0,0,0,0,0,0,0,0,0,0,0];
const firing=[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[15,6,0,1,0,2,1,0,3,7,5,9,2,1,3],[14,6,0,0,0,1,0,0,2,6,4,8,2,1,3],[15,6,0,1,0,2,1,0,3,7,5,9,2,1,3],[13,6,0,0,0,0,0,0,1,5,3,7,2,1,3],[14,6,0,0,0,1,0,0,2,6,4,8,2,1,3],[6,6,0,0,0,0,0,0,0,2,1,3,2,1,3],[6,6,0,0,0,0,0,0,0,2,1,3,2,1,3],[4,4,0,0,0,0,0,0,0,0,0,1,0,0,1],[5,5,0,0,0,0,0,0,0,1,0,2,1,0,2],[1,1,0,0,0,0,0,0,0,0,0,0,0,0,0],[4,4,0,0,0,0,0,0,0,0,0,1,0,0,1],[5,5,0,0,0,0,0,0,0,1,0,2,1,0,2],[1,1,0,0,0,0,0,0,0,0,0,0,0,0,0]];
const oc=new Int16Array(A.length).fill(-1);
for(let i=0;i<reps.length;i++){
 const O=new Set(C.map(p=>I.get(T[reps[i]].map(j=>p[j]).sort((a,b)=>a-b).join())));
 check(O.size===weights[i],"class size");
 for(const v of O){check(Number.isInteger(v)&&oc[v]===-1,"classes partition");oc[v]=i;}
}
check(oc.every(x=>x>=0),"all labeled");
const degree=oc.reduce((s,i)=>s+chips[i],0);check(degree===180,"degree");
for(let t=0;t<A.length;t++){
 const f=firing[oc[t]];
 for(let v=0;v<A.length;v++){
  const i=oc[v], l=A[v].reduce((s,j)=>s+f[i]-f[oc[j]],0);
  check(chips[i]-l-Number(v===t)>=0,"firing fails");
 }
}
let active=0, inactive=0;
for(let i=0;i<A.length;i++)for(const j of A[i])if(i<j){
 if(firing.some(f=>f[oc[i]]!==f[oc[j]]))active++;else inactive++;
}
check(active===720&&inactive===480,"metric edge count");
check(29*146*(600-146)>16*200*600,"egg-cut spectral bound");
check(29*(600-145)*(600-16)>64*200*600,"hitting spectral bound");
console.log({active,inactive,vertices:A.length,laplacianGapAtLeast:"29/200",degree,inequalities:A.length**2});
