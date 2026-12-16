'use strict';
// Replay with node. Use --all to disable multiplication orbits.
for(const p of [3,5,7]){
const a=Array(p).fill(0),c=Array(p).fill(0),rows=[];
const mod=(x,q)=>((x%q)+q)%q;
const perm=process.argv.includes('--all')?[]:[...Array(p).keys()].slice(2).map(u=>a.map((_,i)=>i*u%p));
let outcomes=[];
function t(i,n,w){if(i===p){if(!n&&w%p===0)rows.push({c:c.slice(),e:[...c,-w/p]});return;}for(let k=0;k<=Math.min(n,p-1);k++){c[i]=k;t(i+1,n-k,w+k*i)}}
function possible(rows,q){
 if(q===1)return true;
 const B=rows.map(v=>v.map(x=>mod(x,q)));
 let j=0;
 for(let i=0;i<p;i++){
  let k=j;while(k<B.length&&B[k][i]%p===0)k++;
  if(k===B.length)continue;
  [B[j],B[k]]=[B[k],B[j]];
  let inv=1;while(B[j][i]*inv%q!==1)inv++;
  for(let l=0;l<=p;l++)B[j][l]=B[j][l]*inv%q;
  for(k=0;k<B.length;k++)if(k!==j&&B[k][i]){let z=B[k][i];for(let l=0;l<=p;l++)B[k][l]=mod(B[k][l]-z*B[j][l],q);}
  j++;
 }
 const R=B.slice(j);return !R.some(r=>r.some(x=>x%p))&&possible(R.map(r=>r.map(x=>x/p)),q/p);
}
function mult(i,left,record){
 if(i===p){if(left)return;record.canonical++;
 for(const P of perm){for(let j=0;j<p;j++){const k=a[P[j]]-a[j];if(k<0){record.canonical--;return;}if(k>0)break;}}
 const R=rows.filter(v=>a.every((x,i)=>v.c[i]<=x)).map(v=>v.e);
 if(possible(R,p*p)){
  record.base++;
  for(let j=1;j<p;j++){const v=Array(p+1).fill(0);v[0]=p;v[p]=p*j;if(possible([...R,v],p*p)){record.possible++;if(record.ex.length<3)record.ex.push(a.slice());break;}}
 }
 return;}
 for(let i0=0;i0<=Math.min(left,p-1);i0++){a[i]=i0;mult(i+1,left-i0,record);}
}
t(0,p,0);
for(let z=1;z<=p-1;z++){a[0]=z;const b={z,canonical:0,base:0,possible:0,ex:[]};mult(1,2*p+1-z,b);outcomes.push(b);}
console.log({p,templates:rows.length,outcomes});
}
