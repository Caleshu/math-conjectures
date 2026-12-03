'use strict';

function nextMod(a, modulus){
 const n=a.length+1;
 const b=Array.from({length:n},()=>new Uint8Array(n));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const x=(a[i-1]?.[j-1]??0)+(a[i-1]?.[j]??0)+(a[i]?.[j-1]??0)+(a[i]?.[j]??0)+Number(j===i+1);
  b[i][j]=x%modulus;
  b[j][i]=(modulus-b[i][j])%modulus;
 }
 return b;
}
function rankMod3(matrix){
 const a=matrix.map(r=>r.slice());
 const n=a.length;
 let rank=0;
 for(let j=0;j<n;j++){
  let pivot=rank;
  while(pivot<n&&a[pivot][j]===0)pivot++;
  if(pivot===n)continue;
  [a[rank],a[pivot]]=[a[pivot],a[rank]];
  for(let i=rank+1;i<n;i++){
   const factor=a[i][j]*a[rank][j]%3;
   if(!factor)continue;
   for(let k=j;k<n;k++)a[i][k]=(a[i][k]+6-factor*a[rank][k])%3;
  }
  rank++;
 }
 return rank;
}

function invertUnit(a,modulus){
 let b=modulus, x=0, y=1;
 while(a){
  const q=Math.floor(b/a);
  [a,b]=[b%a,a];
  [x,y]=[y,x-q*y];
 }
 return (x%modulus+modulus)%modulus;
}
function pivotValuations(matrix,modulus){
 const a=matrix.map(r=>r.slice());
 const counts=[0,0,0];
 function swap(i,j){
  if(i===j)return;
  [a[i],a[j]]=[a[j],a[i]];
  for(const row of a)[row[i],row[j]]=[row[j],row[i]];
 }
 for(let k=0;k<a.length;k+=2){
  let i0=-1,j0=-1,s=counts.length;
  outer:for(let i=k;i<a.length;i++)for(let j=i+1;j<a.length;j++){
   const x=a[i][j];
   if(!x)continue;
   const v=x%3?0:x%9?1:2;
   if(v<s){s=v;i0=i;j0=j;if(!v)break outer;}
  }
  if(i0<0)throw Error("additional 3-adic precision required");
  swap(i0,k);swap(j0,k+1);
  const d=3**s, inverse=invertUnit(a[k][k+1]/d,modulus);
  for(let i=k+2;i<a.length;i++){
   const x=(a[k][i]/d*inverse)%modulus;
   const y=(a[k+1][i]/d*inverse)%modulus;
   for(let j=i+1;j<a.length;j++){
    const w=(a[i][j]-x*a[k+1][j]+y*a[k][j])%modulus;
    a[i][j]=(w+modulus)%modulus;
    a[j][i]=(modulus-w)%modulus;
   }
  }
  counts[s]++;
 }
 return counts;
}
function replay(){
 const expected=new Map();
 for(let r=1;r<=6;r++){
  const q=3**r;
  expected.set(q-1,{rank:q-1,plus:false,q});
  expected.set(q+1,{rank:q/3+1,plus:true,q});
 }
 let matrix=[new Uint8Array(1)];
 const checked=[];
 const modulus=27;
 for(let n=2;n<=730;n++){
  matrix=nextMod(matrix,modulus);
  const test=expected.get(n);
  if(!test)continue;
  const rank=rankMod3(matrix.map(r=>r.map(x=>x%3)));
  if(rank!==test.rank)throw Error(JSON.stringify({n,rank,expected:test.rank}));
  const counts=pivotValuations(matrix,modulus);
  const extra=counts[1]+2*counts[2];
  const predicted=test.plus?(test.q-1)/2:0;
  if(extra!==predicted||2*counts[0]!==rank)throw Error(JSON.stringify({n,counts,extra}));
  checked.push({n,rank,extra,pivotValuations:counts});
 }
 return checked;
}

function field(coefficients) {
 const r=coefficients.length;
 const q=3**r;
 const digits=Array.from({length:q},(_,x)=>Array.from({length:r},(_,j)=>Math.floor(x/3**j)%3));
 const from=d=>d.slice(0,r).reduce((s,x,j)=>s+(((x%3)+3)%3)*3**j,0);
 const add=(a,b)=>from(digits[a].map((x,j)=>x+digits[b][j]));
 const neg=a=>from(digits[a].map(x=>-x));
 const sub=(a,b)=>add(a,neg(b));
 function mul(a,b){
  const d=Array(2*r-1).fill(0);
  for(let i=0;i<r;i++)for(let j=0;j<r;j++)d[i+j]+=digits[a][i]*digits[b][j];
  for(let i=d.length-1;i>=r;i--)for(let j=0;j<r;j++)d[i-r+j]-=(d[i]%3)*coefficients[j];
  return from(d);
 }
 function pow(a,n){
  let z=1;
  while(n){if(n&1)z=mul(z,a);a=mul(a,a);n>>=1;}
  return z;
 }
 const div=(a,b)=>{if(!b)throw Error("division by zero");return mul(a,pow(b,q-2));};
 return {q,add,neg,sub,mul,pow,div};
}
function verifyOrbit(coefficients){
 const {q,add,neg,sub,mul,pow,div}=field(coefficients);
 for(let x=1;x<q;x++)if(pow(x,q-1)!==1)throw Error("field setup");
 const f=x=>div(1,x),g=x=>neg(add(x,1)),h=x=>div(neg(x),add(x,1));
 function entry(s,t){
  const A=mul(s,t),C=mul(add(s,1),add(t,1));
  const E1=add(add(A,1),C),E2=add(add(A,C),mul(A,C)),E3=mul(A,C);
  let u=1,v=0,w=0;
  for(let i=1;i<=q-3;i++){
   [u,v,w]=[add(sub(mul(E1,u),mul(E2,v)),mul(E3,w)),u,v];
  }
  return mul(sub(s,t),u);
 }
 let rows=0;
 for(let s=0;s<q;s++){
  if(s<3)continue;
  const t=add(s,1), d=sub(s,1);
  const expected=[div(t,d),div(1,mul(mul(s,t),d)),div(neg(s),d)];
  const actual=[entry(s,f(s)),entry(s,g(s)),entry(s,h(s))];
  if(String(actual)!==String(expected)||entry(1,s)!==0)throw Error("orbit weight");
  rows++;
 }
 if(entry(0,1)!==2)throw Error("exceptional weight");
 return {q,rows};
}

const moduli = [[0], [1, 0], [1, 2, 0], [2, 1, 0, 0]];
console.log({ family: replay(), orbitChecks: moduli.map(verifyOrbit) });
