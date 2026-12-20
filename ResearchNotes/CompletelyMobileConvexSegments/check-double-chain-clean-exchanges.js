// Finite positive certificates by clean-matching reconfiguration and three-slide exchanges.
// Coordinates are integral and all relevant determinants are exact JS integers.
function verify(n,p) {
 const M=10000000, pts=Array.from({length:p},(_,i)=>[2*i,M+4*i*i]).concat(Array.from({length:n-p},(_,i)=>[2*i+1,-M-(2*i+1)**2]).reverse());
 const S=pts.map((_,i)=>[i,(i+1)%n]);const N=n*(n-1)/2;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(j!==i+1&&!(i===0&&j===n-1))S.push([i,j]);
 const orient=(a,b,c)=>{const [x,y]=pts[a],[u,v]=pts[b],[r,s]=pts[c];return Math.sign((u-x)*(s-y)-(v-y)*(r-x));};
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)if(!orient(i,j,k))throw Error("collinear");
 // Verify cup, cap and cross-chain separation in left-to-right order.
 for(let i=0;i<p;i++)for(let j=i+1;j<p;j++)for(let k=0;k<n;k++)if(k!==i&&k!==j){
   const want=k>=p||i<k&&k<j?-1:1;
   if(orient(i,j,k)!==want)throw Error("upper chain");
 }
 for(let i=p;i<n;i++)for(let j=i+1;j<n;j++)for(let k=0;k<n;k++)if(k!==i&&k!==j){
   // lower points are indexed right-to-left, so reverse the directed chord.
   const want=k<p||i<k&&k<j?1:-1;
   if(orient(j,i,k)!==want)throw Error("lower chain");
 }
 const meet=(s,t)=>{const [i,j]=s,[k,l]=t;return i===k||i===l||j===k||j===l||(orient(i,j,k)*orient(i,j,l)<0&&orient(k,l,i)*orient(k,l,j)<0)};
 const A=S.map(s=>S.map(t=>meet(s,t)));
 const id=new Map(S.map(([a,b],i)=>[Math.min(a,b)*n+Math.max(a,b),i]));
 const get=(a,b)=>id.get(Math.min(a,b)*n+Math.max(a,b));
 const NB=S.slice(0,n).map((e,i)=>1<<i|1<<((i+n-1)%n)|1<<((i+1)%n));
 const forb=m=>NB.reduce((s,b,i)=>m&1<<i?s|b:s,0);
 const start=0b101010101;const holeList=m=>Array.from({length:n},(_,i)=>i).filter(i=>m&1<<i);
 const initialLabels=Array.from({length:N},(_,i)=>i<n&&(start&1<<i)?-1:i);
 const states=[{mask:start,L:initialLabels}], known=new Set([start]);
 const root=Array.from({length:N},(_,i)=>i), find=x=>root[x]===x?x:root[x]=find(root[x]);let unions=0,checkCount=0;
 function union(x,y){x=find(x);y=find(y);if(x!==y){root[x]=y;unions++;}}
 // Verify every chosen intermediate exchange state using ALL intersecting occupied pairs.
 function check(H){checkCount++;for(let u=0;u<N;u++)if(!H.includes(u))for(let v=u+1;v<N;v++)if(!H.includes(v)&&A[u][v]&&!H.some(h=>!A[u][h]&&!A[v][h]))throw Error(JSON.stringify({n,p,H,u,v}));}
 const cache=new Map();function candidates(F){
  const key=F.reduce((m,i)=>m|1<<i,0);if(cache.has(key))return cache.get(key);
  let pairs=[];for(let m=0;m<16;m++){const [a,b,c,d]=F.map((e,i)=>S[e][m>>i&1]);for(let [s,t] of [[get(a,b),get(c,d)],[get(a,c),get(b,d)],[get(a,d),get(b,c)]])if(A[s][t])pairs.push([s,t]);}
  const out=[];for(let x=0;x<N;x++)if(!F.includes(x)&&pairs.every(([s,t])=>s===x||t===x||!A[x][s]&&!A[x][t]))out.push(x);
  cache.set(key,out);return out;
 }
 check(holeList(start));
 for(let q=0;q<states.length;q++){
  let {mask,L}=states[q],holes=holeList(mask),f=forb(mask);
  // Every newly encountered state is a matching of clean edges. The label array
  // records a real sequence of legal slides from the initial configuration.
  for(let a of holes)for(let b=0;b<n;b++)if(!(f&1<<b)){
   let M=mask^1<<a^1<<b;if(!known.has(M)){if(A[a][b])throw Error("bad transfer");
    let L2=L.slice();L2[a]=L2[b];L2[b]=-1;known.add(M);states.push({mask:M,L:L2});}
  }
  for(let a of holes){const F=holes.filter(i=>i!==a), z=candidates(F).filter(x=>L[x]>=0&&!A[x][a]);
   for(let i=0;i<z.length;i++)for(let j=i+1;j<z.length;j++)if(!A[z[i]][z[j]]&&find(L[z[i]])!==find(L[z[j]])){
    // x->a, y->x, a->y restores holes and swaps original labels.
    check(F.concat(z[i]));check(F.concat(z[j]));union(L[z[i]],L[z[j]]);
    if(unions===N-6){const g=Array.from({length:n},(_,i)=>i).find(i=>!(forb(start)&1<<i));if(g===undefined)throw Error("no spare");for(const h of holeList(start))check(holeList(start).filter(i=>i!==h).concat(g));return {n,p,robots:N-5,states:states.length,processed:q+1,unions,checkCount};}
   }
  }
 }
 throw Error(JSON.stringify({n,p,unions,states:states.length}));
}
for(let n=12;n<=18;n++)for(let p=n>=17?1:2;p<=n/2;p++)console.log(JSON.stringify(verify(n,p)));
