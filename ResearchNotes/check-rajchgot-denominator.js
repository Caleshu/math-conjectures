'use strict';
const assert=(b,msg)=>{if(!b)throw Error(msg)};
function stats(p){
 const n=p.length,L=Array(n).fill(1),G=p.slice();
 let raj=0,inv=0,maj=0;
 for(let a=n-1;a>=0;a--){
  if(a<n-1&&p[a]>p[a+1])maj+=a+1;
  for(let b=a+1;b<n;b++)if(p[a]>p[b])inv++;else{
   if(1+L[b]>L[a]){L[a]=1+L[b];G[a]=G[b]}
   else if(1+L[b]===L[a])G[a]=Math.min(G[a],G[b]);
  }
  raj+=n-a-L[a];
 }
 return {I:raj-inv,J:raj-maj,G};
}
const append=(p,k)=>[...p.map(v=>v+(v>=k?1:0)),k];
function costs(p,k,q=stats(p)){
 let n=p.length;if(k<=p[n-1])return [k-1,0];
 let e=0;for(let a=0;a<n;a++)if(p[a]<k&&q.G[a]>=k)e++;
 return [e,e+n+1-k];
}
function direct(i,j,M,N){
 let counts=Array(M+1).fill(0n),prefixes=[],checked=0;
 function visit(p,q){
  let n=p.length;if(q.I===i&&q.J===j)counts[n]++;
  if(n===N)prefixes.push([p,q]);
  if(n===M)return;
  for(let k=1;k<=n+1;k++){
   let [a,b]=costs(p,k,q);if(q.I+a>i||q.J+b>j)continue;
   let z=append(p,k),r=stats(z);checked++;
   assert(r.I===q.I+a&&r.J===q.J+b,'insertion lemma');
   visit(z,r);
  }
 }
 visit([1],stats([1]));return {counts,prefixes,checked}
}
function grammar(i,j,M,N,prefixes,base){
 const result=Array(M+1).fill(0n);for(let n=1;n<N&&n<=M;n++)result[n]=base[n];
 const B=2*i+2;
 const conv=(a,b)=>{let c=Array(M+1).fill(0n);for(let n=0;n<=M;n++)if(a[n])for(let k=0;k<=M-n;k++)if(b[k])c[n+k]+=a[n]*b[k];return c};
 const shift=(a,t)=>Array.from({length:M+1},(_,n)=>n<t?0n:a[n-t]);
 const free=Array.from({length:M+1},(_,n)=>2n**BigInt(n));
 function suffix(I,J,last,w){
  if(J!==j)return;
  function rec(rem,l,a){if(rem===0){let z=conv(a,free);for(let n=0;n<=M;n++)result[n]+=z[n];return}
   for(let k=2;k<=rem+1;k++){let b=Array.from({length:M+1},(_,n)=>n===0?BigInt(l>=k):2n**BigInt(n-1));rec(rem-k+1,k,shift(conv(a,b),1))}
  }rec(i-I,last,w)
 }
 for(let [p,q] of prefixes){
  let w=Array(M+1).fill(0n);w[N]=1n;
  suffix(q.I,q.J,p.at(-1),w); // no nonfree upper after cutoff
  function rec(z,r,w){
   for(let k=2;k<=i-r.I+1;k++)if(k<=z.at(-1)){
    let zz=append(z,k),rr=stats(zz);rec(zz,rr,shift(w,1))
   }
   for(let t=1;t<=j-r.J;t++)for(let ell=0;ell<=B;ell++){
    let zz=z.slice();for(let x=0;x<ell;x++)zz=append(zz,1);
    let k=zz.length+1-t;if(k<=zz.at(-1))continue;
    let v=append(zz,k),rr=stats(v);if(rr.I>i||rr.J>j)continue;
    let ww=shift(w,ell+1);if(ell===B){let s=0n;ww=ww.map(c=>(s+=c))}
    // Stop prefix precisely here, the last upper insertion, or continue to another.
    suffix(rr.I,rr.J,v.at(-1),ww);rec(v,rr,ww);
   }
  }
  rec(p,q,w)
 }
 return result;
}
let cases=[];
for(let i=0;i<=2;i++)for(let j=0;j<=2;j++){
 const M=12,N=2*i+j+2,{counts,prefixes,checked}=direct(i,j,M,N);
 const rational=grammar(i,j,M,N,prefixes,counts);
 assert(rational.every((v,n)=>v===counts[n]),'grammar '+i+','+j+': '+rational+' versus '+counts);
 cases.push({i,j,counts:counts.map(String),prefixes:prefixes.length,checked});
}
console.log(cases);
