"use strict";
const assert=require("node:assert/strict");
const directions=[[1,0],[-1,0],[0,1],[0,-1]];
const key=([x,y])=>x+","+y;
const neighbor=([x,y])=>directions.map(([dx,dy])=>[x+dx,y+dy]);
const binomial=(n,k)=>{
  let result=1;
  for(let i=1;i<=k;i++)result=result*(n-i+1)/i;
  return result;
};
for(const originIsBlack of [true,false]) {
  const sources=directions.map(([x,y])=>originIsBlack?[2*x,2*y]:[x,y]);
  const targets=directions.map(([x,y])=>originIsBlack?[x,y]:[2*x,2*y]);
  const early=new Set(sources.map(key));
  const late=new Set();
  for(let i=0;i<sources.length;i++){
    const targetNeighbors=neighbor(targets[i]).map(key);
    assert.ok(targetNeighbors.includes(key(sources[i])));
    assert.equal(targetNeighbors.filter(p=>early.has(p)).length,1);
    for(const p of targetNeighbors)if(!early.has(p))late.add(p);
  }
  assert.equal(early.size,4);
  assert.equal(late.size,originIsBlack?5:12);
  for(const p of [...early,...late]){
    const [x,y]=p.split(",").map(Number);
    assert.ok(Math.abs(x)+Math.abs(y)<=3);
  }
  if(originIsBlack)assert.ok(late.has("0,0"));
  else assert.deepEqual(new Set(neighbor([0,0]).map(key)),early);
}
assert.equal(binomial(9,4),126);
assert.equal(binomial(16,4),1820);
assert.equal(binomial(16,4)*4**4,465920);

let candidatePairs=0;
for(let L=1;L<=63;L++) {
  const r=L+1, side=32*r;
  const left=Array.from({length:r},(_,i)=>4*r+8*i);
  const right=Array.from({length:r},(_,i)=>20*r+1+8*i);
  const rows=Array.from({length:2*r},(_,i)=>8*r+8*i);
  for(const x of [...left,...right]){
    assert.ok(x>=4*r && side-1-x>=4*r);
  }
  assert.ok(rows[0]>=4*r && side-1-rows.at(-1)>=4*r);
  assert.ok(right[0]-left.at(-1)>L);
  assert.ok(8*r+1>8);
  assert.ok(5*(16*r-1)*(8*r-2)>=512*r*r);
  for(const a of left)for(const b of right){
    for(const segment of [a,b-a-1,side-1-b])assert.equal(segment%2,0);
    candidatePairs++;
  }
}
console.log({certificateMasks:2,cutoffs:63,candidatePairs});
