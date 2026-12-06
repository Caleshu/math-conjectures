"use strict";
const assert = require("node:assert/strict");

// Coordinates are in units of 1/3. Direction biases and change costs are in eighths.
const regions = [
  {vertices:[[0,0],[1,0],[1,1],[0,1]], values:()=>[0,0,0]},
  {vertices:[[1,1],[3,1],[3,3],[1,3]], values:([x,y])=>[x+1,y+1,x+y]},
  {vertices:[[1,0],[2,0],[1,1]], values:()=>[0,0,0]},
  {vertices:[[2,0],[3,1],[1,1]], values:()=>[2,2,2]},
  {vertices:[[2,0],[3,0],[3,1]], values:()=>[4,0,4]},
];
for (const {vertices, values} of regions.slice(2)) {
  regions.push({
    vertices: vertices.map(([x,y])=>[y,x]).reverse(),
    values: ([x,y])=>{
      const [u,v,cost]=values([y,x]);
      return [v,u,cost];
    },
  });
}
const edges = new Map();
let twiceArea = 0;
let sixTimesWeightedIntegral = 0;
for (const {vertices, values} of regions) {
  for (let i=0; i<vertices.length; i++) {
    const a=vertices[i], b=vertices[(i+1)%vertices.length];
    const normal=[b[1]-a[1],a[0]-b[0]];
    const flux=(point)=>{
      const [u,v]=values(point);
      return u*normal[0]-v*normal[1];
    };
    const sorted=[a,b].sort((p,q)=>p[0]-q[0] || p[1]-q[1]);
    const key=JSON.stringify(sorted);
    const trace=sorted.map(flux);
    if (!edges.has(key)) edges.set(key, {sorted, traces:[]});
    edges.get(key).traces.push(trace);
  }
  const [p0,...rest]=vertices;
  for (let i=0; i+1<rest.length; i++) {
    const a=rest[i], b=rest[i+1];
    const area=(a[0]-p0[0])*(b[1]-p0[1])-(a[1]-p0[1])*(b[0]-p0[0]);
    assert.ok(area>0);
    twiceArea+=area;
    sixTimesWeightedIntegral+=area*[p0,a,b].reduce((sum,p)=>sum+values(p)[2],0);
  }
  if (vertices.length===4) {
    // (u,-v) is constant on the central square; on the outer square its divergence is 1-1.
    const [x0,y0]=vertices[0];
    const [u0,v0]=values([x0,y0]);
    assert.equal(values([x0+1,y0])[0]-u0,values([x0,y0+1])[1]-v0);
  }
}
for (const {sorted:[a,b], traces} of edges.values()) {
  if (traces.length===2) {
    for (let k=0; k<2; k++) assert.equal(traces[0][k]+traces[1][k],0);
  } else {
    assert.equal(traces.length,1);
    assert.ok(a[0]===b[0] && [0,3].includes(a[0]) ||
              a[1]===b[1] && [0,3].includes(a[1]));
    const expected=a[0]===b[0] ? (a[0]===3 ? 4*(b[1]-a[1]) : 0)
      : (a[1]===3 ? -4*(b[0]-a[0]) : 0);
    for (const entry of traces[0]) assert.equal(entry===0 ? 0 : entry,expected===0 ? 0 : expected);
  }
}
assert.equal(twiceArea,18);
assert.equal(sixTimesWeightedIntegral,144);
assert.equal(sixTimesWeightedIntegral/(6*8*9),1/3);
console.log({regions:regions.length, interfaces:edges.size, minimumChange:1/3});

function verifyPairs() {
  let state=20261206;
  function randomInt(limit) {
    state=(Math.imul(1664525,state)+1013904223)>>>0;
    return Math.floor(state*limit/2**32);
  }
  let cases=0;
  let patterns=0;
  for(let n=4;n<=18;n++) {
    const black=[];
    const whiteId=(a,b)=>a*n+b-1;
    for(let i=1;i<=n;i++) for(let j=0;j<=n;j++) {
      const s=2*i-n-1,t=2*j-n;
      const sx=3*Math.abs(s)>n, ty=3*Math.abs(t)>n;
      const options=[];
      for(const a of [i-1,i]) for(const b of [j,j+1]) if(b>=1 && b<=n) {
        const goodX=(a===i)===(s>0), goodY=(b===j+1)===(t<0);
        options.push({w:whiteId(a,b),goodX,goodY,
          score:Number(sx&&goodX)+Number(ty&&goodY)});
      }
      black.push({s,sx,ty,options,target:options.find(e=>e.goodX&&e.goodY)?.w});
    }
    const size=black.length;
    // Obtain several perfect reference tilings by random augmentations in the small graph.
    for(let trial=0;trial<16;trial++) {
      const owners=Array(size).fill(-1);
      const perfect=Array(size).fill(null);
      function augment(b,seen) {
        const options=black[b].options;
        const start=randomInt(options.length);
        for(let k=0;k<options.length;k++) {
          const e=options[(start+k)%options.length];
          if(seen.has(e.w))continue;
          seen.add(e.w);
          if(owners[e.w]<0 || augment(owners[e.w],seen)) {
            owners[e.w]=b;perfect[b]=e;return true;
          }
        }
        return false;
      }
      for(let b=0;b<size;b++) if(!augment(b,new Set()))throw Error("perfect matching failed");
      const startingOwners=Array(size).fill(-1);
      const starting=Array(size).fill(null);
      const visit=Array.from({length:size},(_,b)=>b);
      for(let j=size-1;j>0;j--) {
        const k=randomInt(j+1);
        [visit[j],visit[k]]=[visit[k],visit[j]];
      }
      for(const b of visit) {
        const free=black[b].options.filter(e=>startingOwners[e.w]<0);
        if(!free.length)continue;
        const e=free[randomInt(free.length)];
        startingOwners[e.w]=b;
        starting[b]=e;
      }
      let slack=0;
      for(let b=0;b<size;b++) {
        const m=starting[b],p=perfect[b],{sx,ty}=black[b];
        const e=m ? Number(m.w!==p.w)+Number(sx&&ty&&!m.goodX&&!m.goodY)-(p.score-m.score)
                  : 2-p.score;
        if(e<0)throw Error("negative slack");
        slack+=e;
      }
      for(const boundary of [n/2,2*n/3,5*n/6,n]) {
        let gain=0,wrong=0,forced=0;
        const inBand=({s,sx})=>sx&&Math.abs(s)<=boundary;
        for(let b=0;b<size;b++) if(inBand(black[b])) {
          const m=starting[b],p=perfect[b],{target,ty}=black[b];
          gain+=Number(p.goodX)-Number(m?.goodX??false);
          if(m&&ty&&!m.goodX&&!m.goodY) {
            wrong++;
            const c=startingOwners[target];
            if(c>=0&&inBand(black[c])&&black[c].ty&&!starting[c].goodX&&starting[c].goodY)forced++;
          }
        }
        if(gain<wrong+forced-2*slack)throw Error("pair inequality failed");
        cases++;patterns+=forced;
      }
    }
  }
  return {cases,patterns};
}

console.log(verifyPairs());
