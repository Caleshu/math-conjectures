'use strict';
// Run with node. Verifies the finite exclusion in the companion proof.
{
// Check necessary conditions for an extension of a nine-colouring from 511 to 1023 vertices.
const A=[1,2,4,8,16,32,64,128,256], B=Array(9).fill(0);
let nodes=0, vectors=0,pairSurvivors=0;
const near=[];
function finish(){
 vectors++;
 const edges=A.map(()=>A.map(()=>0)), residual=A.map((a,i)=>a*B[i]);
 for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
  const T=2*B[i]*B[j], l=Math.max(0,T-A[j]*B[i]), u=Math.min(T,A[i]*B[j]);
  if(l>u)return;
  residual[i]-=l;residual[j]-=T-u;edges[i][j]=u-l;
 }
 pairSurvivors++;
 for(let mask=1;mask<512;mask++){
  let need=0, budget=0;
  for(let i=0;i<9;i++)if(mask>>i&1){
   budget+=residual[i];
   for(let j=i+1;j<9;j++)if(mask>>j&1)need+=edges[i][j];
  }
  if(need>budget){near.push({B:[...B],mask,need,budget});return;}
 }
 throw Error('Not excluded: '+B);
}
function visit(i,s,q,limits){
 nodes++;
 if(i===9){if(s===0&&q===0)finish();return;}
 const [l,u]=limits[i];
 let lS=0,uS=0,lQ=0,uQ=0;
 for(let j=i+1;j<9;j++){const [x,y]=limits[j];lS+=x;uS+=y;lQ+=x*(x+A[j]);uQ+=y*(y+A[j]);}
 for(let x=Math.max(l,s-uS);x<=Math.min(u,s-lS);x++){
  const r=q-x*(x+A[i]);if(r<lQ||r>uQ)continue;
  B[i]=x;visit(i+1,s-x,r,limits);
 }
}
for(let mask=1;mask<511;mask++){
 const present=A.map((_,i)=>!!(mask>>i&1)),missing=A.reduce((r,x,i)=>r+(present[i]?0:x),0);
 const limits=present.map((f,i)=>!f?[0,0]:[
  1+Math.floor(missing/2),
  Math.min(128,...A.map((a,j)=>present[j]&&i!==j?Math.floor((A[i]+a)/2):128))
 ]);
 if(limits.every(([x,y])=>x<=y))visit(0,256,65536,limits);
}
if(vectors!==49||near.length!==49)throw Error('bad accounting');
console.log('With an omitted colour:', {nodes,vectors,excludedByCuts:near.length});
}
{
const A=[1,2,4,8,16,32,64,128,256], W=Array(9).fill(0);
let nodes=0, leaves=0, passes=0;
function check(){
 leaves++;
 const r=A.map((a,i)=>a*W[i]),E=A.map(()=>A.map(()=>0));
 for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
   const T=W[i]*W[j], x=A[i]*(W[j]%2), y=A[j]*(W[i]%2);
   if((T-x-y)%2!==0)return;
   let l=Math.max(x,T-A[j]*W[i]); l+=(l-x)%2;
   let h=Math.min(A[i]*W[j],T-y); h-=((h-x)%2+2)%2;
   if(l>h)return;
   E[i][j]=h-l;r[i]-=l;r[j]-=T-h;
 }
 if(r.some(x=>x<0||x%2))return;
 for(let m=1;m<512;m++){
  let e=0,t=0;
  for(let i=0;i<9;i++)if(m>>i&1){t+=r[i];for(let j=i+1;j<9;j++)if(m>>j&1)e+=E[i][j];}
  if(e>t)return;
 }
 passes++;throw Error('Not excluded: '+W);
}
for(const last of [254,255,256]){
 const L=A.map((a,i)=>i===8?last:257-last),U=A.map((a,i)=>i===8?last:a+(i?1:2));
 function run(i,s,q){
  nodes++;
  if(i===9){if(s===0&&q===0)check();return;}
  let sl=0,sh=0,ql=0,qh=0;for(let j=i+1;j<9;j++){
   sl+=L[j];sh+=U[j];ql+=L[j]*(L[j]+2*A[j]);qh+=U[j]*(U[j]+2*A[j]);}
  for(let x=Math.max(L[i],s-sh);x<=Math.min(U[i],s-sl);x++){
   const z=q-x*(x+2*A[i]);if(z<ql||z>qh)continue;
   W[i]=x;run(i+1,s-x,z);
  }
 }run(0,512,512**2);
}if(leaves!==6||passes!==0)throw Error('bad accounting');
console.log('With all colours present:', {nodes,leaves,passes});
}
