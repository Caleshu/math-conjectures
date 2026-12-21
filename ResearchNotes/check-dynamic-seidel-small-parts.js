// Exact symbolic, modulus-independent branch enumeration for 4 and 5 parts.
// No residue values or moduli are enumerated. BigInt row operations preserve
// the integer span of the equality rows, so forced disequalities are sound.
// Run: node check-dynamic-seidel-small-parts.js
"use strict";

function basis(rows,d){
let a=rows.map(r=>r.slice()),p=0;
for(let j=0;j<d;j++){
let i=a.findIndex((r,i)=>i>=p&&r[j]!==0n);if(i<0)continue;
[a[p],a[i]]=[a[i],a[p]];
for(i=p+1;i<a.length;i++){
while(a[i][j]!==0n){let q=a[p][j]/a[i][j];a[p]=a[p].map((x,col)=>x-q*a[i][col]);[a[p],a[i]]=[a[i],a[p]];}
}
if(a[p][j]<0n)a[p]=a[p].map(x=>-x);p++;
}
return a.slice(0,p)
}
function member(row,b){let w=row.slice();for(const r of b){let j=r.findIndex(x=>x!==0n);if(w[j]%r[j]!==0n)return false;let q=w[j]/r[j];w=w.map((x,i)=>x-q*r[i])}return w.every(x=>x===0n)}
function classify(c){const k=c.length,d=k+1,all=(1<<k)-1,canon=s=>s&1?s^all:s;
const row=(s,i)=>Array.from({length:d},(_,j)=>BigInt(j===k?-1:((s>>j)&1?c[j]:0)-(i===j?1:0)))
let allDiff=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)allDiff.push(Array.from({length:d},(_,l)=>BigInt(l===i?1:l===j?-1:0)));
let pCount={},nodes=0,pruned=0,bad=[],maxdepth=0;
function dfs(s,path,b,nz){
nodes++;maxdepth=Math.max(maxdepth,path.length);let ix=path.indexOf(s);
if(ix>=0){let p=path.length-ix;pCount[p]=(pCount[p]??0)+1;if(p!==1&&p!==2&&p!==4)bad.push({path,s,b,nz});return}
let A=[],B=[];for(let i=0;i<k;i++)((s>>i)&1?A:B).push(i)
for(const i of [-1,...A])for(const j of [-1,...B]){
let rows=b.slice(),no=nz.slice();for(const x of A){let w=row(s,x);(x===i?rows:no).push(w)}for(const x of B){let w=row(all^s,x);(x===j?rows:no).push(w)}
let nb=basis(rows,d);if(no.some(r=>member(r,nb))){pruned++;continue}
let sn=canon(s^(i===-1?0:1<<i)^(j===-1?0:1<<j));dfs(sn,[...path,s],nb,no)
}
}
dfs(0,[],[],allDiff);return {c,nodes,pruned,pCount,maxdepth,badCount:bad.length}
}

for (const c of [[4],[3,1],[2,2],[2,1,1],[1,1,1,1],[5],[4,1],[3,2],[3,1,1],[2,2,1],[2,1,1,1],[1,1,1,1,1]]) {
 const result=classify(c);
 const ell=c.reduce((a,b)=>a+b,0);
 if (result.badCount || Object.keys(result.pCount).some(p=>!(ell===4?[1,2]:[1,2,4]).includes(Number(p)))) throw Error("Unexpected possible period");
 console.log(JSON.stringify(result));
}
