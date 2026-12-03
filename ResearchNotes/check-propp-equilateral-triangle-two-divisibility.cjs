'use strict';

function rank(rows, n){
 const a=rows.slice();
 let r=0;
 for(let col=0;col<n;col++){
  const bit=1n<<BigInt(col);
  let p=r;
  while(p<a.length && (a[p]&bit)===0n)p++;
  if(p===a.length)continue;
  [a[r],a[p]]=[a[p],a[r]];
  for(let j=r+1;j<a.length;j++)if(a[j]&bit)a[j]^=a[r];
  r++;
 }
 return r;
}
function triangleAdj(n){
 const id=(r,j)=>r*(r+1)/2+j;
 const a=Array(n*n).fill(0n);
 const bits=a.map((_,i)=>1n<<BigInt(i));
 let center=n*(n+1)/2;
 for(let r=0;r<n-1;r++)for(let j=0;j<=r;j++){
  const k4=[id(r,j),id(r+1,j),id(r+1,j+1),center++];
  for(let u=0;u<4;u++)for(let v=u+1;v<4;v++){
   a[k4[u]]|=bits[k4[v]];
   a[k4[v]]|=bits[k4[u]];
  }
 }
 if(center!==n*n)throw Error("size");
 return a;
}
function gram(n){
 const g=Array(n).fill(0n), bits=g.map((_,j)=>1n<<BigInt(j));
 const index=new Map(bits.map((bit,j)=>[bit,j]));
 let row=bits;
 while(row.length){
  const w=row.length;
  for(let j=0;j<w;j++){
   const corner=w===1 || (w===n && (j===0 || j===w-1));
   const inner=w<n && j>0 && j<w-1;
   if(!corner&&!inner)continue;
   const v=row[j];
   for(let remaining=v;remaining;){
    const bit=remaining&-remaining;
    g[index.get(bit)]^=v;
    remaining^=bit;
   }
  }
  row=row.slice(1).map((v,j)=>v^row[j]);
 }
 return g;
}
function count(a){
 const bits=a.map((_,j)=>1n<<BigInt(j));
 const memo=new Map([[0n,1n]]);
 function sub(mask){
  if(memo.has(mask))return memo.get(mask);
  const i=bits.findIndex(b=>(mask&b)!==0n), rest=mask^bits[i];
  let sum=0n;
  for(let r=rest&a[i];r;){
   const bit=r&-r;
   sum+=sub(rest^bit);
   r^=bit;
  }
  memo.set(mask,sum);
  return sum;
 }
 return sub((1n<<BigInt(a.length))-1n).toString();
}
function replay(){
 let full=0, family=0;
 for(let n=2;n<=30;n+=2){
  const big=n*n-rank(triangleAdj(n),n*n), small=n-rank(gram(n),n);
  if(big!==small)throw Error("full reduction mismatch at "+n);
  full++;
 }
 for(let r=1;r<=10;r++){
  const q=2**r, s=(q+(r%2?1:-1))/3;
  for(const [n,want] of [[q,q-2*s],[q+2,q+1-s]]){
   const got=n-rank(gram(n),n);
   if(got!==want)throw Error(JSON.stringify({n,got,want}));
   family++;
  }
 }
 return {full,family,counts:[2,4,6].map(n=>[n,count(triangleAdj(n))])};
}

const result=replay();
if(JSON.stringify(result.counts)!==JSON.stringify([[2,'3'],[4,'54'],[6,'4320']]))throw Error('small matching counts');
console.log(result);
