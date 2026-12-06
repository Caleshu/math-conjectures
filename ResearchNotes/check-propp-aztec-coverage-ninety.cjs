const notify = result => console.log(result);
const evaluate = (pow, onlyOrbit=null)=>{
const core=[];
for(let x=-1;x<=2;x++)for(let y=-1;y<=2;y++)core.push([x,y]);
const outer=[[-2,0],[-2,1],[0,-2],[1,-2],[3,0],[3,1],[0,3],[1,3]];
const sites=core.concat(outer), n=sites.length;
const degrees=new Map();
const row=([x,y])=>[[x-1,y-1],[x-1,y],[x,y-1],[x,y]].map(pt=>pt.join(","));
const innerWhites=new Set(core.flatMap(row));
const rows=sites.map((site,i)=>row(site).filter(w=>i<16||innerWhites.has(w)));
for(let row of rows)for(let w of row)degrees.set(w,(degrees.get(w)??0)+1);
const ids=new Map(), moves=[], priv=[], isRoot=[];
let root=0;
for(let row of rows){let m=0,p=0;const target=row.includes("0,0");if(target)root|=1<<moves.length;for(let w of row){if(w==="0,0")continue;if(degrees.get(w)===1){p++;continue;}if(!ids.has(w))ids.set(w,ids.size);m|=1<<ids.get(w)}moves.push(m);priv.push(p);isRoot.push(+target)}
const ln=b=>31-Math.clz32(b);
const mask=new Int32Array(ids.size);
for(let b=0;b<n;b++)for(let w=moves[b];w;w&=w-1)mask[ln(w&-w)]|=1<<b;
const size=1<<n;
const count=new Uint8Array(4096), allLo=new Int32Array(4096), allHi=new Int32Array(4096);
for(let s=1;s<4096;s++){const b=s&-s,r=s^b,i=ln(b);count[s]=count[r]+1;allLo[s]=allLo[r]|moves[i];allHi[s]=allHi[r]|moves[i+12];}
const all=s=>allLo[s&4095]|allHi[s>>>12], pop=s=>count[s&4095]+count[s>>>12];
const rootMasks=[], rootNeed=[];
for(let u=root;u;u=(u-1)&root){
 let privSum=0;for(let m=u;m;m&=m-1)privSum+=priv[ln(m&-m)];
 if(privSum<pop(u)){rootMasks.push(u);rootNeed.push(pop(u)-privSum);}
}
const H=1<<pow, hmask=H-1, ks=new Uint32Array(H), ko=new Uint32Array(H), values=new Uint32Array(H);
const scale=2**24, q=[0,12,6,4,3]; let states=0, hits=0, probes=0;
const rawH=1<<Math.min(pow,22), rawMask=rawH-1;
const rawS=new Uint32Array(rawH), rawO=new Uint32Array(rawH), rawV=new Uint32Array(rawH);
const mirrorBits=(images, offset, length)=>{
 const table=new Uint32Array(1<<length);
 for(let m=1;m<table.length;m++){const b=m&-m;table[m]=table[m^b]|images[offset+ln(b)];}
 return table;
};
const transforms=[];
for(let swap=0;swap<2;swap++)for(let negX=0;negX<2;negX++)for(let negY=0;negY<2;negY++){
 if(!(swap||negX||negY))continue;
 const bw=([x,y])=>{if(swap)[x,y]=[y,x];return [negX?1-x:x,negY?1-y:y]};
 const ww=([x,y])=>{if(swap)[x,y]=[y,x];return [negX?-x:x,negY?-y:y]};
 const bs=sites.map(pt=>1<<sites.findIndex(([x,y])=>bw(pt)[0]===x&&bw(pt)[1]===y));
 const ws=Array.from(ids.keys()).map(label=>1<<ids.get(ww(label.split(",").map(Number)).join(",")));
 const  bLo=mirrorBits(bs,0,Math.min(12,n)), bHi=mirrorBits(bs,12,Math.max(0,n-12));
 const  wLo=mirrorBits(ws,0,Math.min(12,ids.size)), wHi=mirrorBits(ws,12,Math.max(0,ids.size-12));
 transforms.push([bLo,bHi,wLo,wHi]);
}
const bestS=new Uint32Array(size), bestTransform=new Uint8Array(size), tied=new Uint8Array(size);
for(let s=1;s<size;s++){
 let minS=s, selected=0, tie=1;
 for(let i=0;i<7;i++){
  const [lo,hi]=transforms[i],v=lo[s&4095]|hi[s>>>12];
  if(v<minS){minS=v;tie=1<<(i+1);selected=i+1;}
  else if(v===minS)tie|=1<<(i+1);
 }
 bestS[s]=minS;bestTransform[s]=selected;tied[s]=tie;
}
function components(s,o){
 if(!(s&root))return scale;
 o&=all(s);const masks=tied[s], t=bestTransform[s]; s=bestS[s];
 if(t){const [, , lo,hi]=transforms[t-1];let co=lo[o&4095]|hi[o>>>12];for(let tied=masks&~((1<<(t+1))-1);tied;tied&=tied-1){const [, , a,b]=transforms[ln(tied&-tied)-1];co=Math.min(co,a[o&4095]|b[o>>>12]);}o=co;}
 else if(masks!==1){let co=o;for(let tied=masks&~1;tied;tied&=tied-1){const [, , a,b]=transforms[ln(tied&-tied)-1];co=Math.min(co,a[o&4095]|b[o>>>12]);}o=co;}let h=(Math.imul(s,0xf42618a1)^Math.imul(o,0x27780347));h^=h>>>15;h=Math.imul(h,0x4e67c6a7);h^=h>>>17;h&=rawMask;
 if(rawS[h]===s&&rawO[h]===o)return rawV[h];
 const v=uncached(s,o);rawS[h]=s;rawO[h]=o;rawV[h]=v;return v;
}
function uncached(s,o){
 let roots=s&root,v=scale;
 for(let j=0;j<rootMasks.length;j++){const r=rootMasks[j];if((r&roots)!==r)continue;let available=all(r)&~o;for(let k=0;k<rootNeed[j];k++){if(!available)return 0;available&=available-1;}}
 while(roots){
  let active=roots&-roots,done=0;
  while(active!==done){const diff=active^done,b=diff&-diff;done|=b;for(let ws=moves[ln(b)]&~o;ws;ws&=ws-1)active|=s&mask[ln(ws&-ws)];}
  if(!(roots&~active)&&v===scale)return solve(active,o);
  v=Math.ceil(v*solve(active,o)/scale);roots&=~active;
 }
 return v;
}
function solve(s,o){
 o&=all(s);
 if(o){
  for(let ws=all(s);ws;ws&=ws-1){
   let w=ws&-ws;if(o&w)continue;
   const g=s&mask[ln(w)];let higher=o&~((w<<1)-1);
   for(;higher;higher&=higher-1){let h=higher&-higher;if((s&mask[ln(h)])===g){o^=w|h;break;}}
  }
 }
 let h=(Math.imul(s,0x9e3779b9)^Math.imul(o,0x85ebca6b));h^=h>>>16;h=Math.imul(h,0x7feb352d);h^=h>>>15;h&=hmask;
 while(ks[h]){if(ks[h]===s&&ko[h]===o){hits++;return values[h];}h=(h+1)&hmask;probes++;}
 let value=0,k=pop(s);
 for(let left=s;left;left&=left-1){
  const b=left&-left,index=ln(b),ns=s^b;let free=moves[index]&~o,j=priv[index],subtotal=0;
  if(index>=16){
   if(free===0){value+=12*components(ns,o);continue;}
   const a=free&-free,b2=free^a;
   if(b2){value+=6*(components(ns,o|a)+components(ns,o|b2));}
   else{value+=8*components(ns,o|a)+4*components(ns,o);}
   continue;
  }
  const distinct=free&all(ns),terminal=free^distinct;
  if(j||terminal){let multiplicity=j;for(let w=terminal;w;w&=w-1)multiplicity++;j=multiplicity;subtotal=multiplicity*components(ns,o);}
  for(let w=distinct;w;w&=w-1){const bit=w&-w,no=o|bit;j++;subtotal+=components(ns,no);}
  j+=isRoot[index];
  value+=j?q[j]*subtotal:12*components(ns,o);
 }
 const v=Math.ceil(value/(12*k));
 while(ks[h]) h=(h+1)&hmask;
 ks[h]=s;ko[h]=o;values[h]=v;states++;
 if(states>=H*.78)throw Error("capacity "+states);
 return v;
}
const coreMask=(1<<16)-1, denominator=256*56*3;
const key=mask=>bestS[(mask<<16)|coreMask], bounds=new Map();
const survival=mask=>{
 const s=key(mask);
 if(bounds.has(s))return bounds.get(s);
 const value=components(s,0);
 bounds.set(s,value);notify({mask:mask.toString(2),orbit:(s>>>16).toString(2),value,states});
 return value;
};
if(onlyOrbit===null) return [...new Set(Array.from({length:256},(_,m)=>m).filter(m=>count[m]<=3).map(m=>key(m)>>>16))].sort((a,b)=>count[a]-count[b]||a-b);
const value=survival(onlyOrbit);
return {mask:onlyOrbit,value,states};

};

const expected = new Map([[0,1803003],[1,1747371],[3,1690278],[5,1691821],[6,1692229],[10,1692494],[17,1692946],[18,1692968],[22,1638354]]);
function aggregate(keep) {
 const pts=[[-2,0],[-2,1],[0,-2],[1,-2],[3,0],[3,1],[0,3],[1,3]];
 function canonical(mask) {
  let best=mask;
  for(let swap=0;swap<2;swap++)for(let rx=0;rx<2;rx++)for(let ry=0;ry<2;ry++){
   let out=0;
   pts.forEach(([x,y],i)=>{
    if(!(mask&(1<<i)))return;
    if(swap)[x,y]=[y,x];
    if(rx)x=1-x;if(ry)y=1-y;
    const j=pts.findIndex(([a,b])=>a===x&&b===y);
    if(j<0)throw Error("bad exterior symmetry");
    out|=1<<j;
   });
   best=Math.min(best,out);
  }
  return best;
 }
 const weights={}; let upper=0n;
 for(let a=0;a<256;a++){
  let best=0;
  for(let s=a;s;s=(s-1)&a){
   const k=canonical(s);
   if(keep.includes(k)&&expected.get(k)<expected.get(best))best=k;
  }
  weights[best]=(weights[best]??0)+1;
  upper+=BigInt(expected.get(best));
 }
 const denominator=256n*(1n<<24n);
 if(10n*upper>=denominator)throw Error("threshold missed");
 return {upper:String(upper),denominator:String(denominator),weights};
}
const arg=process.argv[2]??'--sum';
if(arg==='--sum'){
 const short=aggregate([0,1,6,22]),full=aggregate([...expected.keys()]);
 if(short.upper!=='428695089'||full.upper!=='426372527')throw Error('sum mismatch');
 console.log({short,full});
}else{
 const mask=Number(arg), power=Number(process.argv[3]??(mask===22?27:26));
 if(!expected.has(mask)||!Number.isInteger(power)||power<22||power>27)throw Error('expected one listed orbit mask and table exponent 22–27');
 const r=evaluate(power,mask);
 if(r.value!==expected.get(mask))throw Error('orbit mismatch: '+JSON.stringify(r));
 console.log(r);
}
