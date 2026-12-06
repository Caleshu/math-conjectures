# Torus simulations through cutoff 63

The late-cutoff torus experiment used 24 boards of side 96 (seed 20261260) and 12 of side 160 (seed 20261360), with black-first starts and uniform choices among currently shortest repairs. On side 160, L² times the black-hole fraction was approximately 0.795, 0.733, 0.719 and 0.775 at cutoffs 31, 39, 47 and 63. Diagonal disagreement remained approximately 42.5%. This finite range is consistent with a quadratic hole tail and persistent axis mixing. Size effects and correlation within a board prevent treating these data as an asymptotic estimate. At length 63 the 12 larger boards contained 30 holes of each color in total, so the late estimates should not be overinterpreted.

Cutoff | Side 96 diagonal disagreement | Side 96 black holes | Side 160 diagonal disagreement | Side 160 black holes
--- | --- | --- | --- | ---
1 | 0.3497360 | 0.0811180 | 0.3545313 | 0.0807878
3 | 0.3958243 | 0.0326877 | 0.3999544 | 0.0319336
5 | 0.4093153 | 0.0169180 | 0.4147201 | 0.0163281
7 | 0.4156178 | 0.0103082 | 0.4204102 | 0.0098503
9 | 0.4187645 | 0.0067274 | 0.4227995 | 0.0067187
11 | 0.4199671 | 0.0048466 | 0.4238151 | 0.0047917
13 | 0.4205548 | 0.0036169 | 0.4247721 | 0.0035612
15 | 0.4211245 | 0.0028573 | 0.4250130 | 0.0027865
19 | 0.4216309 | 0.0019170 | 0.4251302 | 0.0019987
23 | 0.4217846 | 0.0013021 | 0.4254167 | 0.0014518
31 | 0.4221191 | 0.0007234 | 0.4257487 | 0.0008268
39 | 0.4224447 | 0.0004973 | 0.4257357 | 0.0004818
47 | 0.4228154 | 0.0002984 | 0.4255469 | 0.0003255
63 | 0.4227521 | 0.0000995 | 0.4254297 | 0.0001953

The sampler counts shortest prefixes by breadth-first search and selects backwards by those integer counts. This run included safe-integer assertions on the path counts. The seeded generator supplies reproducibility. The finite samples are separate from the [static obstruction theorem](./ProppAztecHoleTailSnapshotObstruction.md).

```js

function experiment(side, boards, seed) {
  let state=seed;
  const random = k => {
    state=(Math.imul(1664525,state)+1013904223)>>>0;
    return Math.floor(state*k/2**32);
  };
  const index=(x,y)=>((x+side)%side)*side+(y+side)%side;
  const area=side*side;
  const black=Array.from({length:area},(_,p)=>p).filter(p=>(Math.floor(p/side)+p%side)%2===0);
  const steps=[[1,0],[0,1],[-1,0],[0,-1]];
  const neighbors=Array.from({length:area},(_,p)=>steps.map(([dx,dy])=>index(Math.floor(p/side)+dx,p%side+dy)));
  const diagonal=Array.from({length:area},(_,p)=>index(Math.floor(p/side)+1,p%side+1));
  const phases=[1,3,5,7,9,11,13,15,19,23,31,39,47,63];
  const sums=Object.fromEntries(phases.map(length=>[length,[0,0]]));
  for(let sample=0;sample<boards;sample++) {
    const owns=new Int32Array(area).fill(-1);
    const matched=new Int32Array(area).fill(-1);
    const axis=new Int8Array(area).fill(-1);
    const blackOrder=black.slice();
    for(let p=blackOrder.length-1;p>0;p--){const j=random(p+1);[blackOrder[p],blackOrder[j]]=[blackOrder[j],blackOrder[p]];}
    for(const b of blackOrder) {
      const eligible=neighbors[b].filter(w=>owns[w]<0);
      if(!eligible.length)continue;
      const w=eligible[random(eligible.length)];
      owns[w]=b;matched[b]=w;axis[b]=neighbors[b].indexOf(w)%2;
    }
    const distance=new Int32Array(area);
    const paths=new Float64Array(area);
    function augment(cutoff) {
      distance.fill(-1);paths.fill(0);
      const queue=[];
      for(const b of black) if(matched[b]<0){distance[b]=0;paths[b]=1;queue.push(b);}
      let nearest=cutoff+1;
      let endings=[];
      let total=0;
      for(let i=0;i<queue.length;i++) {
        const b=queue[i], depth=distance[b]+1;
        if(depth>cutoff||depth>nearest)break;
        for(const w of neighbors[b]) {
          const c=owns[w];
          if(c===b)continue;
          if(c<0) {
            if(depth<nearest){nearest=depth;endings=[];total=0;}
            total+=paths[b];if(!Number.isSafeInteger(total))throw Error('unsafe path count');endings.push([b,w,total]);
          } else if(depth<nearest) {
            if(distance[c]<0){distance[c]=depth;queue.push(c);}
            if(distance[c]===depth){paths[c]+=paths[b];if(!Number.isSafeInteger(paths[c]))throw Error('unsafe prefix count');}
          }
        }
      }
      if(endings.length===0)return false;
      const pick=random(total);
      let [b,w]=endings.find(([, ,count])=>pick<count);
      for(;;) {
        const previous=matched[b];
        owns[w]=b;matched[b]=w;axis[b]=neighbors[b].indexOf(w)%2;
        if(previous<0)break;
        const neededDepth=distance[b]-1;
        let previousPick=random(paths[b]);
        let predecessor=-1;
        for(const earlier of neighbors[previous]) {
          if(distance[earlier]!==neededDepth)continue;
          if(previousPick<paths[earlier]){predecessor=earlier;break;}
          previousPick-=paths[earlier];
        }
        if(predecessor<0)throw Error("bad predecessor");
        b=predecessor;w=previous;
      }
      return true;
    }
    for(const phase of phases) {
      if(phase>1)while(augment((phase+1)/2)){}
      for(const b of black) {
        const d=diagonal[b];
        sums[phase][0]+=Number(axis[b]>=0&&axis[d]>=0&&axis[b]!==axis[d]);
        sums[phase][1]+=Number(axis[b]<0);
      }
    }
  }
  return Object.fromEntries(phases.map(L=>[L,sums[L].map(c=>c/(black.length*boards))]));
}

console.log(experiment(96,24,20261260));
console.log(experiment(160,12,20261360));
```
