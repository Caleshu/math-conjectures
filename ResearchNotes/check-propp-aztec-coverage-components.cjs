function evaluatePatch(outIndices, pow, omitCorners = false) {
const core=[];
for (let x = -1; x <= 2; x++) {
  for (let y = -1; y <= 2; y++) {
    if (omitCorners && (x === -1 || x === 2) && (y === -1 || y === 2)) continue;
    core.push([x, y]);
  }
}
const outer=[[-2,0],[-2,1],[0,-2],[1,-2],[3,0],[3,1],[0,3],[1,3]];
const sites=core.concat(outIndices.map(i=>outer[i])), n=sites.length;
const degrees=new Map();
const rows=sites.map(([x,y])=>[[x-1,y-1],[x-1,y],[x,y-1],[x,y]].map(pt=>pt.join(",")));
for(let row of rows)for(let w of row)degrees.set(w,(degrees.get(w)??0)+1);
const ids=new Map(), moves=[], priv=[], isRoot=[];
let root=0;
for(let row of rows){let m=0,p=0;const target=row.includes("0,0");if(target)root|=1<<moves.length;for(let w of row){if(w==="0,0")continue;if(degrees.get(w)===1){p++;continue;}if(!ids.has(w))ids.set(w,ids.size);m|=1<<ids.get(w)}moves.push(m);priv.push(p);isRoot.push(+target)}
const ln=b=>31-Math.clz32(b);
const mask=new Int32Array(ids.size);
for(let b=0;b<n;b++)for(let w=moves[b];w;w&=w-1)mask[ln(w&-w)]|=1<<b;
const size=1<<n, count=new Uint8Array(size), all=new Int32Array(size);
for(let s=1;s<size;s++){const b=s&-s,r=s^b;count[s]=count[r]+1;all[s]=all[r]|moves[ln(b)];}
const rootMasks=[], rootNeed=[];
for(let u=root;u;u=(u-1)&root){
 let privSum=0;for(let m=u;m;m&=m-1)privSum+=priv[ln(m&-m)];
 if(privSum<count[u]){rootMasks.push(u);rootNeed.push(count[u]-privSum);}
}
// These tables only cache deterministic results. The raw cache can evict entries.
const H=1<<pow, hmask=H-1, ks=new Uint32Array(H), ko=new Uint32Array(H), values=new Uint32Array(H);
const scale=2**24, q=[0,12,6,4,3]; let states=0, hits=0, probes=0;
const rawH=1<<Math.min(pow,22), rawMask=rawH-1;
const rawS=new Uint32Array(rawH), rawO=new Uint32Array(rawH), rawV=new Uint32Array(rawH);
const mirrorBits=(images, offset, length)=>{
 const table=new Uint32Array(1<<length);
 for(let m=1;m<table.length;m++){const b=m&-m;table[m]=table[m^b]|images[offset+ln(b)];}
 return table;
};
const bs=sites.map(([x,y])=>1<<sites.findIndex(([a,b])=>a===1-x&&b===y));
const ws=Array.from(ids.keys()).map(label=>{const [x,y]=label.split(",").map(Number);return 1<<ids.get((-x)+","+y)});
const bLo=mirrorBits(bs,0,Math.min(12,n)), bHi=mirrorBits(bs,12,Math.max(0,n-12));
const wLo=mirrorBits(ws,0,Math.min(12,ids.size)), wHi=mirrorBits(ws,12,Math.max(0,ids.size-12));
const mirror=s=>bLo[s&4095]|bHi[s>>>12];
const reflect=o=>wLo[o&4095]|wHi[o>>>12];
function components(s,o){
 if(!(s&root))return scale;
 o&=all[s];const ms=mirror(s);if(ms<s){s=ms;o=reflect(o);}else if(ms===s){o=Math.min(o,reflect(o));}let h=(Math.imul(s,0xf42618a1)^Math.imul(o,0x27780347));h^=h>>>15;h=Math.imul(h,0x4e67c6a7);h^=h>>>17;h&=rawMask;
 if(rawS[h]===s&&rawO[h]===o)return rawV[h];
 const v=uncached(s,o);rawS[h]=s;rawO[h]=o;rawV[h]=v;return v;
}
// Split on free non-target whites. Components with no target neighbor disappear.
function uncached(s,o){
 let roots=s&root,v=scale;
 for(let j=0;j<rootMasks.length;j++){const r=rootMasks[j];if((r&roots)!==r)continue;let available=all[r]&~o;for(let k=0;k<rootNeed[j];k++){if(!available)return 0;available&=available-1;}}
 while(roots){
  let active=roots&-roots,done=0;
  while(active!==done){const diff=active^done,b=diff&-diff;done|=b;for(let ws=moves[ln(b)]&~o;ws;ws&=ws-1)active|=s&mask[ln(ws&-ws)];}
  if(!(roots&~active)&&v===scale)return solve(active,o);
  v=Math.ceil(v*solve(active,o)/scale);roots&=~active;
 }
 return v;
}
// Average over the next black and its available white choices.
function solve(s,o){
 o&=all[s];
 if (o) {
  // Whites with equal remaining incidence can exchange their occupied flags.
  for(let ws=all[s];ws;ws&=ws-1){
   let w=ws&-ws;if(o&w)continue;
   const g=s&mask[ln(w)];let higher=o&~((w<<1)-1);
   for(;higher;higher&=higher-1){let h=higher&-higher;if((s&mask[ln(h)])===g){o^=w|h;break;}}
  }
 }
 let h=(Math.imul(s,0x9e3779b9)^Math.imul(o,0x85ebca6b));h^=h>>>16;h=Math.imul(h,0x7feb352d);h^=h>>>15;h&=hmask;
 while(ks[h]){if(ks[h]===s&&ko[h]===o){hits++;return values[h];}h=(h+1)&hmask;probes++;}
 let value=0,k=count[s];
 for(let left=s;left;left&=left-1){
  const b=left&-left,index=ln(b),ns=s^b;let free=moves[index]&~o,j=priv[index],subtotal=0;
  const distinct=free&all[ns],terminal=free^distinct;
  if(j||terminal){let multiplicity=j;for(let w=terminal;w;w&=w-1)multiplicity++;j=multiplicity;subtotal=multiplicity*components(ns,o);}
  for(let w=distinct;w;w&=w-1){const bit=w&-w,no=o|bit;j++;subtotal+=components(ns,no);}
  j+=isRoot[index];
  value+=j?q[j]*subtotal:12*components(ns,o);
 }
 // Each integer transition multiplier clears all possible degrees (1 through 4).
 const v=Math.ceil(value/(12*k));
 while(ks[h]) h=(h+1)&hmask;
 ks[h]=s;ko[h]=o;values[h]=v;states++;
 if(states>=H*.78)throw Error("capacity "+states);
 return v;
}
const value=components(size-1,0);
return {
  blackSites: n,
  trackedWhites: ids.size,
  survivalUpperNumerator: value,
  scale,
  states,
  hits,
  probes,
  occupationLowerNumerator: scale - value,
  occupationUpperNumerator: scale - value + 2 * n,
  provesAboveNinetyPercent: 10 * value < scale,
};
}

const size = Number(process.argv[2] ?? '12');
const power = Number(process.argv[3] ?? (size === 22 ? '24' : size === 16 ? '23' : '20'));
if (![12, 16, 22].includes(size) || !Number.isInteger(power) || power < 18 || power > 26) {
  throw new Error('Expected patch size 12, 16, or 22, and memo table exponent 18–26');
}
const outside = size === 22 ? [0, 1, 2, 3, 4, 5] : [];
const result = evaluatePatch(outside, power, size === 12);
if (size === 12 && result.survivalUpperNumerator !== 2277608) {
  throw new Error('12-site reference mismatch');
}
if (size === 16 && result.survivalUpperNumerator !== 1803003) throw new Error('16-site reference mismatch');
console.log(result);
