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
function fullCells(n) {
  const cells=[];
  for(let x=-n;x<n;x++)for(let y=-n;y<n;y++){
    if(Math.abs(2*x+1)+Math.abs(2*y+1)<=2*n)cells.push([x,y]);
  }
  return cells;
}
function fullChoices(n,palette,group) {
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
        add(group.map(transform=>tile.map(transform)));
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

const identity=([x,y])=>[x,y];
const horizontal=([x,y])=>[x,-y-1];
const vertical=([x,y])=>[-x-1,y];
const halfTurn=([x,y])=>[-x-1,-y-1];
const quarterTurn=([x,y])=>[-y-1,x];
const threeQuarterTurn=([x,y])=>[y,-x-1];
const axial=[identity,horizontal,vertical,halfTurn];
const cyclic=[identity,quarterTurn,halfTurn,threeQuarterTurn];
const palette=[1,1,0,0,0,1];

function quadrantChoices(n){
  const cells=[];
  for(let x=n;x>=1;x--)for(let y=1;x+y<=n+1;y++)cells.push([x,y]);
  const ids=new Map(cells.map((point,index)=>[point.join(),index]));
  const placements=cells.map(()=>[]);
  function add(points){
    const indices=points.map(point=>ids.get(point.join()));
    if(indices.some(index=>index===undefined))return;
    const mask=indices.reduce((result,index)=>result|(1n<<BigInt(index)),0n);
    for(const index of indices)placements[index].push(mask);
  }
  for(const kind of [0,1,5]){
    for(const shape of orientations(shapes[kind])){
      const [a,b]=shape[0];
      for(const [x,y] of cells)add(shape.map(([p,q])=>[p+x-a,q+y-b]));
    }
  }
  for(const [x,y] of cells){
    if(x===1){
      add([[1,y]]);
      add([[1,y],[2,y]]);
    }
    if(y===1){
      add([[x,1]]);
      add([[x,1],[x,2]]);
    }
  }
  return placements;
}

const expectedAxial=[2n,6n,28n,230n,2946n,63982n,2228856n,125843506n,11515492872n];
const expectedCyclic=[0n,0n,6n,24n,0n,0n,44194n,1368940n,0n];
for(let n=1;n<=9;n++){
  const a=exactCount(quadrantChoices(n));
  const b=exactCount(fullChoices(n,palette,axial));
  const c=exactCount(fullChoices(n,palette,cyclic));
  if(a!==b||a!==expectedAxial[n-1]||c!==expectedCyclic[n-1])throw Error('Fixed counts mismatch at '+n);
  const residue=(a+c)%4n;
  if(residue!==(n===9?0n:2n))throw Error('Residue mismatch');
  if(n<=5){
    const total=exactCount(fullChoices(n,palette,[identity]));
    if(total%4n!==residue)throw Error('Unrestricted count mismatch');
  }
  console.log([n,String(a),String(c),String(residue)].join(' '));
}
