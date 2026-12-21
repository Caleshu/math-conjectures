// Verify the integer certificate in VoloshinDoublingCounterexamples.md.
// The matching-detachment lemma in the paper supplies every required factorization.
const assert = require('node:assert/strict');
const a = [8,16,32,64,128,256].map(BigInt);
const b = [13,18,32,65,129,255].map(BigInt);
const M = [[0,78,0,13,13,0],[156,0,96,18,18,0],[416,480,0,96,32,0],[832,1152,1984,0,192,0],[1664,2304,4096,8193,0,255],[3315,4590,8160,16575,32640,0]].map(r=>r.map(BigInt));
const sum = r=>r.reduce((x,y)=>x+y,0n);
assert.equal(sum(b),512n);
for(let i=0;i<6;i++){
  assert.equal(M[i][i],0n);
  assert.equal(sum(M[i]),a[i]*b[i]);
  for(let j=0;j<6;j++) if(i!==j){
    assert(M[i][j]>=0n && M[i][j]<=a[i]*b[j]);
    assert.equal(M[i][j]+M[j][i],b[i]*b[j]);
  }
}
for(let h=11n;h<=30n;h++){
  const t=2n**(h-10n), N=512n*t;
  assert.equal(N,2n**(h-1n));
  assert.equal(N-1n-t*sum(a),8n*t-1n);
  assert.equal(2n*N-1n,2n**h-1n);
  const w=b.map(x=>t*x);
  const old=a.map(x=>t*x);
  assert.equal(sum(w),N);
  for(let i=0;i<6;i++){
    assert.equal(w[i]%2n,0n);
    assert.equal(t*t*sum(M[i])/2n,old[i]*w[i]/2n);
    for(let j=0;j<6;j++) if(i!==j){
      assert.equal(t*t*(M[i][j]+M[j][i]),w[i]*w[j]);
      assert((t*t*M[i][j]/2n+old[i]-1n)/old[i]<=w[j]/2n);
    }
  }
}
console.log('All 30 directed allocation bounds, 15 pair sums, 6 row sums, and 20 scaled certificates verified.');