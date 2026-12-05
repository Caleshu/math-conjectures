const directions=[[1,0],[0,1],[-1,0],[0,-1]];
const key=point=>point.join(",");
const adjacent=([x,y])=>directions.map(([dx,dy])=>[x+dx,y+dy]);
const center=[0,0], east=[1,0], north=[0,1];
const guards=[
 [[-2,0],[-1,0]],[[0,-2],[0,-1]],
 [[2,0],[3,0]],[[1,1],[2,1]],[[1,-1],[2,-1]],
 [[0,2],[0,3]],[[-1,1],[-2,1]]
];
const early=new Set(guards.map(([b])=>key(b)));
const used=new Set(guards.map(([,w])=>key(w)));
if(early.size!==7||used.size!==7||used.has(key(east))||used.has(key(north)))throw Error("shield overlaps");
for(const [b,w] of guards)if(!adjacent(b).map(key).includes(key(w)))throw Error("guard target is not adjacent");
for(const free of [east,north])for(const b of adjacent(free))
  if(key(b)!==key(center)&&!early.has(key(b)))throw Error("unprotected retained white site");
const late=new Set(guards.flatMap(([,w])=>adjacent(w).map(key)).filter(b=>b!==key(center)&&!early.has(b)));
if(late.size!==11)throw Error("wrong late-site count");
if(adjacent(center).map(key).filter(w=>!used.has(w)).sort().join("|")!==[key(east),key(north)].sort().join("|"))throw Error("wrong free neighbors");
function permutations(a){
  if(!a.length)return [[]];
  return a.flatMap((x,i)=>permutations(a.filter((_,j)=>j!==i)).map(b=>[x,...b]));
}
const outcomes=new Map();
for(const pref of permutations(directions)){
  const chosen=key(pref.find(d=>!used.has(key(d))));
  outcomes.set(chosen,(outcomes.get(chosen)??0)+1);
}
if(outcomes.get(key(east))!==12||outcomes.get(key(north))!==12||outcomes.size!==2)throw Error("orientation probabilities");
const differences=[
 [1,-1,0,0],
 [0,1,-1,0],
 [0,0,1,-1],
 [-1,0,2,0]
];
function determinant(a){
  if(a.length===1)return a[0][0];
  return a[0].reduce((s,v,i)=>s+(-1)**i*v*determinant(a.slice(1).map(r=>r.filter((_,j)=>j!==i))),0);
}
if(Math.abs(determinant(differences))!==1)throw Error("improper span");
console.log({early:early.size,late:late.size,outcomes:[...outcomes],determinant:determinant(differences)});
