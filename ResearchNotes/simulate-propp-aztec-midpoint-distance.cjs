function experiment(side, boards, seed) {
  let state=seed>>>0;
  function word(){
    state=(state+0x9e3779b9)>>>0;
    let z=state;
    z=Math.imul(z^(z>>>16),0x21f0aaad);
    z=Math.imul(z^(z>>>15),0x735a2d97);
    return (z^(z>>>15))>>>0;
  }
  function random(k){
    if(k>2**32)throw Error("sampling range exceeded");
    const bound=2**32-(2**32%k);
    let v=word();while(v>=bound)v=word();
    return v%k;
  }
  const index=(x,y)=>((x+side)%side)*side+(y+side)%side;
  const area=side*side;
  const black=Array.from({length:area},(_,p)=>p).filter(p=>(Math.floor(p/side)+p%side)%2===0);
  const steps=[[1,0],[0,1],[-1,0],[0,-1]];
  const neighbors=Array.from({length:area},(_,p)=>steps.map(([dx,dy])=>index(Math.floor(p/side)+dx,p%side+dy)));
  const diagonal=Array.from({length:area},(_,p)=>index(Math.floor(p/side)+1,p%side+1));
  const targets=[3,7,11,15,23,31,39,47,63], mid=t=>process.argv.includes('--initial') ? 1 : Math.max(1,2*Math.floor((t-2)/4)+1);
  const phases=[...new Set([1,...targets,...targets.map(mid)])].sort((a,b)=>a-b);
  const sums=Object.fromEntries(phases.map(length=>[length,Array(6).fill(0)]));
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
    const touched=new Uint8Array(area);
    function field(reverse){
      const d=new Int32Array(area).fill(-1), queue=new Int32Array(area);
      let count=0;
      for(let v=0;v<area;v++){
        const isBlack=(Math.floor(v/side)+v%side)%2===0;
        if(isBlack!==reverse&&(isBlack?matched[v]:owns[v])<0){d[v]=0;queue[count++]=v;}
      }
      for(let i=0;i<count;i++){
        const v=queue[i];
        const isBlack=(Math.floor(v/side)+v%side)%2===0;
        const mate=isBlack?matched[v]:owns[v];
        if(isBlack!==reverse){
          for(const w of neighbors[v])if(w!==mate&&d[w]<0){d[w]=d[v]+1;queue[count++]=w;}
        }else if(mate>=0&&d[mate]<0){d[mate]=d[v]+1;queue[count++]=mate;}
      }
      return d;
    }
    const snapshots=new Map(); let phaseNow=0;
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
        owns[w]=b;matched[b]=w;axis[b]=neighbors[b].indexOf(w)%2;touched[b]=phaseNow;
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
      phaseNow=phase;
      if(phase>1)while(augment((phase+1)/2)){}
      if(targets.some(t=>mid(t)===phase))snapshots.set(phase,[field(false),field(true)]);
      if(!targets.includes(phase))continue;
      const t0=mid(phase), [f,r]=snapshots.get(t0);
      for(const b of black){
        const forced=f[b]<0||r[b]<0||f[b]+r[b]>phase;
        const isHole=matched[b]<0, originalHole=f[b]===0;
        const holeCertified=originalHole&&(r[b]<0||r[b]>phase);
        const untouched=touched[b]<=t0;
        if(forced&&!untouched)throw Error("certified site touched");
        if(holeCertified&&!isHole)throw Error("certified hole repaired");
        const row=sums[phase];
        row[0]+=Number(forced);
        row[1]+=Number(untouched);
        row[2]+=Number(holeCertified);
        row[3]+=Number(isHole);
        row[4]+=Number(originalHole);
        row[5]=Math.max(row[5],originalHole?r[b]:-1);
      }
    }
  }
  return {denominator:black.length*boards, sums};
}


console.log(experiment(96, 24, 20261271));
console.log(experiment(160, 12, 20261371));
