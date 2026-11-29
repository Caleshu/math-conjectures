"use strict";
const assert = require("node:assert/strict");
const palette={D:[[0,0],[1,0]],H:[[0,0],[1,0],[2,0],[3,0]]};
const transforms = [
 (x,y)=>[x,y], (x,y)=>[-x,y], (x,y)=>[x,-y], (x,y)=>[-x,-y]
];
function normalized(c) {
 const x0 = Math.min(...c.map(p=>p[0])), y0=Math.min(...c.map(p=>p[1]));
 return c.map(([x,y])=>[x-x0,y-y0]).sort((a,b)=>a[0]-b[0] || a[1]-b[1]);
}
function orbitParity(n) {
 const group=[0,1,2,3];
 const cells=[], index=new Map();
 for (let x=-n;x<n;x++) for(let y=-n;y<n;y++) if(Math.abs(2*x+1)+Math.abs(2*y+1)<=2*n) {
   index.set(x+","+y,cells.length); cells.push([x,y]);
 }
 const orbit=(i,g)=>{
   const [x,y]=cells[i], [a,b]=transforms[g](2*x+1,2*y+1);
   return index.get((a-1)/2+","+(b-1)/2);
 };
 const reps=cells.map((_,i)=>Math.min(...group.map(g=>orbit(i,g))));
 const uniq=[...new Set(reps)], bit=new Map(uniq.map((id,j)=>[id,1n<<BigInt(j)]));
 const options=new Map(uniq.map(id=>[bit.get(id),[]]));
 const sorted=a=>a.sort((u,v)=>u-v).join(",");
 const used=new Set();
 for (const letter of ['D','H']) {
   const shapes=new Map();
   for (const g of (letter==="H"?[0]:[0,1])) {
      const c=normalized(palette[letter].map(([x,y])=>g ? [y,x] : [x,y]));
      shapes.set(c.join(";"),c);
   }
   for (const c of shapes.values()) for (const [x,y] of cells) {
     const ids=c.map(([a,b])=>index.get((a+x)+","+(b+y)));
     if(ids.includes(undefined)) continue;
     const images=new Map(group.map(g=>{const t=ids.map(i=>orbit(i,g)); return [sorted(t),t];}));
     const key=[...images.keys()].sort().join(";");
     if(used.has(key)) continue;
     used.add(key);
     const all=[...images.values()].flat();
     if (new Set(all).size!==all.length) continue;
     const reps2=[...new Set(all.map(i=>reps[i]))];
     const mask=reps2.reduce((m,id)=>m|bit.get(id),0n);
     for(const id of reps2) options.get(bit.get(id)).push(mask);
   }
 }
 // Merge identical projected shapes with even multiplicity, as their choices cancel mod 2.
 const odds=new Map([...options].map(([b,a])=>{const s=new Set();for(const m of a) if(s.has(m))s.delete(m);else s.add(m);return [b,[...s]]}));
 const memo=new Map([[0n,1]]);
 function count(U) {
   if(memo.has(U)) return memo.get(U);
   let best=null;
   for(let v=U;v;v&=v-1n){
     const b=v&-v, moves=odds.get(b).filter(m=>(m&U)===m);
     if(!best||moves.length<best.length)best=moves;
     if(best.length<=1)break;
   }
   let total=0;
   for(const m of best) total^=count(U^m);
   memo.set(U,total);
   return total;
 }
 return [count((1n<<BigInt(uniq.length))-1n),memo.size];
}

function fullDiamondCount(n) {
  const cells = [];
  const index = new Map();
  for (let y=-n;y<n;y++) for(let x=-n;x<n;x++)
    if (Math.abs(2*x+1)+Math.abs(2*y+1)<=2*n) {
      index.set(x+","+y,cells.length);
      cells.push([x,y]);
    }
  const start = cells.map(([x,y]) => {
    const choices = [];
    for (const [dx,dy,len] of [[1,0,2],[0,1,2],[1,0,4]]) {
      let mask = 0n;
      for (let j=0;j<len;j++) {
        const id=index.get((x+j*dx)+","+(y+j*dy));
        if (id===undefined) { mask=0n; break; }
        mask|=1n<<BigInt(id);
      }
      if (mask) choices.push(mask);
    }
    return choices;
  });
  const firstIndex = new Map(cells.map((_,i)=>[1n<<BigInt(i),i]));
  const memo = new Map([[0n,1n]]);
  function count(mask) {
    if (memo.has(mask)) return memo.get(mask);
    let total=0n;
    for (const p of start[firstIndex.get(mask&-mask)])
      if ((mask&p)===p) total+=count(mask^p);
    memo.set(mask,total);
    return total;
  }
  return count((1n<<BigInt(cells.length))-1n);
}
const known=[1n,2n,11n,209n,12748n,2432209n,1473519065n];
for (let n=0;n<known.length;n++) {
  const count=fullDiamondCount(n);
  assert.equal(count,known[n]);
  console.log(n,count.toString());
}
const limit=Number(process.argv[2]??48);
for (let n=1;n<=limit;n++) {
  const [parity]=orbitParity(n);
  assert.equal(parity,Number(n%3!==1),`n=${n}`);
}
console.log(`Verified symmetric exact-cover parity through order ${limit}.`);
