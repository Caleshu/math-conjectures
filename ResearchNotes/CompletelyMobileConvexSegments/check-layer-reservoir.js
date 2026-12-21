// Exact certificate for the ten-point nested-layer reservoir example.
// Run with Node.js. BigInt masks preserve all 45 segments.
const assert = require("node:assert/strict");
const points = Array.from({length:7}, (_, i) => [10*i,10*i*i])
  .concat([[25,69],[45,209],[20,75]]);
const labels = "0123456ABC";
const seg = [];
for (let i=0;i<10;i++) for(let j=i+1;j<10;j++) seg.push([i,j]);
const name = ([i,j]) => labels[i]+labels[j];
const idx = s => {
  const i=seg.findIndex(p=>name(p)===s||name(p)===s[1]+s[0]);
  assert(i>=0); return i;
};
const bit=i=>1n<<BigInt(i);
const mask=a=>a.reduce((m,i)=>m|bit(i),0n);
const decode=m=>seg.map((p,i)=>m&bit(i)?name(p):null).filter(Boolean);
function det(a,b,c){
  return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
}
for(let i=0;i<10;i++)for(let j=i+1;j<10;j++)for(let k=j+1;k<10;k++)
  assert.notEqual(det(points[i],points[j],points[k]),0);
function hit(p,q){
  const [a,b]=p,[c,d]=q;
  if(a===c||a===d||b===c||b===d)return true;
  return det(points[a],points[b],points[c])*det(points[a],points[b],points[d])<0
      && det(points[c],points[d],points[a])*det(points[c],points[d],points[b])<0;
}
const W=[];
for(let i=0;i<45;i++)for(let j=i+1;j<45;j++)if(hit(seg[i],seg[j])){
  let w=bit(i)|bit(j);
  for(let k=0;k<45;k++)if(!hit(seg[i],seg[k])&&!hit(seg[j],seg[k]))w|=bit(k);
  W.push([i,j,w]);
}
assert.equal(W.length,535);
const witness=(i,j)=>W.find(([a,b])=>[a,b].includes(i)&&[a,b].includes(j))[2];
const h=Array.from({length:7},(_,i)=>idx(""+i+((i+1)%7)));
const L=h.concat(["AB","BC","CA"].map(idx)), lm=mask(L);
const U=["2A","3A","4B","5B","25"].map(idx);
const d=Array.from({length:7},(_,i)=>idx(""+i+((i+3)%7)));
const D=d.map((_,j)=>witness(d[j],d[(j+2)%7]));
const M=seg.map((_,i)=>D.map((w,j)=>w&bit(i)?j:-1).filter(j=>j>=0));
assert(D.every(w=>!(w&lm)));
assert(M.every(m=>m.length<=3));
function choose(a,k,start=0,prev=[],out=[]){
  if(k===0){out.push(prev);return out;}
  for(let i=start;i<=a.length-k;i++)choose(a,k-1,i+1,prev.concat(a[i]),out);
  return out;
}
const double=w=>Boolean(w&&(w&(w-1n)));
const hasDoubleCover=E=>D.every(w=>double(w&E));
const cover5=choose(M.map((m,i)=>i).filter(i=>M[i].length),5)
  .filter(S=>hasDoubleCover(mask(S)));
assert.equal(cover5.length,1);assert.equal(mask(cover5[0]),mask(U));
for(const [s,t,expected] of [
  ["40","5A",["12","23"]],
  ["03","2B",["45","56"]],
  ["36","24",["01","5B"]],
  ["14","35",["06","2A"]]
]) assert.equal(witness(idx(s),idx(t))&(lm|mask(U)),mask(expected.map(idx)));
const admissible=H=>W.every(([,,w])=>Boolean(w&H));
function move(a,b){
  const out=a&~b,inn=b&~a;
  if(!out||!inn||(out&(out-1n))||(inn&(inn-1n)))return false;
  const i=seg.findIndex((_,j)=>bit(j)===out),k=seg.findIndex((_,j)=>bit(j)===inn);
  return !hit(seg[i],seg[k]);
}
function components(states){
  const rem=new Set(states),out=[];
  while(rem.size){
    const first=rem.values().next().value;rem.delete(first);
    const st=[first];let inter=first;
    for(let j=0;j<st.length;j++){
      inter&=st[j];
      for(const v of [...rem])if(move(st[j],v)){st.push(v);rem.delete(v);}
    }
    out.push({st,inter});
  }
  return out;
}
// r=10, peak 6: all one-hole omissions from this ten-segment support.
const E10=mask(["01","0C","1C","23","2A","3A","45","4B","56","6C"].map(idx));
const S10=decode(E10).map(s=>E10&~bit(idx(s)));
assert(S10.every(admissible));
assert(components(S10).some(c=>c.inter===0n));
// r=11, peak 4: unique six-boundary support at exactly five nonboundary segments.
const E11=["01","06","12","23","45","56"].map(idx).concat(U);
const S11=choose(E11,9).filter(H=>H.filter(i=>!L.includes(i)).length<=4&&admissible(mask(H))).map(mask);
assert(components(S11).some(c=>c.inter===0n&&c.st.length===22));
// r=12, peak 3: forced five nonboundary segments and seven boundary segments.
const triples=choose(U,3).filter(Q=>D.every(w=>w&mask(Q)));
assert.equal(triples.length,5);
let total=0;const counts=Array(5).fill(0),successful=[];
for(const T of choose(L,7)){
  const states=[];
  for(let q=0;q<triples.length;q++)for(const f of T){
    total++;
    const H=mask(triples[q].concat(T.filter(i=>i!==f)));
    if(admissible(H)){counts[q]++;states.push(H);}
  }
  if(components(states).some(c=>c.inter===0n))successful.push(decode(mask(T)));
}
assert.equal(total,4200);
const byTriple=Object.fromEntries(triples.map((Q,i)=>[decode(mask(Q)).join(","),counts[i]]));
assert.equal(counts.reduce((a,b)=>a+b),396);
assert.equal(successful.length,4);
// Explicit eleven-slide certificate for all seven outer sides.
const [a,b,c,e0,e]=U;
const seq=[[[a,b,e],3],...[3,1,4,6,3].map(i=>[[a,b,c],i]),
  ...[3,0,2,5,3].map(i=>[[b,c,e0],i]),[[c,e0,e],3]]
  .map(([Q,i])=>mask(Q.concat(h.filter((_,j)=>j!==i))));
assert(seq.every(admissible));assert(seq.slice(1).every((m,j)=>move(seq[j],m)));
assert.equal(seq.reduce((x,y)=>x&y),0n);
console.log({witnessPairs:W.length,uniqueFive:decode(mask(cover5[0])),
  r10:true,r11:true,r12:true,byTriple,total,admissible:396,successful});
