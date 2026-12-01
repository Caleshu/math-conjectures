'use strict';

// Exact normalized row catalogue for the side-17 torus.
const p = 17, mask = (1 << p) - 1;
const mod = x => (x % p + p) % p;
const catalogue = [];
const row = new Uint8Array(p);
let rowNodes=0;
function append(y, used, plus, minus) {
  rowNodes++;
  if (y === p) {
    catalogue.push(row.slice());
    return;
  }
  let candidates = mask & ~(used | plus | minus);
  while (candidates) {
    const bit = candidates & -candidates;
    candidates ^= bit;
    row[y] = 31 - Math.clz32(bit);
    const left = plus | bit;
    const right = minus | bit;
    append(y + 1, used | bit, ((left << 1) & mask) | (left >>> 16), (right >>> 1) | ((right & 1) << 16));
  }
}
append(1, 1, 2, 1 << 16);
if (catalogue.length !== 8276) throw Error("Bad row catalogue");
const absoluteCount = p * catalogue.length;
const inverse = Array.from({length: p}, (_, a) => {
  for(let b=1;b<p;b++) if(mod(a*b)===1)return b;
  return 0;
});
function keyOf(r) { return String.fromCharCode(...r); }
function nonlinear(r) {
  return r.some((z, y) => z !== mod(y * r[1]));
}
const catalogueKeys = new Set(catalogue.map(keyOf));
const seen = new Set(), roots = [];
for (const r of catalogue) {
  const key = keyOf(r);
  if (seen.has(key)) continue;
  const orbit = new Set();
  for (let s=0;s<p;s++) for(let t=1;t<p;t++) for(const e of [-1,1]) {
    const image = r.map((_,y) => mod(e*inverse[t]*(r[mod(s+t*y)]-r[s])));
    orbit.add(keyOf(image));
  }
  for (const q of orbit) {
    if (!catalogueKeys.has(q)) throw Error("Orbit left the admissible row catalogue");
    seen.add(q);
  }
  if (nonlinear(r)) roots.push(r);
}
if (seen.size !== catalogue.length || roots.length !== 27) throw Error("Bad orbits " + [seen.size, roots.length]);
const eq = Array.from({length:p}, () => Array.from({length:p}, () => new Uint32Array(Math.ceil(absoluteCount / 32))));
for (const [i,r] of catalogue.entries()) for(let c=0;c<p;c++) {
  const id=i*p+c, slot=id>>>5, bit=1<<(id&31);
  for(let y=0;y<p;y++)eq[y][(r[y]+c)%p][slot]|=bit;
}
const exact=eq.map(line=>line.map(words=>{
  let hex="";
  for(let i=words.length-1;i>=0;i--)hex+=words[i].toString(16).padStart(8,"0");
  return BigInt("0x"+hex);
}));
const full=(1n<<BigInt(absoluteCount))-1n;
const allowed=Array.from({length:9},()=>Array.from({length:p},()=>Array(p)));
function allowedMask(d,y,z) {
  if (allowed[d][y][z]!==undefined) return allowed[d][y][z];
  let bad=0n;
  for (const a of [-d,0,d]) for (const b of [-d,0,d]) bad|=exact[mod(y+a)][mod(z+b)];
  return allowed[d][y][z]=full^bad;
}
function restrict(possible,r,delta) {
  const d=Math.min(mod(delta),mod(-delta));
  for(let y=0;y<p&&possible;y++)possible&=allowedMask(d,y,r[y]);
  return possible;
}
function checkAffine(a) {
  const r=Uint8Array.from({length:p},(_,y)=>(a*y)%p);
  const i=catalogue.findIndex(s=>keyOf(r)===keyOf(s));
  if(i<0)throw Error("Missing affine row");
  for(let h=1;h<p;h++) {
    const positive=1n<<BigInt(p*i+2*h%p);
    const negative=1n<<BigInt(p*i);
    if(!restrict(positive,r,h)||restrict(negative,r,h))throw Error("Bad pair rule");
  }
}
checkAffine(4);
let searchNodes=0;
// Domain width is only a search-order heuristic. Every surviving value is visited.
const domainWidth = x => x.toString(16).length;
function search(x, current, unset, domains) {
  searchNodes++;
  let best=-1, least=Infinity;
  const next=domains.slice();
  for(const j of unset) {
    if(j===x)continue;
    next[j]=restrict(domains[j],current,j-x);
    if(!next[j])return;
    const size=domainWidth(next[j]);
    if(size<least){best=j;least=size;}
  }
  if(best<0)throw Error("Found a nonaffine row in a full placement");
  const rest=unset.filter(j=>j!==x);
  let candidates=next[best];
  while(candidates){
    const bit=candidates&-candidates;
    candidates^=bit;
    const id=bit.toString(2).length-1;
    const r=catalogue[Math.floor(id/p)], c=id%p;
    search(best,r.map(z=>(z+c)%p),rest,next);
  }
}
const indices=Array.from({length:p},(_,i)=>i);
for(const root of roots) search(0,root,indices,Array(p).fill(full));
const sumFreeCount = n => {
  let count = 0;
  function visit(residues, remaining) {
    if (!remaining) { count++; return; }
    for (let a=1;a<p;a++){
      const shifted=residues.map(r=>(r+a)%p);
      if(!shifted.some(r=>residues.includes(r)))visit(residues.concat(shifted),remaining-1);
    }
  }
  visit([0,1], n-1);
  return count;
};
const counts=[3,4].map(d=>[d,sumFreeCount(d)]);
if(JSON.stringify(counts)!=="[[3,120],[4,48]]")throw Error("Unexpected affine count");
console.log(JSON.stringify({normalizedRows:catalogue.length,absoluteCount,nonlinearOrbits:roots.length,rowNodes,searchNodes,counts,placements:816}));
