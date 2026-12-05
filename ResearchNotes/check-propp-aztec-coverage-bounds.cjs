function makePatch() {
  const whites=new Map([["0,0",0]]);
  const black=[];
  const id=(x,y)=>{
    const key=x+","+y;
    if(!whites.has(key))whites.set(key,whites.size);
    return 1<<whites.get(key);
  };
  for(let x=-1;x<=2;x++)for(let y=-1;y<=2;y++){
    if ((x===-1||x===2) && (y===-1||y===2)) continue;
    black.push(id(x-1,y-1)|id(x-1,y)|id(x,y-1)|id(x,y));
  }
  return {black,width:whites.size};
}
function exact({black,width}) {
  const n=black.length, size=1<<n, full=size-1, mask=Array(width).fill(0);
  for(let b=0;b<n;b++)for(let j=0;j<width;j++)if((black[b]>>j)&1)mask[j]|=1<<b;
  const log=x=>31-Math.clz32(x);
  const all=Array(size).fill(0), count=new Uint8Array(size);
  for(let i=1;i<size;i++){
    const low=i&-i, rem=i^low;
    all[i]=all[rem]|black[log(low)];
    count[i]=count[rem]+1;
  }
  function component(s,occ){
    let active=s&mask[0],done=0;
    while(active!==done){
      const diff=active^done, b=diff&-diff;
      done|=b;
      let options=black[log(b)]&~occ;
      while(options){
        const w=options&-options;options^=w;
        active|=s&mask[log(w)];
      }
    }
    return active;
  }
  const den=[1n], ratios=[], scale=[0n,12n,6n,4n,3n], memo=new Map();
  for(let k=1;k<=n;k++)den[k]=den[k-1]*12n*BigInt(k);
  for(let k=0;k<n;k++)ratios.push(den.slice(0,k+1).map(d=>den[k]/d));
  function solve(s,o){
    if(!s)return 0n;
    o&=all[s];
    const key=s*2**width+o,cached=memo.get(key);
    if(cached!==undefined)return cached;
    const k=count[s]-1; let left=s,value=0n;
    while(left){
      const b=left&-left;left^=b;
      let free=black[log(b)]&~o;
      const next=s^b;
      if(!free){
        const m=component(next,o);
        if(m)value+=12n*ratios[k][count[m]]*solve(m,o);
      }else{
        let j=0, subtotal=0n;
        while(free){
          const w=free&-free;free^=w;j++;
          if(w===1)subtotal+=den[k];
          else {
            const moved=o|w,m=component(next,moved);
            if(m)subtotal+=ratios[k][count[m]]*solve(m,moved);
          }
        }
        value+=scale[j]*subtotal;
      }
    }
    memo.set(key,value);
    return value;
  }
  const s=component(full,0), numerator=solve(s,0), denominator=den[count[s]];
  let d=denominator,t=numerator;
  while(t){const r=d%t;d=t;t=r;}
  return {states:memo.size,numerator:String(numerator/d),denominator:String(denominator/d),value:Number(numerator)/Number(denominator)};
}
const lower=exact(makePatch());
if(lower.numerator!=="19224149747291921431"||lower.denominator!=="22243887398309068800")throw Error("lower patch");
console.log({lower});


function blockingPatch() {
  const whites=new Map(),black=[],sites=[[0,0]];
  for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)if(x||y)sites.push([x,y]);
  sites.push([-2,0],[2,0],[0,-2],[0,2]);
  function id(x,y){const s=x+","+y;if(!whites.has(s))whites.set(s,whites.size);return 1<<whites.get(s);}
  for(const [x,y] of sites)black.push(id(x-1,y-1)|id(x-1,y)|id(x,y-1)|id(x,y));
  return {black,width:whites.size};
}
function failure({black,width}) {
  const n=black.length, size=1<<n,target=black[0],mask=Array(width).fill(0);
  const log=x=>31-Math.clz32(x), all=Array(size).fill(0), count=new Uint8Array(size);
  for(let b=0;b<n;b++)for(let j=0;j<width;j++)if((black[b]>>j)&1)mask[j]|=1<<b;
  for(let i=1;i<size;i++){
    const low=i&-i, rem=i^low;
    all[i]=all[rem]|black[log(low)];count[i]=count[rem]+1;
  }
  function component(s,o){
    let w=target&~o,active=1,done=1;
    while(w){
      const l=w&-w;w^=l;
      const b=s&mask[log(l)]&~1;
      if(!b)return 0;
      active|=b;
    }
    while(active!==done){
      const diff=active^done,b=diff&-diff;
      done|=b;
      let options=black[log(b)]&~o;
      while(options){const l=options&-options;options^=l;active|=s&mask[log(l)];}
    }
    return active;
  }
  const den=[1n],ratios=[],scale=[0n,12n,6n,4n,3n],memo=new Map(),pack=2**width;
  for(let k=1;k<=n;k++)den[k]=den[k-1]*12n*BigInt(k);
  for(let k=0;k<n;k++)ratios.push(den.slice(0,k+1).map(d=>den[k]/d));
  function solve(s,o){
    if(s===0)return 0n;
    if((o&target)===target)return den[count[s]];
    o&=all[s];
    const key=s*pack+o,cached=memo.get(key);
    if(cached!==undefined)return cached;
    const k=count[s]-1;
    let left=s&~1,value=0n; // When the target black arrives now, it succeeds.
    while(left){
      const b=left&-left;left^=b;
      let free=black[log(b)]&~o;
      const next=s^b;
      if(!free){
        const m=component(next,o);
        if(m)value+=12n*ratios[k][count[m]]*solve(m,o);
      }else{
        let j=0,subtotal=0n;
        while(free){
          const w=free&-free;free^=w;j++;
          const moved=o|w,m=component(next,moved);
          if(m)subtotal+=ratios[k][count[m]]*solve(m,moved);
        }
        value+=scale[j]*subtotal;
      }
    }
    memo.set(key,value);return value;
  }
  const s=component(size-1,0), numerator=solve(s,0), denominator=den[count[s]];
  let d=denominator,t=numerator;
  while(t){const r=d%t;d=t;t=r;}
  return {n,width,states:memo.size, numerator:String(numerator/d),denominator:String(denominator/d),failure:Number(numerator)/Number(denominator)};
}
const blocked=failure(blockingPatch());
if(blocked.numerator!=="25834469569597429711"||blocked.denominator!=="578341072356035788800")throw Error("upper patch");
console.log({blocked});
