{
const assert=(b,m)=>{if(!b)throw Error(m)};
const w=Array.from({length:128},(_,i)=>i.toString(2).replace(/0/g,'').length);
const N=w.map((_,i)=>Array.from({length:7},(_,j)=>i^(1<<j)));
const B=w.map(x=>x===2?2:0), P=B.slice();P[3]=0;for(const u of N[3])P[u]++;
function qZero(D,q){
const A=D.slice(); const bu=new Uint8Array(128), count=new Uint8Array(128), qlist=new Uint8Array(128);
for(;;){
if(A[q])return false;
bu.fill(0);count.fill(0);qlist[0]=q;bu[q]=1;let end=1;
for(let i=0;i<end;i++)for(const u of N[qlist[i]])if(!bu[u]&&++count[u]>A[u]){qlist[end++]=u;bu[u]=1;}
if(end===128)return true;
for(let u=0;u<128;u++)if(!bu[u])for(const v of N[u])if(bu[v]){A[u]--;A[v]++;}
}}
function rankZero(D){
for(const q of [127,...w.map((_,i)=>i)])if(D[q]===0&&qZero(D,q))return true;
return false;
}
function tested(base,k){
let count=0;
const test=(s,l)=>{if(l===0){count++;assert(rankZero(base),'found positive rank '+JSON.stringify(base));return;}
for(let i=s;i<128;i++){base[i]++;test(i,l-1);base[i]--;}};
test(0,k);return count;
}

const lists=Array.from({length:6},()=>new Set()), pool=w.map((z,v)=>z>=2?v:-1).filter(v=>v>=0);
const enc=T=>T.slice().sort((a,b)=>a-b).reduce((x,v)=>128*x+v,0);
const decode=(x,k)=>Array.from({length:k},()=>{const v=x%128;x=Math.floor(x/128);return v;}).reverse();
function gen(T,j,a,e){
const r=T.length,b=42+7*r-4*a-2*e;
if(b>=52&&b<=55&&!(r===2&&a===1&&e===0)) lists[r].add(enc(T));
if(r===4)return;
for(let i=j;i<pool.length;i++){const v=pool[i];gen([...T,v],i+1,a+ +(w[v]===2),e+T.filter(u=>N[u].includes(v)).length);}
}gen([],0,0,0);
for(const t of pool.filter(v=>w[v]===3)){
const p=pool.filter(v=>w[v]===2&&(v&t)===v);
for(const u of pool.filter(v=>w[v]===2&&!p.includes(v)))lists[5].add(enc([...p,t,u]));
}
const fact=[];function permutations(P){if(P.length===7){fact.push(w.map((_,v)=>P.reduce((s,b,i)=>s|((v>>i&1)<<b),0)));return;}for(let i=0;i<7;i++)if(!P.includes(i))permutations([...P,i]);}permutations([]);
const bins={};
for(let r=2;r<=5;r++) {
const R=lists[r], count=R.size;
while(R.size){
const T=decode(R.values().next().value,r);
for(const f of fact)R.delete(enc(T.map(v=>f[v])));
const W=new Set(T.concat(w.map((z,v)=>z<=1?v:-1).filter(v=>v>=0)));
const D=w.map((_,v)=>W.has(v)?0:N[v].filter(u=>W.has(u)).length);
const b=D.reduce((a,z)=>a+z);
const k=55-b;
assert(k>=0&&k<=3,'boundary');
bins[b]??={orbits:0,tests:0,examples:[]};
const n=tested(D,k);bins[b].orbits++;bins[b].tests+=n;bins[b].examples.push(T);
}
assert(count===[0,0,294,21315,7910,630][r],'anchored cut count');
console.log({r,count,bins});
}
for(const [b,orbits,tests] of [[52,1,357760],[53,3,24768],[54,17,2176],[55,38,38]]){
  assert(bins[b]?.orbits===orbits&&bins[b]?.tests===tests,'orbit or replay total');
}
let sum=0,min=Infinity;
for(let m=1;m<=64;m++){sum+=w[m-1];if(m>=18)min=Math.min(min,7*m-2*sum);}
assert(min===56,'edge-isoperimetric threshold');
}
