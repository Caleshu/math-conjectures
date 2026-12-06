const tests=[
  {
    "key": "single",
    "xmin": -2,
    "ymin": -4,
    "r": 3,
    "rows": [
      "..N....",
      "...N...",
      "E.N....",
      ".N.N.E.",
      "S.B.ShE",
      "...W.W.",
      ".......",
      "...S..."
    ]
  },
  {
    "key": "short",
    "xmin": -2,
    "ymin": -4,
    "r": 3,
    "rows": [
      "....N...",
      "........",
      "..E.N...",
      "...W.S..",
      "N.B.B...",
      ".S.S.S.W",
      "E.ShS...",
      ".E.E.S.."
    ]
  },
  {
    "key": "long",
    "xmin": -4,
    "ymin": -6,
    "r": 5,
    "rows": [
      "......N....",
      ".......N...",
      "....E.N.N..",
      "...E.N.N...",
      "....W.N.N.W",
      "...E.N.N...",
      "E.S.B.B....",
      "...S.E.....",
      "E.S.ShN....",
      ".E.S.W.....",
      "....E......",
      "...S......."
    ]
  }
];
const directions={N:[0,1],S:[0,-1],E:[1,0],W:[-1,0]};
const neighbors=([x,y])=>Object.values(directions).map(([dx,dy])=>[x+dx,y+dy]);
const key=pt=>pt.join(",");
function verify(g){
 const owner=new Map(),chosen=new Map(),bholes=[],wholes=[];
 for(let j=0;j<g.rows.length;j++)for(let i=0;i<g.rows[j].length;i++){
  const tag=g.rows[j][i],b=[g.xmin+i,g.ymin+j];
  if(tag==='B')bholes.push(b);
  if(tag==='h')wholes.push(b);
  if(directions[tag]){
   const [dx,dy]=directions[tag],y=[b[0]+dx,b[1]+dy];
   if(owner.has(key(y))||(b[0]+b[1])%2)throw Error("bad dimer");
   owner.set(key(y),b);chosen.set(key(b),key(y));
  }
 }
 const white=wholes[0];
 if(wholes.length!==1||owner.has(key(white))||neighbors(white).some(b=>!chosen.has(key(b))))throw Error("bad white hole");
 const requiredBlack=new Set();
 for(const label of owner.keys())for(const b of neighbors(label.split(",").map(Number)))requiredBlack.add(key(b));
 for(const b of bholes){
  if(chosen.has(key(b))||neighbors(b).some(w=>!owner.has(key(w))))throw Error("bad black hole");
  if(Math.abs(b[0]-white[0])+Math.abs(b[1]-white[1])!==3)throw Error("wrong nearest distance");
 }
 const endpoints=[];
 for(const b of bholes){
  const fifo=[[b,0]],visited=new Set([key(b)]),found=new Map();
  for(let i=0;i<fifo.length;i++){
   const [v,length]=fifo[i];
   for(const w of neighbors(v)){
    const name=key(w);
    if(chosen.get(key(v))===name)continue;
    if(!owner.has(name)){if(!found.has(name))found.set(name,length+1);continue;}
    const u=owner.get(name);
    if(length+3<=g.r&&!visited.has(key(u))){
     visited.add(key(u));fifo.push([u,length+2]);
    }
   }
  }
  endpoints.push([...found]);
 }
 const m=chosen.size,n=requiredBlack.size;
 let binomial=1n;
 for(let j=1;j<=m;j++)binomial=binomial*BigInt(n-j+1)/BigInt(j);
 return {name:g.key,owners:m,prioritySites:n,endpoints,probabilityDenominator:String(binomial*4n**BigInt(m))};
}
const expected=[["167513388220416",[[]]],["55997332633681920",[[["1,2",3]],[["1,2",3]]]],["3808980927798512905491578880",[[["1,2",3]],[["1,2",3]]]]];
for(const [index,test] of tests.entries()){
 const result=verify(test),[denominator,endpoints]=expected[index];
 if(result.probabilityDenominator!==denominator||JSON.stringify(result.endpoints)!==JSON.stringify(endpoints))throw Error("Alternating witness mismatch");
 console.log(result);
}
