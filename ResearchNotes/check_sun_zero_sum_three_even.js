// Replay the small-modulus cases in the exactly-three-even proof.
// Run with Node.js. All arithmetic is exact (small integers).
"use strict";
{
let count=0;
for(let r=0;r<16;r++){
 const a=[2,2,2,1+2*(r&1),1+2*(r>>1&1),1+2*(r>>2&1),1+2*(r>>3&1)];
 const L=[];
 for(let s=0;s<128;s++){
  let n=0,t=0;for(let j=0;j<7;j++)if(s>>j&1){n++;t+=a[j];}
  if((n===4||n===5)&&t%4===0)L.push([s,t]);
 }
 for(let y=0;y<16384;y++){
  if(!L.some(([s,v0])=>{let v=v0;for(let j=0;j<7;j++)if(s>>j&1)v+=4*(y>>(2*j)&3);return v%16!==0;}))throw Error("bad lift mod 16");
  count++;
 }
}
console.log({m:2,lifts:count});
}

for(const m of [5,6]){
 const n=2*m,L=4*m-4;let totals=0,residual=0,tested=0;
 const a=Array(m).fill(0);
 const mod=(z,q)=>((z%q)+q)%q;
 const inv=(a,q)=>{for(let x=1;x<q;x++)if(a*x%q===1)return x;return 0};
 function solvable(rows,p,q,cols){
  if(q===1)return true;
  const A=rows.map(r=>r.map(x=>mod(x,q)));
  let i=0;
  for(let j=0;j<cols;j++){
   let k=i;while(k<A.length&&!inv(A[k][j],q))k++;
   if(k===A.length)continue;
   [A[i],A[k]]=[A[k],A[i]];let u=inv(A[i][j],q);
   for(let l=0;l<=cols;l++)A[i][l]=A[i][l]*u%q;
   for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){let t=A[k][j];for(let l=0;l<=cols;l++)A[k][l]=mod(A[k][l]-t*A[i][l],q);}
   i++;
  }
  const rem=A.slice(i);
  if(rem.some(r=>r.some(x=>x%p)))return false;
  return solvable(rem.map(r=>r.map(x=>x/p)),p,q/p,cols);
 }
 function oddvec(i,w,left,c,out){if(i===a.length){if(left===0)out.push([c.slice(),w]);return;}for(let k=0;k<=Math.min(a[i],left);k++){c[i]=k;oddvec(i+1,w+k*(2*i+1),left-k,c,out);}}
 function check(a){
  totals++;
  if(Math.max(...a)>=n)return;
  const dp=new Uint32Array(3*m+1);dp[0]=1;let seen=0;
  for(let r=0;r<m;r++)for(let i=0;i<a[r];i++){seen++;for(let j=Math.min(seen,3*m);j>0;j--){let v=dp[j-1];dp[j]|=((v<<r)|(v>>(m-r)))&((1<<m)-1);}}
  if(dp[3*m]&1)return;
  residual++;
  const rows0=[],rows1=[];
  oddvec(0,0,n,[],rows0);oddvec(0,0,n-2,[],rows1);
  for(let e=2;e<n;e+=2)for(let f=e;f<n;f+=2)for(let g=f;g<n;g+=2){
   let rows=[];const b=[e,f,g];
   for(const [k,R] of [[0,rows0],[1,rows0],[2,rows1],[3,rows1]])for(let s=0;s<8;s++){
    const eq=[s&1,(s>>1)&1,(s>>2)&1];if(eq[0]+eq[1]+eq[2]!==k)continue;
    const ev=b[0]*eq[0]+b[1]*eq[1]+b[2]*eq[2];
    for(const [c,v] of R)if((v+ev)%n===0)rows.push([c,eq,(v+ev)/n]);
   }
   const split=a.map((x,j)=>rows.some(([c])=>c[j]>0&&c[j]<x));
   rows=rows.map(([c,eq,q])=>[...c.map((k,j)=>split[j]?k:Number(k>0)),...eq,-q]);
   if(m===5?solvable(rows,2,2,m+3)&&solvable(rows,5,5,m+3):solvable(rows,3,3,m+3)&&solvable(rows,2,4,m+3))throw Error(JSON.stringify({m,a,b}));
   tested++;
  }
 }
 function gen(i,left){if(i===m-1){a[i]=left;check(a);return;}for(let k=0;k<=left;k++){a[i]=k;gen(i+1,left-k);}}
 gen(0,L);console.log({m,totals,residual,tested});
}