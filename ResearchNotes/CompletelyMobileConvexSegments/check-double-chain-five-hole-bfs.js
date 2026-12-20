function explore(n,p,maxStates=200000){
 const M=10000000, pts=Array.from({length:p},(_,i)=>[2*i,M+4*i*i]).concat(Array.from({length:n-p},(_,i)=>[2*i+1,-M-(2*i+1)**2]).reverse());
 const S=pts.map((_,i)=>[i,(i+1)%n]);const N=n*(n-1)/2;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(j!==i+1&&!(i===0&&j===n-1))S.push([i,j]);
 const orient=(a,b,c)=>{const [x,y]=pts[a],[u,v]=pts[b],[r,s]=pts[c];return Math.sign((u-x)*(s-y)-(v-y)*(r-x));};
 const bit=Array.from({length:N},(_,i)=>1n<<BigInt(i)),full=(1n<<BigInt(N))-1n;
 const D=S.map(([i,j])=>S.reduce((m,[k,l],b)=>i!==k&&i!==l&&j!==k&&j!==l&&!(orient(i,j,k)*orient(i,j,l)<0&&orient(k,l,i)*orient(k,l,j)<0)?m|bit[b]:m,0n));
 // For each intersecting pair, some hole must either be one of them or miss both.
 const C=[];for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(!(D[a]&bit[b]))C.push(bit[a]|bit[b]|(D[a]&D[b]));
 C.sort((a,b)=>a.toString(2).replace(/0/g,"").length-b.toString(2).replace(/0/g,"").length);
 const start=[0,2,4,6,8], mask=start.reduce((m,i)=>m|bit[i],0n);
 const label=Uint8Array.from({length:N},(_,i)=>mask&bit[i]?255:i);
 if(!C.every(c=>c&mask))throw Error("bad initial state");
 const states=[{mask,H:start,L:label}],map=new Map([[mask,0]]);
 const root=Uint8Array.from({length:N},(_,i)=>i), find=x=>root[x]===x?x:root[x]=find(root[x]);let unions=0;
 function union(x,y){if(x===255||y===255)throw Error("labels");x=find(x);y=find(y);if(x!==y){root[x]=y;unions++;}}
 const cache=new Map();function candidates(F){if(cache.has(F))return cache.get(F);let valid=full^F;for(const c of C)if(!(c&F)){valid&=c;if(!valid)break;}cache.set(F,valid);return valid;}
 let visited=0n,edges=0;
 for(let q=0;q<states.length&&q<maxStates;q++){
  const {mask,H,L}=states[q];for(let j=0;j<H.length;j++){
   const h=H[j],F=mask^bit[h], allowable=candidates(F)&D[h];
   for(let x=0;x<N;x++)if(allowable&bit[x]){
    visited|=bit[h];edges++;
    const M=F|bit[x];let idx=map.get(M);
    if(idx===undefined){
     if(states.length>=maxStates)continue;
     let L2=L.slice(),H2=H.slice();L2[h]=L2[x];L2[x]=255;H2[j]=x;map.set(M,states.length);states.push({mask:M,H:H2,L:L2});
    } else {
     const L2=states[idx].L;
     for(let u=0;u<N;u++)if(!(M&bit[u]))union(u===h?L[x]:L[u],L2[u]);
    }
   }
  }
  if(unions===N-6&&(visited&start.reduce((m,i)=>m|bit[i],0n))===start.reduce((m,i)=>m|bit[i],0n))return {n,p,success:true,states:states.length,processed:q+1,unions,edges,cache:cache.size};
 }
 return {n,p,success:false,states:states.length,unions,edges,cache:cache.size,limit:states.length>=maxStates};
}
for(let n=14;n<=16;n++){const r=explore(n,1,100000);if(!r.success)throw Error(JSON.stringify(r));console.log(JSON.stringify(r));}
