#!/usr/bin/env node
// Independent BigInt cross-check for the proof note, not a premise of the uniform proof.
function mul(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
const fs=new Map();function F(g,b){let key=g+":"+b;if(!fs.has(key)){let a=b?[BigInt(g),BigInt(g-b+1),1n]:[BigInt(g),1n];for(let j=1;j<b;j++)a=mul(a,[1n,1n]);fs.set(key,a)}return fs.get(key)}
const P=A=>A.reduce((a,[g,b])=>mul(a,F(g,b)),[1n]);
function can(q,r){return r===0?[[3,1],[3,1],...Array(q-2).fill([3,0])]:r===1?[[4,2],...Array(q-1).fill([3,0])]:[[2,0],[3,1],...Array(q-1).fill([3,0])]}
function cases(B,cb){function f(left,ix,L,S){if(!left){cb(L,S);return}
for(let j=ix;j<left*3;j++){let b=(j/3|0)+1,s=j%3;f(left-b,j,[...L,[b+s,b]],S+s);}
}f(B,0,[],0)}
function check(B){let n=0;const up=Math.max(10,5*B+1);
const target=Array.from({length:up+1},(_,q)=>q>=2?[0,1,2].map(r=>P(can(q,r))):[]);
cases(B,(A,S)=>{
 const m=A.length,a=m?Math.min(...A.map(([g,b])=>g)):Infinity,s=m?Math.max(...A.map(([g,b])=>g-b)):0;
 for(let q=Math.max(2,B+m-2);q<=up;q++)for(let r=0;r<3;r++){
  const p=3*q+r, k=q+2-B, u=k-m, sum=p-B-S;
  let U=[];
  if(!u){if(sum!==0)continue;}
  else {
   const lo=Math.floor(sum/u), high=sum%u, hi=lo+(high>0?1:0);
   if(lo<1||lo<s||hi>a)continue;
   U=[...Array(u-high).fill([lo,0]),...Array(high).fill([hi,0])];
  }
  const L=A.concat(U);
  if(!k||k>1&&L.filter(([g])=>g>=2).length<2)continue;
  const threes=U.filter(([g])=>g===3).length;
  // Cancel a short-leg triple when removal remains realizable and leaves >=6.
  if(q>=3&&threes&&(k===2||L.filter(([g])=>g>=2).length>=3))continue;
  n++;const v=P(L),c=target[q][r];
  if(v.length!==c.length||v.some((x,i)=>x>c[i]))throw Error(JSON.stringify({B,q,r,L,v:v.map(String),c:c.map(String)}));
 }
});return {B,n,up};}

let total=0;
for (let b=0; b<=20; b++) {const out=check(b); total+=out.n; console.log(out);}
if (total!==149408) throw Error("unexpected core count: "+total);
