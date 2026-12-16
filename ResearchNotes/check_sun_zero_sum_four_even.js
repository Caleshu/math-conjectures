// Replay for exactly four even entries, Sun Conjecture 1.1(i).
// Node.js, no dependencies. Includes all remaining small moduli.
"use strict";
{
let count=0;
for(let r=0;r<8;r++){let a=[2,2,2,2,1+2*(r&1),1+2*(r>>1&1),1+2*(r>>2&1)],L=[];
for(let s=0;s<128;s++){let k=0,v=0;for(let i=0;i<7;i++)if(s>>i&1){k++;v+=a[i]}if((k===4||k===5)&&v%4===0)L.push([s,v]);}
for(let x=0;x<16384;x++){if(!L.some(([s,t])=>{for(let i=0;i<7;i++)if(s>>i&1)t+=4*(x>>(2*i)&3);return t%16!==0}))throw Error("bad lift mod 16");count++;}}
console.log({m:2,lifts:count});
}

for(const m of [5,6,7,8]){
 const n=2*m,L=4*m-5;let totals=0,residual=0,tested=0;
 const a=Array(m).fill(0);
 const mod=(z,q)=>((z%q)+q)%q;
 const inv=(a,q)=>{for(let x=1;x<q;x++)if(a*x%q===1)return x;return 0};
 function solvable(rows,p,q,cols){
  if(q===1)return true;
  const A=rows.map(r=>r.map(x=>mod(x,q)));
  let i=0;
  for(let j=0;j<cols;j++){
   let k=i;while(k<A.length&&!inv(A[k][j],q))k++;
   if(k===A.length)continue;
   [A[i],A[k]]=[A[k],A[i]];let u=inv(A[i][j],q);
   for(let l=0;l<=cols;l++)A[i][l]=A[i][l]*u%q;
   for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){let t=A[k][j];for(let l=0;l<=cols;l++)A[k][l]=mod(A[k][l]-t*A[i][l],q);}
   i++;
  }
  const rem=A.slice(i);
  if(rem.some(r=>r.some(x=>x%p)))return false;
  return solvable(rem.map(r=>r.map(x=>x/p)),p,q/p,cols);
 }
 function oddvec(i,w,left,c,out){if(i===a.length){if(left===0)out.push([c.slice(),w]);return;}for(let k=0;k<=Math.min(a[i],left);k++){c[i]=k;oddvec(i+1,w+k*(2*i+1),left-k,c,out);}}
 function check(a){
  totals++;
  if(Math.max(...a)>=n)return;
  const total=a.reduce((u,k,r)=>u+k*r,0)%m;
  function hit(r,left,s){if(left===0)return s%m===total;if(r>=m)return false;
  for(let i=0;i<=Math.min(left,a[r]);i++)if(hit(r+1,left-i,s+r*i))return true;return false;}
  if(hit(0,m-5,0))return;
  function half(r,left,s){if(left===0)return s%m===0;if(r>=m)return false;
  for(let i=0;i<=Math.max(0,Math.min(left,(a[r]-1)>>1));i++)if(half(r+1,left-i,s+r*i))return true;return false;}
  if(half(0,m,0))return;
  const rowsL=Object.fromEntries([n,n-2,n-4].map(L=>{
   const vals=[];oddvec(0,0,L,[],vals);
   const buckets=Array.from({length:n},()=>[]);
   for(const [c,v] of vals)buckets[v%n].push([c,v]);
   return [L,buckets];
  }));
  const odd0=rowsL[n][0];
  const split0=a.map((x,j)=>odd0.some(([c])=>c[j]>0&&c[j]<x));
  const oddMatrix=odd0.map(([c,v])=>[...c.map((x,j)=>split0[j]?x:Number(x>0)),-v/n]);
  const factors=({5:[[2,2],[5,5]],6:[[2,4],[3,3]],7:[[2,2],[7,7]],8:[[2,16]]}[m]);
  if(!factors.every(([p,q])=>solvable(oddMatrix,p,q,m)))return;
  residual++;
  for(let e=2;e<n;e+=2)for(let f=e;f<n;f+=2)for(let g=f;g<n;g+=2)for(let h=g;h<n;h+=2){
   let rows=[];const b=[e,f,g,h];
   for(let s=0;s<16;s++){
    const eq=[s&1,(s>>1)&1,(s>>2)&1,(s>>3)&1];
    const k=eq.reduce((u,v)=>u+v,0);
    const ev=b[0]*eq[0]+b[1]*eq[1]+b[2]*eq[2]+b[3]*eq[3];
    for(const [c,v] of rowsL[n-2*(k>>1)][mod(-ev,n)])rows.push([c,eq,(v+ev)/n]);
   }
   const split=a.map((x,j)=>rows.some(([c])=>c[j]>0&&c[j]<x));
   rows=rows.map(([c,eq,q])=>[...c.map((k,j)=>split[j]?k:Number(k>0)),...eq,-q]);
   if(factors.every(([p,q])=>solvable(rows,p,q,m+4)))throw Error(JSON.stringify({m,a,b}));
   tested++;
  }
 }
 function gen(i,left){if(i===m-1){a[i]=left;check(a);return;}for(let k=0;k<=left;k++){a[i]=k;gen(i+1,left-k);}}
 gen(0,L);console.log({m,totals,residual,tested});
}
{

const t=4;
let patterns=0;
let checks=0;
function verify(r,s,w){
 patterns++;
 function intervals(m,l){
  const a=[];
  for(let mask=0;mask<(1<<w.length);mask++){
   let h=0,x=0;
   for(let i=0;i<w.length;i++)if(mask>>i&1){h++;x+=w[i];}
   a.push([x+Math.max(0,r-l-h),2*m+x-Math.max(s,l+h)]);
  }
  a.sort((a,b)=>a[0]-b[0]);
  let low=a[0][0],high=a[0][1];
  for(const [lo,hi] of a){if(lo>high+1||hi<lo)throw Error("not an interval");high=Math.max(high,hi);}
  return [low,high];
 }
 function check(m,symbolic){
  const [a,b]=intervals(m,0),[c,d]=intervals(m,2);
  if(!(a<=m&&b>=m))throw Error("missing m");
  if(a<=0||b>=2*m)return; // two eligible representatives of 0
  const Z=[];
  for(let i=1;i<a;i++)Z.push(i);
  for(let i=b-2*m+1;i<0;i++)Z.push(i);
  if(symbolic&&Math.max(Math.abs(a),Math.abs(b-2*m),Math.abs(c),Math.abs(d-2*m),...Z.map(Math.abs))>=25)throw Error("symbolic bound");
  if(!symbolic&&Z.some(z=>Math.floor((b-z)/m)-Math.ceil((a-z)/m)+1>=2))throw Error("Z too large");
  function repeated(q){
   if(symbolic){
    if(Math.abs(q)>=76)throw Error("symbolic q bound");
    return q>=c||q<=d-2*m;
   }
   return Math.floor((d-q)/m)-Math.ceil((c-q)/m)+1>=2;
  }
  function search(k,vs){
   if(vs.length===t)throw Error(JSON.stringify({m,symbolic,r,s,w,vs}));
   for(let i=k;i<Z.length;i++){
    const z=Z[i];if(vs.some(y=>repeated(y+z-1)))continue;
    if(vs.some((y,j)=>vs.slice(0,j).some(x=>repeated(x+y+z-1))))continue;
    search(i,[...vs,z]);
   }
  }
  search(0,[]);
  checks++;
 }
 for(let m=9;m<128;m++)check(m,false);
 check(128,true);
}
for(let j=0;j<t;j++)for(let r=1;r<=t+j;r++){
 const s=t+1+j-r;
 const W=Array.from({length:16},(_,i)=>i-8).filter(i=>(i>=2&&i<s)||(i<0&&i>=2-r));
 function gen(k,w){if(w.length===j){verify(r,s,w);return;}
 for(let i=k;i<W.length;i++)gen(i,[...w,W[i]]);}
 gen(0,[]);
}
console.log({patterns,checks});
}
