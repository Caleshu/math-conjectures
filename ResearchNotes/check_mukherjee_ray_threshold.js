// Run: node check_mukherjee_ray_threshold.js
// Output: [leaves, cutoff, upperCandidates, lowerProfiles, winningGroups, stemOrder, longLegs].

const cache=new Map();
function mul(a,b){let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
function factor(a,l,t){let key=[a,l,t].join(',');if(cache.has(key))return cache.get(key);let legs=Array.from({length:a},(_,i)=>Array(t+(i<l?1:0)).fill(1));
let p=legs.reduce(mul,[1]), f=[0,...p];
for(let j=0;j<a;j++){let g=legs.filter((_,i)=>i!==j).reduce(mul,[1]);g.forEach((x,i)=>f[i]+=x)}
cache.set(key,f);return f}
function* parts(p,m=2){if(p===0){yield [];return}
for(let i=m;i<=p;i++)for(const t of parts(p-i,i))yield [i,...t]}
function* fullParts(p){for(let i=0;i<=p-4;i++)for(const t of parts(p-i))if(t.length>=2)yield Array(i).fill(1).concat(t);yield [p]}
function* polys(n,p, compact=false){
for(let g of fullParts(p)){let s=g.length;for(let k=s;k<=n-p;k++){if((s===1||compact)&&k!==s)break;let t=Math.floor((n-k)/p),q=(n-k)%p;
function* choices(i,left,b){if(i===s){if(!left)yield b;return}let min=i&&g[i]===g[i-1]?b[i-1]:0;for(let l=min;l<=Math.min(g[i],left);l++)yield*choices(i+1,left-l,b.concat(l))}
for(let b of choices(0,q,[])){let z=g.map((a,i)=>factor(a,b[i],t)).reduce(mul,[1]);yield {z:Array(k-s).fill(0).concat(z),g,k,b};}
}}}
function run(){for(let p=6;p<=20;p++){
 let N=p+3+Math.floor(p/3);let low=[...polys(N-1,p)], best=[];
 for(let x of low)x.z.forEach((v,i)=>best[i]=Math.max(best[i]??0,v));
 let win=low.find(x=>x.z.every((v,i)=>v===best[i]));
 if(!win)throw Error("lower "+p);
 let checked=0;
 for(let n=N;n<=2*p-2;n++){
  let rows=[...polys(n,p,true)], mx=Math.max(...rows.map(x=>x.z[0])), candidates=rows.filter(x=>x.z[0]===mx),env=[];
  for(let x of rows)x.z.forEach((v,i)=>env[i]=Math.max(v,env[i]??0));
  for(let x of candidates){if(!x.z.some((v,i)=>v<env[i]))throw Error("upper "+p+" "+n);checked++}
 }
 console.log([p,N,checked,low.length,win.g,win.k,win.b]);
}}
run();

const expectedAdditional = [9077,11238,13797,28658,35245,43044,87745,107349,130474,261553,318440,385533];
for(let p=21;p<=32;p++){
 const q=Math.floor(p/3),r=p%3,n=p+q+2;
 const g=r===0?Array(q).fill(3):r===1?[...Array(q-1).fill(3),4]:[2,...Array(q).fill(3)];
 const b=r===0?[...Array(q-2).fill(0),1,1]:r===1?[...Array(q-1).fill(0),2]:[...Array(q).fill(0),1];
 const w=g.map((k,i)=>factor(k,b[i],1)).reduce(mul,[1]);
 let compared=0;
 for(const o of polys(n,p,true)){
  compared++;
  if(o.z.some((v,i)=>!Number.isSafeInteger(v)||v>w[i]))throw Error("boundary comparison failed: "+p);
 }
 if(compared!==expectedAdditional[p-21]||w.some(v=>!Number.isSafeInteger(v)))throw Error("boundary profile count or arithmetic: "+p);
 console.log({leaves:p,cutoff:n+1,compared});
}
