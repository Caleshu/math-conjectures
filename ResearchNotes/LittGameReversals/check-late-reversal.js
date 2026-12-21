// Exact signs of the two players' win-probability difference, h=293/1000.
const A="100001", B="001100"; // H=1, T=0
const prefixes=[...new Set(["",...Array.from({length:5},(_,i)=>A.slice(0,i+1)),...Array.from({length:5},(_,i)=>B.slice(0,i+1))])];
const trans=prefixes.map(s=>["0","1"].map(c=>{
  const t=s+c,inc=Number(t.endsWith(B))-Number(t.endsWith(A));
  const p=prefixes.filter(p=>t.endsWith(p)).sort((x,y)=>y.length-x.length)[0];
  return [prefixes.indexOf(p),inc];
}));
let maps=prefixes.map(()=>new Map()); maps[0].set(0,1n);
let last=0,flips=[],checks={};
for (let n=1;n<=500;n++) {
  const next=prefixes.map(()=>new Map());
  for(let i=0;i<maps.length;i++)for(const [d,v] of maps[i])for(let c=0;c<2;c++) {
    const [j,k]=trans[i][c],w=c?293n:707n;
    next[j].set(d+k,(next[j].get(d+k)??0n)+v*w);
  }
  maps=next;let lead=0n,mass=0n;
  for(const m of maps)for(const [d,v] of m) {lead+=d>0?v:d<0?-v:0n;mass+=v;}
  if(mass!==1000n**BigInt(n))throw Error("mass "+n);
  const sg=lead>0n?1:lead<0n?-1:0;
  if(sg&&last&&sg!==last)flips.push(n);if(sg)last=sg;
  if([10,49,50,100,468,469,500].includes(n))checks[n]=sg;
}
if(JSON.stringify(flips)!=="[50,469]")throw Error("unexpected reversals");
console.log({flips,checks});
