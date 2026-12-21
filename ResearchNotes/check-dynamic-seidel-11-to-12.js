// Exact symbolic, modulus-independent branch enumeration for 11 and 12 parts (extension of Caleshu's certificate).
// No residue values or moduli are enumerated. BigInt row operations preserve
// the integer span of the equality rows, so forced disequalities are sound.
// Run: node check-dynamic-seidel-11-to-12.js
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
let pCount={},nodes=0,pruned=0,maxdepth=0;
function dfs(s,path,b,nz){
nodes++;maxdepth=Math.max(maxdepth,path.length);let ix=path.indexOf(s);
if(ix>=0){let p=path.length-ix;pCount[p]=(pCount[p]??0)+1;return}
let A=[],B=[];for(let i=0;i<k;i++)((s>>i)&1?A:B).push(i)
for(const i of [-1,...A])for(const j of [-1,...B]){
let rows=b.slice(),no=nz.slice();for(const x of A){let w=row(s,x);(x===i?rows:no).push(w)}for(const x of B){let w=row(all^s,x);(x===j?rows:no).push(w)}
let nb=basis(rows,d);if(no.some(r=>member(r,nb))){pruned++;continue}
let sn=canon(s^(i===-1?0:1<<i)^(j===-1?0:1<<j));dfs(sn,[...path,s],nb,no)
}
}
dfs(0,[],[],allDiff);return {c,nodes,pruned,pCount,maxdepth}
}


function* partitions(n,b=n){if(n===0){yield [];return;}for(let j=Math.min(n,b);j>=1;j--)for(const rest of partitions(n-j,j))yield [j,...rest];}
const expected={
  "11": {
    "partitions": 56,
    "nodes": 160219,
    "pruned": 1284716,
    "periods": {
      "1": 37740,
      "2": 31552,
      "3": 804,
      "4": 9333,
      "5": 4,
      "6": 1783,
      "8": 44
    }
  },
  "12": {
    "partitions": 77,
    "nodes": 478457,
    "pruned": 4429177,
    "periods": {
      "1": 114281,
      "2": 84838,
      "3": 1363,
      "4": 28289,
      "5": 130,
      "6": 7305,
      "8": 575
    }
  }
};
for(let n=11;n<=12;n++){
  const a=[...partitions(n)].map(classify),periods={};
  for(const o of a)for(const [p,v] of Object.entries(o.pCount))periods[p]=(periods[p]??0)+v;
  const actual={partitions:a.length,nodes:a.reduce((s,x)=>s+x.nodes,0),pruned:a.reduce((s,x)=>s+x.pruned,0),periods};
  if(JSON.stringify(actual)!==JSON.stringify(expected[n]))throw Error('Unexpected certificate totals at '+n);
  console.log(n,actual);
}
const witnesses=[
  {
    "l": 11,
    "k": 3,
    "sizes": [
      1,
      1,
      1,
      2,
      3,
      3,
      3,
      3,
      3,
      3,
      3
    ],
    "m": 5,
    "r": 0,
    "mu": 0
  },
  {
    "l": 11,
    "k": 4,
    "sizes": [
      4,
      4,
      4,
      1,
      1,
      3,
      3,
      3,
      3,
      3,
      3
    ],
    "m": 4,
    "r": 1,
    "mu": 0
  },
  {
    "l": 11,
    "k": 6,
    "sizes": [
      7,
      1,
      1,
      1,
      1,
      2,
      2,
      2,
      3,
      3,
      3
    ],
    "m": 7,
    "r": 3,
    "mu": 0
  },
  {
    "l": 11,
    "k": 5,
    "sizes": [
      1,
      1,
      1,
      2,
      2,
      2,
      5,
      5,
      7,
      7,
      4
    ],
    "m": 9,
    "r": 0,
    "mu": 0
  },
  {
    "l": 11,
    "k": 8,
    "sizes": [
      1,
      1,
      1,
      1,
      5,
      5,
      7,
      7,
      9,
      9,
      3
    ],
    "m": 10,
    "r": 0,
    "mu": 0
  },
  {
    "l": 12,
    "k": 3,
    "sizes": [
      1,
      2,
      2,
      3,
      3,
      3,
      3,
      3,
      3,
      3,
      3,
      3
    ],
    "m": 5,
    "r": 0,
    "mu": 0
  },
  {
    "l": 12,
    "k": 4,
    "sizes": [
      4,
      4,
      4,
      4,
      1,
      1,
      3,
      3,
      3,
      3,
      3,
      3
    ],
    "m": 4,
    "r": 1,
    "mu": 0
  },
  {
    "l": 12,
    "k": 6,
    "sizes": [
      7,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      2,
      2,
      3,
      3
    ],
    "m": 7,
    "r": 3,
    "mu": 0
  },
  {
    "l": 12,
    "k": 8,
    "sizes": [
      9,
      1,
      1,
      2,
      2,
      2,
      2,
      3,
      3,
      8,
      8,
      8
    ],
    "m": 9,
    "r": 3,
    "mu": 0
  },
  {
    "l": 12,
    "k": 5,
    "sizes": [
      1,
      1,
      1,
      2,
      2,
      2,
      4,
      4,
      4,
      5,
      7,
      7
    ],
    "m": 9,
    "r": 0,
    "mu": 0
  }
];
for(const w of witnesses){
  const part=w.sizes.flatMap((s,i)=>Array(s).fill(i));
  if(w.sizes.length!==w.l)throw Error('wrong part count');
  let a=part.map(x=>part.map(y=>+(x!==y))), seen=[], degrees=[];
  for(let i=0;i<w.mu+w.k;i++){
    const d=a.map(row=>row.reduce((x,y)=>x+y,0));
    seen.push(JSON.stringify(a));
    degrees.push(d.slice().sort((x,y)=>x-y).join(','));
    a=a.map((row,x)=>row.map((v,y)=>v^((d[x]%w.m===w.r)!==(d[y]%w.m===w.r))));
  }
  if(JSON.stringify(a)!==seen[w.mu]||new Set(seen).size!==seen.length||new Set(degrees).size!==seen.length)throw Error('Witness failed '+JSON.stringify(w));
}
console.log('Verified '+witnesses.length+' witnesses using full adjacency matrices.');
