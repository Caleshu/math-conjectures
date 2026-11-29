'use strict';

const shapes=[[[0,0],[1,0]],[[0,0],[1,0],[2,0],[3,0]],[[0,0],[1,0],[1,1],[2,1]],[[0,0],[0,1],[0,2],[1,0]],[[0,0],[1,0],[0,1],[1,1]],[[0,0],[1,0],[2,0],[1,1]]];
function orientations(shape){
  const found=new Map();
  for(let swap of [false,true])for(let xs of [1,-1])for(let ys of [1,-1]){
    let t=shape.map(([x,y])=>swap?[xs*y,ys*x]:[xs*x,ys*y]);
    const a=Math.min(...t.map(([x])=>x)),b=Math.min(...t.map(([,y])=>y));
    t=t.map(([x,y])=>[x-a,y-b]).sort(([x,y],[u,v])=>x-u||y-v);
    found.set(JSON.stringify(t),t);
  }
  return [...found.values()];
}
function wedge(n){
 const k=Math.ceil(n/2), cells=[];
 for(let x=n;x>=2;x--)for(let y=1;y<x&&x+y<=n+1;y++){
   const forced=x===y+1 && ((k-y)%2===1);
   if(!forced)cells.push([x,y]);
 }
 return cells;
}
function wedgeCount(n,palette){
 const cells=wedge(n), ids=new Map(cells.map((c,i)=>[c.join(),i]));
 const placements=cells.map(()=>[]);
 function add(cs){
  let mask=0n; const indices=[];
  for(const p of cs){const i=ids.get(p.join());if(i===undefined)return;indices.push(i);mask|=1n<<BigInt(i);}
  for(const i of indices)placements[i].push(mask);
 }
 for(let i=0;i<shapes.length;i++) if(palette[i]){
   for(const tile of orientations(shapes[i])){
    const [a,b]=tile[0];
    for(const [x,y] of cells)add(tile.map(([p,q])=>[x+p-a,y+q-b]));
   }
 }
 for(const [x,y] of cells){
   if(y!==1)continue;
   if(palette[0])add([[x,1]]);
   if(palette[1])add([[x,1],[x,2]]);
   if(palette[4])add([[x,1],[x+1,1]]);
 }
 const memo=new Map([[0n,1n]]);
 function rec(v){
   if(memo.has(v))return memo.get(v);
   const bit=v&-v,i=bit.toString(2).length-1;
   let total=0n;
   for(const p of placements[i])if((p&v)===p)total+=rec(v^p);
   memo.set(v,total);return total;
 }
 return rec((1n<<BigInt(cells.length))-1n);
}

function fullCells(n) {
  const cells=[];
  for(let x=-n;x<n;x++)for(let y=-n;y<n;y++){
    if(Math.abs(2*x+1)+Math.abs(2*y+1)<=2*n)cells.push([x,y]);
  }
  return cells;
}
function fullChoices(n,palette,symmetric) {
  const cells=fullCells(n);
  const ids=new Map(cells.map((point,index)=>[point.join(),index]));
  const placements=cells.map(()=>[]);
  const seen=new Set();
  function add(tiles) {
    const keys=new Map();
    for(const tile of tiles){
      const indices=tile.map(point=>ids.get(point.join()));
      if(indices.some(index=>index===undefined))return;
      indices.sort((a,b)=>a-b);
      keys.set(indices.join(),indices);
    }
    const key=[...keys.keys()].sort().join('|');
    if(seen.has(key))return;
    seen.add(key);
    const indices=[...keys.values()].flat();
    if(new Set(indices).size!==indices.length)return;
    const mask=indices.reduce((result,index)=>result|(1n<<BigInt(index)),0n);
    for(const index of indices)placements[index].push(mask);
  }
  for(let kind=0;kind<shapes.length;kind++){
    if(!palette[kind])continue;
    for(const shape of orientations(shapes[kind])){
      const [a,b]=shape[0];
      for(const [x,y] of cells){
        const tile=shape.map(([p,q])=>[p+x-a,q+y-b]);
        if(!tile.every(point=>ids.has(point.join())))continue;
        if(!symmetric){add([tile]);continue;}
        const orbit=[];
        for(const swap of [false,true])for(const rx of [false,true])for(const ry of [false,true]){
          orbit.push(tile.map(([p,q])=>{
            const first=swap?q:p,second=swap?p:q;
            return [rx?-first-1:first,ry?-second-1:second];
          }));
        }
        add(orbit);
      }
    }
  }
  return placements;
}
function exactCount(placements){
  const memo=new Map([[0n,1n]]);
  function search(remaining){
    if(memo.has(remaining))return memo.get(remaining);
    const first=remaining&-remaining;
    const index=first.toString(2).length-1;
    let total=0n;
    for(const piece of placements[index]){
      if((piece&remaining)===piece)total+=search(remaining^piece);
    }
    memo.set(remaining,total);
    return total;
  }
  return search((1n<<BigInt(placements.length))-1n);
}

const targets=Array.from({length:8},(_,i)=>[0,(i>>2)&1,(i>>1)&1,i&1,1,0]);
const controls=[[1,0,0,0,1,0],[0,1,1,1,1,1],[1,1,1,1,1,1]];
for(const palette of [...targets,...controls]){
  for(let n=1;n<=10;n++){
    const fixed=exactCount(fullChoices(n,palette,true));
    if(fixed!==wedgeCount(n,palette))throw Error('Wedge mismatch '+palette.join('')+' '+n);
    if(n<=5){
      const all=exactCount(fullChoices(n,palette,false));
      if((all-fixed)%2n!==0n)throw Error('Parity mismatch '+palette.join('')+' '+n);
    }
    if(targets.includes(palette)&&fixed!==(n===1?1n:0n))throw Error('Unexpected symmetric tiling');
  }
}
for(let n=1;n<=200;n++){
  const imbalance=wedge(n).reduce((sum,[x,y])=>sum+((x+y)%2?-1:1),0);
  const expected=n%2?Math.floor((n+1)/4):-Math.ceil(n/4);
  if(imbalance!==expected)throw Error('Color imbalance mismatch '+n);
}
console.log('Full symmetry orbits agree with wedges through 10, full tiling parity through 5, and color imbalances through 200.');
