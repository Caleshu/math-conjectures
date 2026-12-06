"use strict";
const assert=require("node:assert/strict");
let blocks=0;
let sites=0;
for(let cutoff=1;cutoff<=63;cutoff+=2) {
  const r=cutoff+1, side=8*r;
  const match=new Int32Array(side*side).fill(-1);
  let holes=[0,0];
  for(let y=0;y<side;y++) {
    const remove=y>=2*r && y<6*r && y%2===0;
    const runs=remove?[[0,2*r],[2*r+1,6*r-1],[6*r,side]]:[[0,side]];
    for(const [start,stop] of runs) {
      assert.equal((stop-start)%2,0);
      for(let x=start;x<stop;x+=2) {
        match[y*side+x]=y*side+x+1;
        match[y*side+x+1]=y*side+x;
      }
    }
  }
  for (const firstRow of [0,6*r]) {
    for (let y=firstRow;y<firstRow+2*r;y+=2) for(let x=0;x<side;x+=2) {
      if ((x/2)%2===0) continue;
      for(let t=0;t<2;t++) {
        match[y*side+x+t]=(y+1)*side+x+t;
        match[(y+1)*side+x+t]=y*side+x+t;
      }
    }
  }
  for(let y=0;y<side;y++) for(let x=0;x<side;x++) {
    const vertex=y*side+x, partner=match[vertex];
    if(partner>=0) {
      assert.ok([1,side].includes(Math.abs(partner-vertex)));
      assert.equal(match[partner],vertex);
    } else {
      holes[(x+y)%2]++;
      assert.ok(Math.min(x,y,side-1-x,side-1-y)>=2*r);
      assert.equal(x,(x+y)%2===0?2*r:6*r-1);
    }
  }
  for (const dx of [-1,1]) for (const dy of [-1,1]) {
    const counts=[0,0];
    for(let y=1;y<side-1;y++) for(let x=1;x<side-1;x++) {
      const b=y*side+x, c=(y+dy)*side+x+dx;
      if(match[b]>=0&&match[c]>=0&&Math.abs(match[b]-b)!==Math.abs(match[c]-c)) {
        counts[(x+y)%2]++;
      }
    }
    // Count boundary origins too when their destination stays in the block.
    for(let y=0;y<side;y++) for(let x=0;x<side;x++) {
      if(x>0&&x<side-1&&y>0&&y<side-1) continue;
      if(x+dx<0||x+dx>=side||y+dy<0||y+dy>=side) continue;
      const b=y*side+x, c=(y+dy)*side+x+dx;
      if(match[b]>=0&&match[c]>=0&&Math.abs(match[b]-b)!==Math.abs(match[c]-c)) {
        counts[(x+y)%2]++;
      }
    }
    for (const count of counts) assert.ok(count >= (4*r-1)*(2*r-2) && 10*count>=32*r*r);
  }
  assert.deepEqual(holes,[2*r,2*r]);
  assert.ok(4*r-1>cutoff);
  sites+=side*side;
  blocks++;
}
console.log({blocks,sites});
