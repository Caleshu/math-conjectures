"use strict";
const assert=require("node:assert/strict");
const N=1000000, coins=[];
for(let a=2;a**4-1<=N;a++)coins.push(a**4-1);
const dp=new Int32Array(N+1).fill(N+1);
dp[0]=0;
for(let n=1;n<=N;n++)for(const c of coins){if(c>n)break;dp[n]=Math.min(dp[n],1+dp[n-c]);}
const apery=Array(15).fill(Infinity);
for(let b=0;b<3;b++)for(let c=0;c<5;c++){const w=80*b+624*c;apery[w%15]=Math.min(apery[w%15],w);}
assert.equal(Math.max(...apery)-15,2641);
const rows=[];
for(let k=16;k<=21;k++){
 let count=0,last=0;
 for(let n=1;n<=N;n++){assert.equal(dp[n]<=N,n>=apery[n%15]);if(n>=apery[n%15]&&dp[n]>k){count++;last=n;}}
 rows.push([k,count,last]);
}
assert.deepEqual(rows,[[16,1676,40801],[17,760,31441],[18,267,22081],[19,61,13456],[20,10,4816],[21,0,0]]);
// Independent method: bit j records whether the offset has a representation
// using exactly j positive-fourth-power increments (zero increment is allowed).
const mask=(1n<<BigInt(N+1))-1n;
let reach=1n;
for(let k=1;k<=17;k++){
  let next=reach;
  for(const c of coins)next|=(reach<<BigInt(c));
  reach=next&mask;
  if(k>=16){
    const bits=reach.toString(2);
    let count=0,last=0;
    for(let n=1;n<=N;n++){const yes=bits[bits.length-1-n]==="1";if(n>=apery[n%15]&&!yes){count++;last=n;}}
    assert.deepEqual([k,count,last],rows[k-16]);
  }
}
console.log(rows);
