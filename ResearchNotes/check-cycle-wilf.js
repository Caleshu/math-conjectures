#!/usr/bin/env node
'use strict';
const assert = require('node:assert/strict');
const P = [0, 2, 3, 5, 1, 4], Q = [0, 2, 5, 1, 3, 4];
const all = n => Array.from({length:n},(_,i)=>i);
function* perm(a,i=0) {
  if(i===a.length){yield a;return;}
  for(let j=i;j<a.length;++j){
    [a[i],a[j]]=[a[j],a[i]]; yield* perm(a,i+1); [a[i],a[j]]=[a[j],a[i]];
  }
}
function* choose(n,k,s=0,a=[]) {
  if(k===0){yield a.slice();return;}
  for(let i=s;i<=n-k;i++){a.push(i);yield* choose(n,k-1,i+1,a);a.pop();}
}
function restricted(p,S) {
  const r = new Map(S.map((v,i)=>[v,i]));
  return S.map(v=>{let y=p[v]; while(!r.has(y)) y=p[y]; return r.get(y);});
}
function complement(p) {const n=p.length;return p.map((_,i)=>n-1-p[n-1-i]);}
function inverse(p) {return p.map((_,i)=>p.indexOf(i));}
function reflect(p) {
  const n=p.length, seen=new Set(), out=Array(n);
  for(let i=0;i<n;i++) if(!seen.has(i)){
    const B=[];let j=i;do{B.push(j);seen.add(j);j=p[j];}while(j!==i);
    const s=new Set(B), m=all(n).find(v=>!s.has(v))??Infinity;
    const t=B.filter(v=>v>m).sort((a,b)=>a-b);
    const r=new Map(t.map((v,k)=>[v,t[t.length-1-k]]));
    for(const v of B) out[r.get(v)??v]=r.get(p[v])??p[v];
  }
  return out;
}
const eq=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
assert([P,inverse(P),complement(P),inverse(complement(P))].every(p=>!eq(p,Q)));
for(let n=0;n<=8;n++){
  const subsets=[...choose(n,6)];let a=0,b=0;
  const contains=(p,q)=>subsets.some(s=>eq(restricted(p,s),q));
  for(const p of perm(all(n))){
    const f=reflect(p);
    assert(eq(reflect(f),p));
    const x=contains(p,P), y=contains(p,Q);
    assert.equal(x,contains(f,Q));
    a+=!x; b+=!y;
  }
  assert.equal(a,b); console.log(n,a,b);
}
