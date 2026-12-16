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
function nonpositive(a,b){ // a+b*sqrt(5) <= 0, exactly
 if(a<=0&&b<=0)return true;
 if(a>=0&&b>=0)return false;
 return a>0?a*a<=5*b*b:5*b*b<=a*a;
}
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
 const [p,q]=dot(V[i],V[j]);
 check(nonpositive(2*p+q-2,q-2),"no distance shorter than the edge length");
}
const a=V.map(x=>V.flatMap((y,j)=>{const [p,q]=dot(x,y);return p===0&&q===2?[j]:[];}));
check(a.every(N=>N.length===12),"regularity");
const reached=new Set([0]);for(const i of reached)for(const j of a[i])reached.add(j);
check(reached.size===n,"connected graph");
const adj=a.map(N=>Uint8Array.from(V,(_,i)=>Number(N.includes(i))));
const H=a.map((N,i)=>a.flatMap((M,j)=>{
 if(i===j)return [];
 const c=N.reduce((s,k)=>s+adj[j][k],0);
 check(adj[i][j]?c===5:(c<=1||c===3),"common neighbors");
 return adj[i][j]||c===3?[j]:[];
}));
check(H.every(N=>N.length===32),"H regularity");
function spectral(A,k,p,q){ // 2nd adjacency eigenvalue <= p/q.
 const M=A.map((row,i)=>A.map((_,j)=>BigInt(n*(p*(i===j)-q*Number(row.includes(j)))+q*k-p)));
 let last=1n;
 for(let i=0;i<n-1;i++){
  const d=M[i][i];check(d>0n,"positive leading minor");
  for(let r=i+1;r<n;r++)for(let c=r;c<n;c++){
   const x=M[r][c]*d-M[r][i]*M[i][c];check(x%last===0n,"Bareiss division");
   M[r][c]=M[c][r]=x/last;
  }last=d;
 }
 check(M[n-1][n-1]===0n,"remaining pivot");
}
spectral(a,12,243,25); // Laplacian gap >= 57/25
spectral(H,32,1971,100);
const b=H.map(N=>N.reduce((s,i)=>s|(1n<<BigInt(i)),0n)), id=new Map(V.map((_,i)=>[1n<<BigInt(i),i]));
function pop(x){let s=0;for(;x;x&=x-1n)s++;return s;}
let omega=0, omegaNodes=0;
function clique(S,k){omegaNodes++;omega=Math.max(k,omega);while(S&&pop(S)+k>omega){const v=S&-S;S^=v;clique(S&b[id.get(v)],k+1);}}
clique((1n<<120n)-1n,0);check(omega===8,"H clique number");
for(let s=11;s<=60;s++){
 // Spectral lower bound on boundary already >52 when this holds.
 if(57*s*(120-s)>52*25*120)continue;
 const q=Math.floor(s/8),r=s%8;
 const turan=(8-r)*q*(q-1)/2+r*q*(q+1)/2;
 const bad=Math.max(turan,Math.ceil(s*(12000*(s-1)-120*1971-1229*s)/24000));
 const dnum=12*s-52;
 // If the cut has <=52 edges, d>=dnum/s. Contradict d(d-3)<=3(s-1)-4*bad/s.
 check(dnum*(dnum-3*s) > 3*(s-1)*s*s-4*bad*s,"intermediate size "+s);
}
const E=Array(14).fill(0);
let maxNeighborhood=0;
for(let root=0;root<n;root++){
 const W=[root,...a[root]], L=W.map(i=>W.reduce((z,j,k)=>z|(adj[i][j]<<k),0));
 const pc=new Uint8Array(8192);for(let i=1;i<8192;i++)pc[i]=pc[i>>1]+(i&1);
 for(let S=0;S<8192;S++){
  const size=pc[S];
  if(S&1){let e=0;for(let p=S;p;p&=p-1)e+=pc[S&L[31-Math.clz32(p&-p)]];E[size]=Math.max(E[size],e/2);}
  if(size<=maxNeighborhood)continue;
  let rem=S,m=0;
  while(rem){
   let pending=rem&-rem,c=0;rem^=pending;
   while(pending){const p=pending&-pending;pending^=p;c++;const add=L[31-Math.clz32(p&-p)]&rem;rem^=add;pending|=add;}
   m=Math.max(m,c);
  }
  if(m<=7)maxNeighborhood=size;
 }
}
check(maxNeighborhood===7,"local hitting assertion");
for(let s=8;s<=10;s++){
 const minEdges=6*s-26, count=Math.ceil(2*minEdges/s)+1;
 for(let j=count;j<=s;j++) {
  const o=s-j;
  check(E[j]+3*o+o*(o-1)/2<minEdges,"small cut assertion");
 }
}
check(V.slice(0,24).every((_,i)=>a[i].every(j=>j>=24)),"independent 24-set");
console.log({omega,omegaNodes,maxNeighborhood,E,edgeCutAtLeast:54,hittingAtLeast:56});
