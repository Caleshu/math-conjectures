'use strict';
const assert = require('node:assert/strict');
const V = Array.from({length:128}, (_,i)=>i);
const w = V.map(v=>v.toString(2).replaceAll('0','').length);
const N = V.map(v=>Array.from({length:7},(_,i)=>v^(1<<i)));
const inside = new Uint8Array(128);
for (const v of V) inside[v] = +(w[v]<2);
const base = () => V.map(v=>inside[v]?0:N[v].filter(u=>inside[u]).length);

function burn(D,q) {
  const b = new Uint8Array(128), p = new Uint8Array(128), Q = new Uint8Array(128);
  b[q]=1; Q[0]=q;
  let z=1;
  for (let i=0;i<z;i++) for (const u of N[Q[i]]) {
    if (!b[u] && ++p[u]>D[u]) {b[u]=1; Q[z++]=u;}
  }
  return z===128 ? null : b;
}
function reduce(D,q) {
  const A=D.slice();
  let firings=0;
  while (!A[q]) {
    const b=burn(A,q);
    if (!b) return firings;
    for (const u of V) if (!b[u]) for (const v of N[u]) if (b[v]) {A[u]--; A[v]++;}
    firings++;
  }
  return null;
}
const sinks=[127,...V.slice(0,-1)];
const rankZero=D=>sinks.some(q=>!D[q] && reduce(D,q)!==null);
const remaining=V.filter(v=>w[v]>=2), counts={},tests={};
let alt=0;
function visit(r,at,a,e) {
  const boundary=42+7*r-4*a-2*e;
  if (r>=2 && (boundary===53||boundary===54)) {
    const key=[r,a,e].join(',');
    counts[key]=(counts[key]??0)+1;
    const D=base();
    assert.equal(D.reduce((x,y)=>x+y,0),boundary);
    for(let v=-1;v<(boundary===53?128:0);v++){
      if(v>=0)D[v]++;
      tests[key]=(tests[key]??0)+1;
      if(D[127]||burn(D,127)){
        assert(sinks.slice(1).some(q=>!D[q]&&!burn(D,q)), 'no full burn');
        alt++;
      }
      if(v>=0)D[v]--;
    }
  }
  if(r===4)return;
  for(let i=at;i<remaining.length;i++){
    const v=remaining[i], m=N[v].filter(u=>inside[u]&&w[u]>=2).length;
    inside[v]=1; visit(r+1,i+1,a+(w[v]===2),e+m); inside[v]=0;
  }
}
visit(0,0,0,0);
assert.deepEqual(counts,{'4,4,0':5985,'4,3,2':1890,'3,2,1':1890,'2,0,1':294});
assert.deepEqual(tests,{'4,4,0':5985,'4,3,2':1890,'3,2,1':243810,'2,0,1':294});
assert.equal(alt,1939);
console.log({counts,tests,alternateSinks:alt});
const heavy=[];
for (const T of [[3,5],[3,12],[3,7]]) {
  for (const v of T) inside[v]=1;
  const B=base(), k=54-B.reduce((x,y)=>x+y,0);
  for (const v of T) inside[v]=0;
  let tested=0;
  for (const v of V) {
    const remaining=k-(7-B[v]);
    if (remaining<0)continue;
    const D=B.slice(); D[v]=7;
    function add(n,at) {
      if (!n) {assert(rankZero(D),'heavy divisor has no zero witness'); tested++; return;}
      for (let i=at;i<128;i++) {D[i]++;add(n-1,i);D[i]--;}
    }
    add(remaining,0);
  }
  heavy.push(tested);
}
assert.deepEqual(heavy,[2568,2442,2]);
inside[3]=1;
const D=base();
D[5]=D[7]=6;
assert.equal(D.reduce((x,y)=>x+y,0),54);
assert.equal(reduce(D,127),1);
console.log({heavy,adjacentPileFirings:1});
