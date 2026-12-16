'use strict';
// Run with node. Integer identities are tracked and checked in the input-row basis.
const d=6,N=13,a=Array(d).fill(0),v=Array(d).fill(0),blocks=[];
function gen(i,l,r){if(i===d){if(!l&&r%d===0)blocks.push([v.slice(),-r/d]);return;}for(let k=0;k<=l;k++){v[i]=k;gen(i+1,l-k,r+i*k)}}
gen(0,d,0);
const mod=(x,q)=>((x%q)+q)%q;
function ok(rows,p,q){if(q===1)return true;const A=rows.map(v=>v.map(y=>mod(y,q)));let i=0;for(let j=0;j<d;j++){let k=i;while(k<A.length&&A[k][j]%p===0)k++;if(k===A.length)continue;[A[i],A[k]]=[A[k],A[i]];let z=1;while(z*A[i][j]%q!==1)z++;for(let l=0;l<=d;l++)A[i][l]=A[i][l]*z%q;for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){const z=A[k][j];for(let l=0;l<=d;l++)A[k][l]=mod(A[k][l]-z*A[i][l],q);}i++;}const B=A.slice(i);return !B.some(r=>r.some(x=>x%p))&&ok(B.map(r=>r.map(x=>x/p)),p,q/p);}
const survivors=[];let total=0;
function profiles(i,l){if(i===d){if(l)return;total++;const T=blocks.filter(([v])=>a.every((x,j)=>v[j]<=x));const split=a.map((x,j)=>T.some(([v])=>0<v[j]&&v[j]<x));const rows=T.map(([v,b])=>[...v.map((x,j)=>split[j]?x:Number(x>0)),b]);if(ok(rows,2,2)&&ok(rows,3,3))survivors.push({a:a.slice(),split,rows});return;}for(let k=0;k<=Math.min(l,6);k++){a[i]=k;profiles(i+1,l-k);}}
profiles(0,N);console.log({total,profiles:survivors.length});
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
function primitive(v){let g=0n;for(const x of v)g=gcd(g,x);return g>1n?v.map(x=>x/g):v;}
function eCert(rows){
 // Each unit-free integer elimination row is tracked in its original integer row basis.
 const m=rows.length,A=rows.map((r,i)=>[...r.map(BigInt),...Array.from({length:m},(_,j)=>i===j?1n:0n)]);
 let n=0;
 for(let j=0;j<=d;j++){
  let k=n;while(k<m&&!A[k][j])k++;if(k===m)continue;
  [A[n],A[k]]=[A[k],A[n]];
  for(k=0;k<m;k++)if(k!==n&&A[k][j]){let x=A[n][j],y=A[k][j];A[k]=primitive(A[k].map((v,l)=>x*v-y*A[n][l]));}
  n++;
 }
 const r=A.find(r=>r[0]&&r.slice(1,d+1).every(x=>x===0n));
 if(!r)return null;
 const check=Array(d+1).fill(0n);for(let i=0;i<rows.length;i++)for(let j=0;j<=d;j++)check[j]+=BigInt(rows[i][j])*r[d+1+i];
 if(check.some((x,j)=>x!==r[j]))throw Error('bad identity');
 return r[0]<0n?-r[0]:r[0];
}
let un=0,ms=new Map(),bad2=0,bad3=0;
for(const {a,split,rows} of survivors){
 if(!split[0])throw Error('zero not split');
 const c=eCert(rows);
 if(c!==6n)throw Error('Missing exact 6*y0=0 certificate');
 else ms.set(String(c),1+(ms.get(String(c))??0));
 for(const p of [2,3]){
   let solvable=false;
   for(let h=1;h<p;h++){const e=Array(d+1).fill(0);e[0]=p;e[d]=p*h;if(ok([...rows,e],p,p*p))solvable=true;}
   if(solvable){if(p===2)bad2++;else bad3++;}
 }
}
console.log({un,ms:[...ms],bad2,bad3});
