function upperPatch(flankIndices, tablePower=24, rateMode=0){
 const sites=[];
 for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)if(x||y)sites.push([x,y]);
 sites.push([-2,0],[2,0],[0,-2],[0,2]);
 const flanks=[[-2,-1],[-2,1],[2,-1],[2,1],[-1,-2],[1,-2],[-1,2],[1,2]];
 for(const i of flankIndices)sites.push(flanks[i]);
 const n=sites.length, size=1<<n, exterior=size-(1<<(n-flankIndices.length)), target=15, Q=2**28, choicesWeight=[0,12,6,4,3];
 const targetNames=["-1,-1","-1,0","0,-1","0,0"];
 const whites=(x,y)=>[[x-1,y-1],[x-1,y],[x,y-1],[x,y]].map(pt=>pt.join(","));
 const whiteDegree=new Map();
 const rows=sites.map(([x,y])=>whites(x,y));
 for(const row of rows)for(const w of row)whiteDegree.set(w,(whiteDegree.get(w)??0)+1);
 const whiteId=new Map(targetNames.map((w,i)=>[w,i]));
 const moves=[], privateCount=[];
 const index=b=>31-Math.clz32(b);
 for(const row of rows){
  let mask=0,solo=0;
  for(const w of row){
   if(!whiteId.has(w)&&whiteDegree.get(w)===1){solo++;continue;}
   if(!whiteId.has(w))whiteId.set(w,whiteId.size);
   mask|=1<<whiteId.get(w);
  }
  moves.push(mask);privateCount.push(solo);
 }
 const inverse=new Int32Array(whiteId.size);
 for(let i=0;i<n;i++)for(let m=moves[i];m;m&=m-1)inverse[index(m&-m)]|=1<<i;
 const all=new Int32Array(size), count=new Uint8Array(size);
 for(let s=1;s<size;s++){const b=s&-s,r=s^b;all[s]=all[r]|moves[index(b)];count[s]=count[r]+1;}
 const transforms=[];
 const table=(permuted,from,k)=>{const out=new Int32Array(1<<k);for(let s=1;s<out.length;s++){const b=s&-s;out[s]=out[s^b]|permuted[from+index(b)];}return out;};
 for(let swap=0;swap<2;swap++)for(const nx of [-1,1])for(const ny of [-1,1]){
  if(!swap&&nx===1&&ny===1)continue;
  const blackMap=sites.map(([a,b])=>sites.findIndex(([x,y])=>x===nx*(swap?b:a)&&y===ny*(swap?a:b)));
  if(blackMap.includes(-1))continue;
  const whiteMap=[...whiteId.keys()].map(w=>{
   const [a,b]=w.split(",").map(Number);
   const x=nx===1?(swap?b:a):-1-(swap?b:a),y=ny===1?(swap?a:b):-1-(swap?a:b);
   return whiteId.get(x+","+y);
  });
  if(whiteMap.some(x=>x===undefined))throw Error("white symmetry");
  const sb=blackMap.map(i=>1<<i),sw=whiteMap.map(i=>1<<i);
  transforms.push([table(sb,0,Math.min(n,12)),table(sb,12,Math.max(0,n-12)),table(sw,0,Math.min(whiteId.size,12)),table(sw,12,Math.max(0,whiteId.size-12))]);
 }
 const best=new Int32Array(size), orbit=new Uint8Array(size);
 for(let s=1;s<size;s++){
  let min=s, ties=1;
  for(let i=0;i<transforms.length;i++){
   const t=transforms[i],v=t[0][s&4095]|t[1][s>>>12];
   if(v<min){min=v;ties=1<<(i+1);}
   else if(v===min)ties|=1<<(i+1);
  }
  best[s]=min;orbit[s]=ties;
 }
 const H=1<<tablePower, hmask=H-1, keysS=new Uint32Array(H),keysO=new Uint32Array(H),values=new Uint32Array(H);
 const R=1<<Math.min(tablePower,21),rawS=new Uint32Array(R),rawO=new Uint32Array(R),rawV=new Uint32Array(R);
 let states=0, hits=0;
 const adjacentTarget=new Int32Array(16);
 for(let m=1;m<16;m++){const bit=m&-m;adjacentTarget[m]=adjacentTarget[m^bit]|inverse[index(bit)];}
 const S1=new Uint32Array(R),O1=new Uint32Array(R),V1=new Uint32Array(R);
 function evaluate(s,o){
  if((o&target)===target)return Q;
  if(((all[s]|o)&target)!==target)return 0;
  o&=all[s]|target;
  let h=Math.imul(s,0x41c64e6d)^Math.imul(o,0x4e67c6a7);
  h^=h>>>15;h=Math.imul(h,0x7feb352d);h^=h>>>17;h&=R-1;
  if(S1[h]===s&&O1[h]===o)return V1[h];
  const v=reduce(s,o);
  S1[h]=s;O1[h]=o;V1[h]=v;return v;
 }
 function reduce(s,o){
  if((o&target)===target)return Q;
  if(((all[s]|o)&target)!==target)return 0;
  const freeTarget=target&~o;
  for(let w=freeTarget;w;w=(w-1)&freeTarget){
   const relevant=s&adjacentTarget[w];
   if(count[relevant]<count[w])return 0;
  }
  const waiting=rateMode===1&&(s&exterior)===exterior;
  let component=(s&adjacentTarget[freeTarget])|(waiting?exterior:0),done=0;
  while(component!==done){
   const b=(component^done)&-(component^done);done|=b;
   for(let w=moves[index(b)]&~o;w;w&=w-1)component|=s&inverse[index(w&-w)];
  }
  s=component;o&=all[s]|target;
  const transformsMask=orbit[s];s=best[s];
  let canon=transformsMask&1?o:2**31;
  for(let k=transformsMask&~1;k;k&=k-1){
   const t=transforms[index(k&-k)-1];
   canon=Math.min(canon,t[2][o&4095]|t[3][o>>>12]);
  }
  o=canon;
  let raw=(Math.imul(s,0x9e3779b9)^Math.imul(o,0x85ebca6b));raw^=raw>>>16;raw=Math.imul(raw,0x7feb352d);raw^=raw>>>15;
  const i=raw&(R-1);
  if(rawS[i]===s&&rawO[i]===o)return rawV[i];
  const v=solve(s,o);
  rawS[i]=s;rawO[i]=o;rawV[i]=v;
  return v;
 }
 function solve(s,o){
  // Canonical representatives for interchangeable non-target whites.
  for(let free=all[s]&~o&~target;free;free&=free-1){
   const w=free&-free,wMask=s&inverse[index(w)];
   for(let higher=o&~((w<<1)-1);higher;higher&=higher-1){
    const h=higher&-higher;
    if((s&inverse[index(h)])===wMask){o^=w|h;break;}
   }
  }
  let h=(Math.imul(s,0x9e3779b9)^Math.imul(o,0x85ebca6b));h^=h>>>16;h=Math.imul(h,0x7feb352d);h^=h>>>15;h&=hmask;
  while(keysS[h]){if(keysS[h]===s&&keysO[h]===o){hits++;return values[h];}h=(h+1)&hmask;}
  let answer=0;
  const waiting=rateMode===1&&(s&exterior)===exterior;
  const rate=waiting?8/flankIndices.length:1;
  const totalRate=count[s]+1+(waiting?8-flankIndices.length:0);
  for(let left=s;left;left&=left-1){
   const b=left&-left,i=index(b),ns=s^b;
   const free=moves[i]&~o,meaningful=free&(all[ns]|target);
   let j=privateCount[i], value=0;
   for(let m=free^meaningful;m;m&=m-1)j++;
   if(j)value=j*evaluate(ns,o);
   for(let m=meaningful;m;m&=m-1){j++;value+=evaluate(ns,o|(m&-m));}
   answer+=((b&exterior)?rate:1)*(j?choicesWeight[j]*value:12*evaluate(ns,o));
  }
  const v=Math.floor(answer/(12*totalRate));
  while(keysS[h])h=(h+1)&hmask;
  keysS[h]=s;keysO[h]=o;values[h]=v;
  if(++states>=0.8*H)throw Error("memo capacity: "+states);
  return v;
 }
 const num=evaluate(size-1,0);
 return {sites:n+1,trackedWhites:whiteId.size,symmetries:1+transforms.length,states,hits,num,Q,blockingLower:num/Q,bulkUpper:1-num/Q,patchBlockingUpper:(num+n)/Q};
}

const input=process.argv[2] ?? 'adaptive17';
const systems={
  control:{flanks:[],power:20,mode:0,expected:11990997},
  fixed17:{flanks:[0,1,2,3],power:24,mode:0,expected:14773971},
  adaptive15:{flanks:[0,2],power:23,mode:1,expected:13869880},
  adaptive17:{flanks:[0,1,2,3],power:25,mode:1,expected:15190169},
};
const system=systems[input];
if(!system)throw new Error('Expected control, fixed17, adaptive15, or adaptive17');
const result=upperPatch(system.flanks,system.power,system.mode);
if(result.num!==system.expected)throw new Error('Directed blocking bound mismatch');
console.log(result);
