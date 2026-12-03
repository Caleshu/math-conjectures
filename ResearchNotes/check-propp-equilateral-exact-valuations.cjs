'use strict';

function pfaffian(matrix){
 const a=matrix.map(r=>r.slice());
 let previous=1n, sign=1n;
 for(let k=0;k<a.length;k+=2){
  let p=k+1;
  while(p<a.length&&a[k][p]===0n)p++;
  if(p===a.length)return 0n;
  if(p!==k+1){
   [a[p],a[k+1]]=[a[k+1],a[p]];
   for(const row of a)[row[p],row[k+1]]=[row[k+1],row[p]];
   sign=-sign;
  }
  const pivot=a[k][k+1];
  for(let i=k+2;i<a.length;i++)for(let j=i+1;j<a.length;j++){
   const numerator=pivot*a[i][j]-a[k][i]*a[k+1][j]+a[k][j]*a[k+1][i];
   if(numerator%previous!==0n)throw Error("non-exact division");
   a[i][j]=numerator/previous;
   a[j][i]=-a[i][j];
  }
  previous=pivot;
 }
 return sign*previous;
}
function boundary(n){
 const a=Array.from({length:n},()=>Array(n).fill(0n));
 let row=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1n:0n));
 while(row.length>1){
  for(let k=0;k+1<row.length;k++){
   const x=row[k],y=row[k+1];
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    a[i][j]+=x[i]*y[j]-y[i]*x[j];
    a[j][i]=-a[i][j];
   }
  }
  row=row.slice(1).map((v,j)=>v.map((x,i)=>x+row[j][i]));
 }
 return a;
}
function v2(x){let p=0;while(x!==0n&&(x&1n)===0n){x>>=1n;p++;}return p;}
function signedGraph(n){
 const N=n*n, a=Array.from({length:N},()=>Array(N).fill(0n));
 const id=(r,j)=>r*(r+1)/2+j;
 let center=n*(n+1)/2;
 function edge(x,y){if(a[x][y]!==0n)throw Error("duplicate edge");a[x][y]=1n;a[y][x]=-1n;}
 for(let r=0;r<n-1;r++)for(let j=0;j<=r;j++){
  const top=id(r,j), left=id(r+1,j), right=id(r+1,j+1), c=center++;
  edge(left,top); edge(top,right); edge(left,right);
  edge(top,c); edge(c,left); edge(c,right);
 }
 return a;
}
function nextBoundary(a,mask){
 const n=a.length+1;
 const b=Array.from({length:n},()=>new Uint32Array(n));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const x=(a[i-1]?.[j-1]??0)+(a[i-1]?.[j]??0)+(a[i]?.[j-1]??0)+(a[i]?.[j]??0)+Number(j===i+1);
  b[i][j]=x&mask;
  b[j][i]=(-x)&mask;
 }
 return b;
}
function valuation(matrix,bits){
 const a=matrix.map(r=>r.slice());
 const mask=(1<<bits)-1;
 let total=0, largest=0;
 function swap(i,j){
  if(i===j)return;
  [a[i],a[j]]=[a[j],a[i]];
  for(const row of a)[row[i],row[j]]=[row[j],row[i]];
 }
 for(let k=0;k<a.length;k+=2){
  let i0=-1,j0=-1,s=bits;
  outer: for(let i=k;i<a.length;i++)for(let j=i+1;j<a.length;j++){
   const w=a[i][j];
   if(!w)continue;
   const v=31-Math.clz32(w&-w);
   if(v<s){i0=i;j0=j;s=v;if(v===0)break outer;}
  }
  if(i0<0)throw Error("additional precision required");
  swap(i0,k);swap(j0,k+1);
  const p=a[k][k+1]>>s;
  let inverse=1;
  for(let b=1;b<bits;b*=2)inverse=Math.imul(inverse,2-Math.imul(p,inverse))&mask;
  for(let i=k+2;i<a.length;i++){
   const x=Math.imul(a[k][i]>>s,inverse),y=Math.imul(a[k+1][i]>>s,inverse);
   for(let j=i+1;j<a.length;j++){
    const q=a[i][j]-Math.imul(x,a[k+1][j])+Math.imul(y,a[k][j]);
    a[i][j]=q&mask;a[j][i]=(-q)&mask;
   }
  }
  total+=s;largest=Math.max(largest,s);
 }
 return [total,largest];
}
function check(){
 const abs=x=>x<0n?-x:x;
 let direct=0;
 for(let n=2;n<=12;n+=2){
  const full=abs(pfaffian(signedGraph(n)));
  const compressed=3n**BigInt(n/2)*abs(pfaffian(boundary(n)));
  if(full!==compressed)throw Error("full comparison failed: "+n);
  direct++;
 }
 let mat=[new Uint32Array(1)];
 let ranks=[];
 for(let n=2;n<=1026;n++){
  mat=nextBoundary(mat,65535);
  if(n%2===0 && n<=34 && valuation(mat,16)[0]!==v2(pfaffian(boundary(n))))throw Error("small valuation mismatch");
  if((n&(n-1))===0 || (n>3 && ((n-2)&(n-3))===0)){
   const [val,largest]=valuation(mat,16);
   if((n&(n-1))===0){
    const r=Math.log2(n), s=(n+(r%2?1:-1))/3;
    if(val!==(n-2*s)/2)throw Error("power check: "+n);
   }
   if(n>3&&((n-2)&(n-3))===0){
    const q=n-2, r=Math.log2(q), s=(q+(r%2?1:-1))/3;
    const want=q===4?5:(q+1-s)/2;
    if(val!==want)throw Error("power plus two check: "+n);
   }
   ranks.push([n,val,largest]);
  }
 }
 return {direct,ranks};
}

console.log(check());
