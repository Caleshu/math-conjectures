'use strict';

function replay() {
  let seed = 0xe67b3309;
  const draw = bound=>{
    seed=(Math.imul(seed,1664525)+1013904223)>>>0;
    return Math.floor(seed*bound/2**32);
  };
  const runs=[];
  for(const n of [8,16,32,64,128,256]){
    const cells=[],byCoordinate=new Map(),black=[];
    for(let y=-n;y<n;y++){
      const a=n-Math.floor(Math.abs(y+0.5));
      for(let x=-a;x<a;x++){
        const i=cells.length;
        byCoordinate.set(x+","+y,i);
        cells.push([x,y]);
        if((x+y)%2===0)black.push(i);
      }
    }
    const options=cells.map(([x,y])=>[[x+1,y],[x-1,y],[x,y+1],[x,y-1]]
      .map(([u,v])=>byCoordinate.get(u+","+v)).filter(i=>i!==undefined));
    const h=cells.map(([x,y])=>{
      const a=n-Math.floor(Math.abs(y+0.5));
      return byCoordinate.get((x+((x+a)%2===0?1:-1))+","+y);
    });
    const distances=[];
    for(let trial=0;trial<8;trial++){
      const m=new Int32Array(cells.length).fill(-1);
      const pending=black.slice();
      for(let i=pending.length-1;i>=0;i--){
        const k=draw(i+1),b=pending[k];
        pending[k]=pending[i];
        const free=options[b].filter(w=>m[w]===-1);
        if(free.length){
          const w=free[draw(free.length)];m[b]=w;m[w]=b;
        }
      }
      const q=m.slice();
      for(const root of black)if(m[root]===-1){
        let b=root,count=0;
        do {
          const w=h[b],next=m[w];
          q[b]=w;q[w]=b;
          b=next;
          if(++count>black.length)throw Error("path did not terminate");
        } while(b!==-1);
      }
      let depth=0;
      for(let i=0;i<cells.length;i++){
        if(!options[i].includes(q[i])||q[q[i]]!==i)throw Error("completion is not perfect");
        if(q[i]!==h[i]&&q[i]!==m[i])throw Error("edge outside symmetric difference");
        if(q[i]!==h[i])depth=Math.max(depth,Math.floor(Math.abs(cells[i][1]+0.5))+1);
      }
      // Every difference belongs to a nontrivial directed alternating cycle.
      const visited=new Set();
      for(const root of black)if(q[root]!==h[root]&&!visited.has(root)){
        const cycle=[];
        let b=root;
        do {
          if(visited.has(b)||q[b]!==m[b]||m[b]===-1)throw Error("bad retained cycle");
          visited.add(b);cycle.push(b);
          const c=h[m[b]];
          const [x,y]=cells[b], [u,v]=cells[c];
          if((y>=0)===(v>=0)){
            const horizontalStep=cells[h[b]][0]-x;
            const drift=(u-x)*horizontalStep;
            if((drift!==-1&&drift!==-2)||Math.abs(y-v)>1)throw Error("bad drift");
          }
          b=c;
        }while(b!==root);
        if(!cycle.some(i=>cells[i][1]>=0)||!cycle.some(i=>cells[i][1]<0))
          throw Error("cycle never crossed seam");
      }
      distances.push(depth);
    }
    runs.push({n,depths:distances});
  }
  return runs;
}

const runs = replay();
if (runs.length !== 6 || runs.some(run => run.depths.length !== 8) ||
    Math.max(...runs.flatMap(run => run.depths)) !== 3) {
  throw Error("unexpected deterministic replay result");
}
console.log(JSON.stringify(runs, null, 2));
