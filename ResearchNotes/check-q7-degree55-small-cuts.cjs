'use strict';
const assert = require('node:assert/strict');
const w=Array.from({length:128},(_,i)=>i.toString(2).replaceAll('0','').length);
const N=w.map((_,i)=>Array.from({length:7},(_,j)=>i^(1<<j)));
const makeBase=T=>{
  const W=new Set([0,1,2,4,8,16,32,64,...T]);
  return N.map((row,v)=>W.has(v)?0:row.filter(u=>W.has(u)).length);
};
const A=new Int8Array(128), p=new Uint8Array(128), Q=new Uint8Array(128);
function rankZero(D) {
  for(let q=127;q>=0;q--)if(!D[q]){
    A.set(D);
    while(!A[q]){
      p.fill(0);p[q]=128;Q[0]=q;let z=1;
      for(let i=0;i<z;i++)for(const u of N[Q[i]])if(p[u]<128&&++p[u]>A[u]){
        p[u]=128;Q[z++]=u;
      }
      if(z===128)return true;
      for(let v=0;v<128;v++)if(p[v]<128)for(const u of N[v])if(p[u]===128){
        A[v]--;A[u]++;
      }
    }
  }
  return false;
}
const heavy=[];
for(const T of [[3,5],[3,12],[3,7]]){
  const B=makeBase(T), k=55-B.reduce((a,b)=>a+b);
  let tested=0;
  for(let v=0;v<128;v++){
    const d=k-7+B[v];if(d<0)continue;
    const D=B.slice();D[v]=7;
    function go(l,s){
      if(l===0){assert(rankZero(D));tested++;return;}
      for(let u=s;u<128;u++){D[u]++;go(l-1,u);D[u]--;}
    }
    go(d,0);
  }
  heavy.push(tested);
}
assert.deepEqual(heavy,[166244,158243,274]);
const base=makeBase([3]);let onePair=0;
for(const [v,u] of [[1,5],[4,5],[4,12],[12,28],[5,13],[12,13]]){
  const D=base.slice();D[v]=D[u]=6;
  assert.equal(D.reduce((a,b)=>a+b),55);
  assert(rankZero(D));onePair++;
}
for(let v=0;v<128;v++){
  const D=base.slice();D[5]=D[7]=6;D[v]++;
  assert.equal(D.reduce((a,b)=>a+b),55);
  assert(rankZero(D));onePair++;
}
assert.equal(onePair,134);
console.log({heavy,onePair});
