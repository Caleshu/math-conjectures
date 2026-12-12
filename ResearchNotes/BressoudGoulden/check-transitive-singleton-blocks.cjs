'use strict';
const assert = require('node:assert/strict');
const limit = 49;
// Multiplication by 1 + q^step + ... + q^((w-1)*step).
function spread(f,w,step=1) {
  const g=Array(f.length+step*(w-1)).fill(0n);
  const run=Array(step).fill(0n);
  for(let i=0;i<g.length;i++) {
    const j=i%step;
    run[j]+=(f[i]??0n)-(f[i-step*w]??0n);
    g[i]=run[j];
  }
  return g;
}
function add(f,g,s) {
  assert(s+g.length<=f.length);
  for(let i=0;i<g.length;i++) f[s+i]+=g[i];
}
// Independent subset recurrence on individual labeled letters.
function direct(a,b) {
  const r=a+b,n=r+1,full=(1<<n)-1;
  const win=Array(n).fill(0),size=[0],bound=[0],dp=[[1n]];
  for(let i=0;i<r;i++) for(let j=i+1;j<r;j++) win[i]|=1<<j;
  for(let i=0;i<a;i++) win[r]|=1<<i;
  for(let i=a;i<r;i++) win[i]|=1<<r;
  for(let S=1;S<=full;S++) {
    const bit=S&-S,u=31-Math.clz32(bit),R=S^bit,count=u===r?1:2;
    size[S]=size[R]+count;bound[S]=bound[R]+count*size[R];
    dp[S]=Array(bound[S]+1).fill(0n);
    for(let T=S;T;T&=T-1) {
      const x=T&-T,v=31-Math.clz32(x),A=S^x,w=v===r?1:size[S]-1;
      const start=size[A&win[v]];
      // Direct loop rather than sliding sums.
      for(let j=0;j<dp[A].length;j++) for(let k=0;k<w;k++) dp[S][start+j+k]+=dp[A][j];
    }
  }
  return dp[full];
}
const ord=[[1n]], mass=[1n];
for(let r=1;r<=limit;r++) {
  ord.push(spread(spread(ord[r-1],2*r-1),r,2));
  mass.push(mass[r-1]*BigInt(r)*BigInt(2*r+1));
}
let prev=[[1n]], tested=0, cyclic=0, centered=0;
for(let r=1;r<=limit;r++) {
  const current=[];
  for(let a=0;a<=r;a++) {
    const b=r-a, f=Array(2*r*r+1).fill(0n);
    if(a) add(f,spread(spread(prev[a-1],a,2),2*r),2*b);
    if(b) add(f,spread(spread(prev[a],b,2),2*r),1);
    add(f,ord[r],2*a);
    let down=false, sum=0n, peak=0n;
    for(let k=0;k<f.length;k++) {
      const c=f[k];
      assert(c>=0n);
      if(k && c<f[k-1]) down=true;
      if(k && c>f[k-1]) assert(!down,`dip a=${a} b=${b} k=${k}`);
      sum+=c;
      if(c>peak) peak=c;
    }
    assert.equal(sum,mass[r]);
    if(f[r*r]===peak) centered++;
    if(r<=8) assert.deepEqual(f,direct(a,b));
    if(a&&b) cyclic++;
    current.push(f);
    tested++;
  }
  prev=current;
}
console.log(JSON.stringify({limit,tested,cyclic,modeAtMean:centered,dips:0}));
