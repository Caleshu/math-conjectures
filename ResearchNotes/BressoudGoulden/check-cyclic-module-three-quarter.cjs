const assert=require("node:assert/strict");
const limit=Number(process.argv[2]||600);
let cases=0;
for(let m=8;m<=limit;m++){
 const K=Math.ceil(m/2);
 for(let D=Math.ceil((m-1)/2);D<=Math.floor((3*m-4)/4);D++){
  let t=m-1-D,a=D-t;
  assert(t>=2 && a>=0);
  const groups=new Map();
  for(let u=1;u<=D;u++)if(u!==K)groups.set(u,[u]);
  groups.set(m-1,[m-2,m-1]);
  const rest=Array.from({length:t-2},(_,i)=>D+1+i);
  if(K<=D)rest.push(K);
  const bins=Array.from({length:t-1},(_,i)=>D+1+i).filter(j=>j!==K);
  assert.equal(bins.length,rest.length);
  for(let j=0;j<bins.length;j++)groups.set(bins[j],[rest[j]]);
  const used=new Set();
  for(const [cap,us] of groups){
   assert(cap>=1&&cap<=m-1&&cap!==K);
   let total=0;
   for(const u of us){assert(u>=1&&u<=m-1&&!used.has(u)); used.add(u);total+=Math.min(u,2*D-u);}
   assert(total<=cap);
  }
  assert.equal(used.size,m-1);cases++;
 }
}
console.log({limit,cases});
