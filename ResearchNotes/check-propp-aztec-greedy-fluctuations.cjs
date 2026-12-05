const A=[0,0], B=[2,0], x=[-1,0], y=[1,0];
const guards=[
 [[0,2],[0,1]],[[0,-2],[0,-1]],
 [[2,2],[2,1]],[[2,-2],[2,-1]],[[4,0],[3,0]],
 [[-2,0],[-3,0]],[[-1,1],[-1,2]],[[-1,-1],[-1,-2]],
 [[1,1],[1,2]],[[1,-1],[1,-2]]
];
const dirs=[[1,0],[0,1],[-1,0],[0,-1]];
const key=p=>p.join(",");
const neigh=([a,b])=>dirs.map(([i,j])=>[a+i,b+j]);
const early=new Set(guards.map(([p])=>key(p)));
const targets=new Set(guards.map(([,p])=>key(p)));
const center=new Set([key(A),key(B)]);
const late=new Set(guards.flatMap(([,w])=>neigh(w)).map(key).filter(p=>!early.has(p)&&!center.has(p)));
if(late.size!==11||early.size!==10||targets.size!==10||targets.has(key(x))||targets.has(key(y)))throw Error("shield targets");
for(const [b,w] of guards)if(!neigh(b).map(key).includes(key(w)))throw Error("nonedge");
for(const w of [x,y])if(neigh(w).map(key).some(b=>!early.has(b)&&!center.has(b)))throw Error("unprotected interior white");
const choicesA=neigh(A).map(key).filter(w=>!targets.has(w)).sort();
const choicesB=neigh(B).map(key).filter(w=>!targets.has(w)).sort();
if(choicesA.join("|")!==[key(x),key(y)].sort().join("|")||choicesB.join("|")!==key(y))throw Error("gadget edges");
function permutations(a){
 if(!a.length)return [[]];
 return a.flatMap((x,i)=>permutations(a.filter((_,j)=>j!==i)).map(b=>[x,...b]));
}
const prefs=permutations(dirs), counts={};
for(const order of [[A,B],[B,A]])for(const a of prefs)for(const b of prefs){
 const filled=new Set(targets), value=[0,0,0,0];
 for(const [u,v] of order){
  const pref=u===0?a:b;
  for(const d of pref){
   const k=key([u+d[0],v+d[1]]);
   if(!filled.has(k)){filled.add(k);value[dirs.indexOf(d)]++;break;}
  }
 }
 counts[key(value)]=(counts[key(value)]??0)+1;
}
if(counts["0,0,2,0"]!==864||counts["1,0,0,0"]!==288||Object.keys(counts).length!==2)throw Error("gadget outcomes");
console.log({early:early.size,middle:center.size,late:late.size,outcomes:counts});
