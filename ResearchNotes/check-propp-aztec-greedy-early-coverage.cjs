function coefficients(maxDegree=5) {
 const core=[], shell=[];
 for(let x=-(maxDegree-3);x<=maxDegree-3;x++)for(let y=-(maxDegree-3);y<=maxDegree-3;y++)if(x||y){
  const r=Math.max(Math.abs(x),Math.abs(y));
  if(r===1)core.push([x,y]);
  else if(r<=maxDegree-3)shell.push([x,y]);
 }
 const adjacent=([x,y],[a,b])=>Math.abs(x-a)<=1&&Math.abs(y-b)<=1;
 const sets=(array,k)=>{const out=[];function visit(start,chosen){if(chosen.length===k){out.push(chosen);return;}for(let i=start;i<=array.length-(k-chosen.length);i++)visit(i+1,chosen.concat([array[i]]));}visit(0,[]);return out};
 const den=[1];for(let k=1;k<=maxDegree;k++)den[k]=den[k-1]*12*k;
 const cached=new Map();
 function weight(sites){
  if(sites.length<4||sites.filter(([x,y])=>Math.max(Math.abs(x),Math.abs(y))===1).length<4)return 0;
  let key;
  for(let swap=0;swap<2;swap++)for(const a of [-1,1])for(const b of [-1,1]){
   const image=sites.map(([x,y])=>swap?[a*y,b*x]:[a*x,b*y]).map(pt=>pt.join(",")).sort().join(";");
   if(key===undefined||image<key)key=image;
  }
  if(cached.has(key))return cached.get(key);
  const whites=new Map([["-1,-1",0],["-1,0",1],["0,-1",2],["0,0",3]]);
  const id=(x,y)=>{const w=x+","+y;if(!whites.has(w))whites.set(w,whites.size);return 1<<whites.get(w);};
  const options=sites.map(([x,y])=>id(x-1,y-1)|id(x-1,y)|id(x,y-1)|id(x,y));
  const memo=new Map(), pack=2**whites.size, index=b=>31-Math.clz32(b);
  const masks=new Uint8Array(1<<sites.length), available=new Int32Array(masks.length);
  for(let b=1;b<masks.length;b++){masks[b]=1+masks[b&(b-1)];available[b]=available[b&(b-1)]|options[index(b&-b)];}
  function evaluate(s,o){
   const k=masks[s];
   if((o&15)===15)return den[k];
   if((available[s]|o) % 16!==15 || k<4-masks[o&15])return 0;
   o&=available[s]|15;
   const m=s*pack+o;
   if(memo.has(m))return memo.get(m);
   let answer=0;
   for(let left=s;left;left&=left-1){
    const b=left&-left, next=s^b;let value=0,choices=options[index(b)]&~o,j=0;
    if(!choices)answer+=12*evaluate(next,o);
    else{for(;choices;choices&=choices-1){j++;value+=evaluate(next,o|(choices&-choices));}answer+=(12/j)*value;}
   }
   memo.set(m,answer);return answer;
  }
  const ans=evaluate((1<<sites.length)-1,0);
  cached.set(key,ans);return ans;
 }
 const coeff=[];
 for (let k=4;k<=maxDegree;k++){
  let numerator=0n,subsets=0,nonzero=0;
  for(let j=4;j<=k;j++)for(const inner of sets(core,j)){
   // At most k-4 exterior sites can participate, and each is connected to the inner set.
   const outer=shell.filter(([x,y])=>Math.max(Math.abs(x),Math.abs(y))<=1+(k-j));
   for(const extra of sets(outer,k-j)){
    let connected=inner.slice();
    for(let a=0;a<extra.length;a++)for(const v of extra)if(!connected.includes(v)&&connected.some(w=>adjacent(v,w)))connected.push(v);
    if(connected.length!==k)continue;
    const sites=inner.concat(extra);let difference=0;
    for(let mask=0;mask<1<<k;mask++){
     const subset=sites.filter((_,i)=>(mask>>i)&1),r=subset.length;
     if(r<4)continue;
     const w=weight(subset)*(den[k]/den[r]);difference+=(k-r)%2?-w:w;
    }
    subsets++;nonzero+=+(difference!==0);numerator+=BigInt(difference);
   }
  }
  coeff.push({degree:k,numerator:String(numerator),denominator:den[k],subsets,nonzero,cached:cached.size,value:Number(numerator)/den[k]});
 }
 return coeff;
}
const degree = Number(process.argv[2] ?? 7);
if (!Number.isInteger(degree) || degree < 4 || degree > 7) {
  throw new Error('Expected a maximum degree from 4 through 7');
}
const expected = ['129000', '4346352', '172188264', '1779900192'];
for (const result of coefficients(degree)) {
  if (result.numerator !== expected[result.degree - 4]) {
    throw new Error('Coefficient mismatch at degree ' + result.degree);
  }
  console.log(result);
}
