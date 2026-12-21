"use strict";
// Exact arithmetic replay of the recurrence and Eq. (53) of Lv–Zhou.
// Run: node check-aldous-transition.js
const assert = require("node:assert/strict");
const q = c => c*c*c - 6n*c*c + 8n*c - 1n;
function boundary(n, t, f) {
  const N = n*(n-5n), r = N-2n*f;
  let X = 2n*f + q(t) - (t-1n)*r;
  let Y = t*(r-t*t+5n*t-5n);
  if (X <= 0n || Y <= 0n) return null;
  let w = "";
  for (let j=t+1n; j<=n-2n; ++j) {
    const P=N-j*j+3n*j-1n, R=j*X, L=j*(X+Y)-P;
    assert(P>0n && L>P && R!==P && R!==L);
    if (R<P) {X=R; Y=P-R; w+="0";}
    else if (R>L) {X=R-L; Y=P-X; w+="1";}
    else return {n,t,w,j};
  }
  throw Error("No split");
}
function replay({n,t,w,j}) {
  const N=n*(n-5n), D=[1n,0n]; // D[k]=k D[k-1]+(-1)^k
  for(let k=2n;k<=n;++k) D.push(k*D[Number(k-1n)]+(k%2n?-1n:1n));
  const W=[0n]; let binom=1n;
  for(let c=1n;c<=n-2n;++c) {
    binom=binom*(n-c+1n)/c;
    const k=n-c;
    W.push(binom*((N*(c-1n)-q(c))*D[Number(k)]
      -(k%2n?-1n:1n)*(k-1n)*(5n*c-2n*n-1n)));
  }
  let s=W[1]+W[Number(t)];
  for(let i=0;i<w.length;++i) if(w[i]==="1") s+=W[Number(t)+1+i];
  let tail=0n;
  for(let c=n-2n;c>=t;--c) {
    assert(W[Number(c)]>tail);
    if(c>j) tail+=W[Number(c)];
    else if(c===j) assert(s+tail<0n && s+W[Number(c)]>0n);
    if(c<=j) tail+=W[Number(c)];
  }
}
let t=3n,f=2n, tested=0, prefixCases=0;
for(let n=6n;n<=10000n;++n) {
  const N=n*(n-5n);
  while(2n*f*t<=N) {f*=t; ++t;}
  const z=boundary(n,t,f);
  if(!z) continue;
  ++prefixCases;
  if(n>=19n && n<=1000n) {replay(z); ++tested;}
  if(n===900n) {assert(z.t===10n && z.w==="0" && z.j===12n);}
}
assert(prefixCases===602 && tested===73);
console.log("602 exceptional prefix recurrences; 73 exact eigenvalue-weight replays; all passed.");
