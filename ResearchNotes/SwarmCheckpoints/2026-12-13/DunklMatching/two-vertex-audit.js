// Direct, full squarefree row ranks with arbitrary-precision integer arithmetic.
// The count named special illustrates the failure of extrapolation to j=n/2.
const check=N=>{
let checked=0,comparisons=0,special=0,last=0;
function choose(n,k){if(k<0||k>n)return 0;let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return x}
const D=(n,k)=>choose(n,k)-choose(n,k-1);
function rank(n,m,adj,k){
 const piv=new Map(),C=D(n,k);
 function insert(w){
   w.sort((a,b)=>a[0]-b[0]);
   while(w.length){
    let r=w[0][0],z=piv.get(r);
    if(!z){piv.set(r,w);break;}
    let u=1,v=1,m=z[0][1],d=w[0][1],a=[],g=0n;
    while(u<w.length||v<z.length){
     let x=u<w.length?w[u][0]:1<<30,y=v<z.length?z[v][0]:1<<30;
     let l=Math.min(x,y),c=0n;
     if(l===x)c+=m*w[u++][1];if(l===y)c-=d*z[v++][1];
     if(c!==0n){let b=c<0n?-c:c;while(g!==1n&&b!==0n)[g,b]=[b,g%b];a.push([l,c]);}
    }
    if(g>1n)for(let z of a)z[1]/=g;
    w=a;
   }
 }
 function rec(T,q,w){
   if(!q){insert(w);return}
   if(T.length<2*q)return;
   for(let i=0;i+2*q<=T.length;i++)for(let j=i+1;j<T.length;j++){
     let l=T[i],r=T[j];if(!adj(l,r))continue;
     rec(T.slice(i+1).filter(x=>x!==r),q-1,w.flatMap(([m,v])=>[[m|(1<<l),v],[m|(1<<r),-v]]));
     if(piv.size===C)return;
   }
 }
 rec(Array.from({length:n},(_,i)=>i),k,[[0,1n]]);
 return piv.size;
}
for(let n=4;n<=N;n++){
 let m=n-2;
 for(let e=0;e<=1;e++)for(let a=0;a<=m;a++)for(let b=a;b<=m;b++)for(let z=Math.max(0,a+b-m);z<=a;z++){
   if(!a&&!e||!b)continue;
   let A=a+e+1,B=b+e+1,c=a+b-z+2,r=z+e;
   let adj=(x,y)=>y<m||y===m&&x<a||y===m+1&&(x===m?e===1:x<z||x>=a&&x<a+b-z);
   let H=[1,n-1];
   for(let j=2;j<=n/2;j++){
     let w=rank(n,m,adj,j);H.push(w);
     let d=D(n,j)-D(n-A,j-A)-D(n-B,j-B)-r*D(n-c+1,j-c+1)+(r+1)*D(n-c,j-c);
     if(2*j<n){
      comparisons++;
      if(d!==w)throw Error(JSON.stringify({n,j,a,b,z,e,A,B,c,r,d,w}));
     }else {last++;if(d!==w)special++;}
   }
   for(let j=1;j+1<H.length;j++)if(j*(n-1-j)*H[j]**2<(j+1)*(n-j)*H[j-1]*H[j+1])throw Error(JSON.stringify({n,j,a,b,z,e,H}));
   checked++;
 }
}
return {checked,comparisons,last,special};
};
console.log(check(10));
