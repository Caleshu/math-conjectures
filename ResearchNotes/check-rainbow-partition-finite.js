'use strict';
// Run with node check-rainbow-partition-finite.js [--reverse-greedy].
const reverseGreedy=typeof process!=='undefined'&&process.argv.includes('--reverse-greedy');
const choose=(n,r)=>{if(r<0||r>n)return 0n;let b=1n;for(let i=1;i<=r;i++)b=b*BigInt(n+1-i)/BigInt(i);return b};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error('division by zero');if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g]};
const add=([a,b],[c,d])=>F(a*d+b*c,b*d), sub=([a,b],[c,d])=>F(a*d-b*c,b*d);
const mul=([a,b],[c,d])=>F(a*c,b*d), div=([a,b],[c,d])=>F(a*d,b*c);
const gt=([a,b],[c,d])=>a*d>b*c, max=(x,y)=>gt(x,y)?x:y, floor=([a,b])=>a>=0n?a/b:-((-a+b-1n)/b);

const instances=[[16,222],[20,116],[21,111],[22,77],[23,228],[24,68],[25,68],[26,50],[27,130],[28,60],[29,60],[30,35],[31,110]];
function verifyCircular(n,G){
 const k=n>>1,m=n-k,h=m>>1,Z=choose(n,k),budget=BigInt(k*(1000-G))*Z,V=[];
 for(let len=h+1;len<=k;len++)for(let start=0;start<n;start++){
  let mask=0n;for(let x=0;x<len;x++)mask|=1n<<BigInt((start+x)%n);
  V.push({len,start,mask,w:len===k?BigInt(1000-G)*Z:1000n*choose(n,len)});
 }
 const bits=V.map((_,i)=>1n<<BigInt(i)), byMask=new Map(V.map((v,i)=>[v.mask,i])), full=(1n<<BigInt(n))-1n;
 function compatible(a,b){
  const common=a.mask&b.mask;
  if(common===a.mask||common===b.mask)return false;
  if(common===0n&&2*Math.min(a.len,b.len)+Math.max(a.len,b.len)>n)return false;
  return true;
 }
 const adj=V.map((a,i)=>V.reduce((acc,b,j)=>i!==j&&compatible(a,b)?acc|bits[j]:acc,0n));
 let nodes=0;
 function color(P){
  const seq=[],bounds=[];let total=0n;
  while(P){
   let Q=P,max=0n;const group=[];
   for(let rank=0;rank<V.length;rank++){
    const i=reverseGreedy?rank:V.length-1-rank;
    if(Q&bits[i]){P^=bits[i];Q&=~(bits[i]|adj[i]);if(V[i].w>max)max=V[i].w;group.push(i);}
   }
   total+=max;for(const i of group){seq.push(i);bounds.push(total);}
  }
  return [seq,bounds];
 }
 function dfs(P,w,stack){
  nodes++;
  if(w>budget)throw Error('circular bound violated n='+n);
  if(!P)return;
  const [seq,bounds]=color(P);
  for(let j=seq.length-1;j>=0;j--){
   if(w+bounds[j]<=budget)return;
   const i=seq[j];if(!(P&bits[i]))continue;
   let next=P&adj[i]; for(const j of stack)if((V[i].mask&V[j].mask)===0n){const v=byMask.get(full^(V[i].mask|V[j].mask));if(v!==undefined)next&=~bits[v];} dfs(next,w+V[i].w,[...stack,i]);P^=bits[i];
  }
 }
 // By cyclic symmetry a longest present interval can start at 0.
 for(let len=k;len>h;len--){
  const i=V.findIndex(v=>v.len===len&&v.start===0);
  dfs(adj[i]&((1n<<BigInt((len-h)*n))-1n),V[i].w,[i]);
 }
 return nodes;
}
function verifyCharge(n,G){
 const k=n>>1,m=n-k,h=m>>1,B=choose(n-1,k-1),g=F(G,1000),cap=mul(g,F(B)),u=n%2?F(2+3*k,2):F(1);
 let c=0,mm=m;for(let f=2;f<=mm;f++)while(mm%f===0){c+=f<=3?1:2;mm/=f;}
 // On a nested chain of minimum-size representatives, successive sizes at least double.
 function chain(s){return s===0?0n:choose(n,s)+chain(s>>1);}
 let T=F(chain(h)),P=F(0);
 if(2*h===k){
  const p=add(F(1,2),F(1,choose(k,h)));
  T=add(mul(p,F(chain(h))),mul(sub(F(1),p),F(chain(h-1))));
 }
 for(let s=2;s<=h;s++){
  if(n%2){P=add(P,F(choose(n,s),choose(k+1+s,s)));P=add(P,F(2n*choose(n,s),choose(k+s,s)));}
  else P=add(P,F(choose(n,s),choose(k+s,s)));
 }
 const d0=div(T,cap),d1=div(add(T,mul(F(2),mul(u,P))),cap);
 if(!gt(F(1),d0)||!gt(F(1),d1))throw Error('no contraction n='+n);
 const bound=(v,d)=>floor(div(sub(v,mul(F(c+1),d)),sub(F(1),d)));
 let q=bound(add(F(n),P),d0);
 const trace=[q],mu=q=>div(mul(u,F(q-BigInt(c+1))),cap);
 if(q<=BigInt(c))return {c,trace};
 if(!gt(F(1,2),mu(q)))throw Error('no initial predominance n='+n);
 while(q>BigInt(c)){
  const M=mu(q);
  const palette=gt(F(1,9),M)?c:n%2?2*(k-1):k-1;
  const rare=floor(mul(F(2*(n%2?n-1:n)),M));
  const qnew=bound(F(BigInt(palette)+rare),d1);
  if(qnew>=q)throw Error('stall n='+n+' q='+q);
  q=qnew;trace.push(q);
 }
 return {c,trace};
}
for(const [n,G] of instances){
 const nodes=verifyCircular(n,G),{c,trace}=verifyCharge(n,G);
 console.log([n,G,nodes,c,trace.map(String).join(' -> ')].join(' | '));
}
