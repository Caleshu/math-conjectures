// Exact certificate for the 19-point congruence count, Node.js (no packages).
// Input: Appendix A, Table 2 of Alexeev–Mixon–Parshall, arXiv:2412.11914v2.
const codes=["RJ?GKEB`CGh?AKAIh_`CKC`S`QoaRW","R@KCAHD`CG_U?jH_SOI_IQ?sPSoQTW","R?CCGx_oE?_Q?b`oKKpgGJ?cOtOPUW"];
const assert=require("node:assert/strict");
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const normrow=r=>{const g=r.reduce(gcd,0n);return g?r.map(x=>x/g):r;};
function linear(raw){
 const n=raw.charCodeAt(0)-63;
 assert.equal(n,19);
 const bits=[...raw.slice(1)].flatMap(c=>Array.from({length:6},(_,i)=>(c.charCodeAt(0)-63)>>(5-i)&1));
 const E=Array.from({length:n},()=>Array(n).fill(0));
 let off=0;for(let j=1;j<n;j++)for(let i=0;i<j;i++) E[i][j]=E[j][i]=bits[off++];
 assert.equal(E.flat().reduce((a,b)=>a+b)/2,50);
 const mat=[];
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){
  const nei=[];for(let z=a+1;z<n;z++)if(E[a][z]&&E[b][z])nei.push(z);
  for(let i=0;i<nei.length;i++)for(let j=i+1;j<nei.length;j++){
   const row=Array(n).fill(0n);row[a]++;row[b]++;row[nei[i]]--;row[nei[j]]--;mat.push(row);
  }
 }
 assert.equal(mat.length,42);
 let rank=0;const piv=[],free=[];
 for(let j=0;j<n;j++){
  let h=rank;while(h<mat.length&&mat[h][j]===0n)h++;
  if(h===mat.length){free.push(j);continue;}
  [mat[h],mat[rank]]=[mat[rank],mat[h]];
  const p=mat[rank],k=p[j];
  for(let a=0;a<mat.length;a++)if(a!==rank&&mat[a][j]){
   const v=mat[a][j];mat[a]=normrow(mat[a].map((u,i)=>k*u-v*p[i]));
  }
  piv.push(j);rank++;
 }
 assert.equal(rank,14);
 const rows=E.map((_,i)=>free.map(j=>{
  const t=piv.indexOf(i);if(t<0)return Number(i===j);
  assert.equal(mat[t][j]%mat[t][i],0n);
  return Number(-mat[t][j]/mat[t][i]);
 }));
 const forms=new Set();
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(E[i][j]){
  let d=rows[i].map((a,k)=>a-rows[j][k]);
  if(d.find(x=>x)<0)d=d.map(x=>-x);
  forms.add(d.join(","));
 }
 return {rows,E,free,forms};
}
// Field basis (1, sqrt(3), sqrt(11), sqrt(33)). Point coordinates
// are Gaussian pairs of such vectors, all scaled by 144.
const F=(a=0,b=0,c=0,d=0)=>[a,b,c,d].map(BigInt);
const sum=(a,b)=>a.map((v,i)=>v+b[i]),sc=(a,k)=>a.map(v=>v*BigInt(k));
function mm(a,b){const c=F();for(let i=0;i<4;i++)for(let j=0;j<4;j++)
 c[i^j]+=a[i]*b[j]*BigInt((i&j&1?3:1)*(i&j&2?11:1));return c;}
const zip=(a,b)=>[sum(a[0],b[0]),sum(a[1],b[1])];
const mul=(a,b)=>[sum(mm(a[0],b[0]),sc(mm(a[1],b[1]),-1)),sum(mm(a[1],b[0]),mm(a[0],b[1]))];
const S=(a,b)=>a.map(v=>sc(v,b)),conj=a=>[a[0],sc(a[1],-1)],diff=(a,b)=>zip(a,S(b,-1));
const len=a=>sum(mm(a[0],a[0]),mm(a[1],a[1])),key=a=>a.join(",");
const w=e=>[F(1),F(0,e)],one=[F(1),F()],zero=[F(),F()];
const f12=["1,0,-1,0,0","0,0,1,0,-1","0,1,0,0,-1","0,1,0,-1,0","1,0,0,0,-1","0,0,0,1,-1"];
const expected=[
 [...f12,"1,2,-2,-1,0"],
 [...f12,"1,-2,-2,1,2"],
 ["0,0,1,0,-1","1,0,0,-1,0","1,0,0,0,-1","1,1,-1,-1,0","0,0,0,1,-1","1,1,0,-1,-1","0,2,-1,-1,0"]
];
for(const [i,code] of codes.entries()){
 const {rows,E,free,forms}=linear(code);
 assert.deepEqual(free,[i===1?12:13,14,16,17,18]);
 assert.deepEqual([...forms].sort(),expected[i].sort());
 const ds=[];
 for(const e of [1,-1])for(const s of [1,-1]){
   // a,b twice their true values, so C below is scaled by 72.
   const a=i===0?diff(S(w(1),2),S(one,2)):i===1?diff(S(one,2),S(w(1),2)):diff(w(1),S(one,4));
   const b=i===2?diff(S(w(e),2),S(one,2)):diff(w(e),S(one,4));
   assert.equal(key(len(a)),key(F(12)));assert.equal(key(len(b)),key(F(12)));
   const c=mul(mul(a,conj(b)),[F(-5),F(0,0,s)]);
   const v=i<2?[mul(c,w(e)),S(w(1),72),S(c,2),S(one,144),zero]:[S(one,144),zip(diff(mul(c,w(e)),S(one,144)),S(w(1),72)),S(c,2),S(w(1),72),zero];
   const pt=rows.map(r=>r.reduce((p,c,j)=>zip(p,S(v[j],c)),zero));
   const d=pt.map(p=>pt.map(q=>key(len(diff(p,q)))));
   for(let j=1;j<19;j++)for(let k=0;k<j;k++){
    assert.notEqual(d[j][k],key(F()),"collision");
    assert.equal(d[j][k]===key(F(144*144)),Boolean(E[j][k]),"wrong unit graph");
   }
   ds.push(d);
 }
 const P=i===0?[0,1,3,2,4,5,6,7,8,10,9,11,13,12,14,16,15,18,17]:[0,1,2,4,3,5,6,7,8,10,9,12,11,13,14,16,15,18,17];
 assert.equal(new Set(P).size,19);
 for(const [a,b] of [[0,3],[1,2]])for(let j=0;j<19;j++)for(let k=0;k<19;k++)assert.equal(ds[a][j][k],ds[b][P[j]][P[k]]);
 const sorted=d=>d.flatMap((row,i)=>row.slice(i+1)).sort();
 assert.notDeepEqual(sorted(ds[0]),sorted(ds[1]));
 console.log("Graph "+(i+1)+": 4 exact normalized placements, 2 congruence classes");
}
console.log("C(19) = 6");
