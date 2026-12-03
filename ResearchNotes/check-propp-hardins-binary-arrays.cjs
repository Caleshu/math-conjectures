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

function nextBoundary(a){
 const n=a.length+1;
 const b=Array.from({length:n},()=>Array(n).fill(0n));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const x=(a[i-1]?.[j-1]??0n)+(a[i-1]?.[j]??0n)+(a[i]?.[j-1]??0n)+(a[i]?.[j]??0n)+BigInt(j===i+1);
  b[i][j]=x; b[j][i]=-x;
 }
 return b;
}
function activeBoundary(word,m){
 const indices=[];
 let previous=0;
 for(let i=0;i<=m;i++){
  const bit=i<m?(word>>i)&1:0;
  if(bit!==previous)indices.push(i);
  previous=bit;
 }
 return indices;
}
function abs(x){return x<0n?-x:x;}
function minorCount(matrix,indices){
 return abs(pfaffian(indices.map(i=>indices.map(j=>matrix[i][j]))));
}
function upperCounts(lowerSize,previous){
 const rowMask=(1<<(lowerSize-1))-1;
 const counts=Array(1<<lowerSize).fill(0n);
 for(let word=0;word<counts.length;word++){
  const free=(word^(word>>1))&rowMask;
  const forced=word&rowMask&~free;
  let bits=free;
  for(;;bits=(bits-1)&free){
   counts[word]+=previous[forced|bits];
   if(!bits)break;
  }
 }
 return counts;
}
function unsignedMatcher(n){
 const firstBottom=(n-1)*n/2;
 const next=n*(n+1)/2;
 const bits=Array.from({length:n*n},(_,i)=>1n<<BigInt(i));
 const a=bits.map(()=>0n);
 const id=(r,j)=>r*(r+1)/2+j;
 let center=next;
 for(let r=0;r<n-1;r++)for(let j=0;j<=r;j++){
  const block=[id(r,j),id(r+1,j),id(r+1,j+1),center++];
  for(const u of block)for(const v of block)if(u!==v)a[u]|=bits[v];
 }
 const memo=new Map([[0n,1n]]);
 function count(mask){
  if(memo.has(mask))return memo.get(mask);
  const i=bits.findIndex(b=>(b&mask)!==0n);
  const remaining=mask^bits[i];
  let total=0n;
  for(let partners=a[i]&remaining;partners;){
   const low=partners&-partners;
   total+=count(remaining^low);
   partners^=low;
  }
  memo.set(mask,total);
  return total;
 }
 const fixed=((1n<<BigInt(n*n))-1n)^(((1n<<BigInt(n))-1n)<<BigInt(firstBottom));
 return indices=>count(indices.reduce((mask,j)=>mask|bits[firstBottom+j],fixed));
}
function replay(){
 const published="1 3 13 80 693 8407 142362 3357612 110120153 5016480073 317135545779 27803984036400 3378700619148221 568830517952061132 132632829107728951932 42817890108690930718624".split(" ").map(BigInt);
 let matrix=[[0n]], counts=[1n];
 let allWords=0, graphCounts=0, totals=0, publishedChecks=0;
 for(let m=1;m<=published.length;m++){
  matrix=nextBoundary(matrix);
  if(m<=13)counts=upperCounts(m,counts);
  if(m<=11){
   for(let w=0;w<counts.length;w++){
    const indices=activeBoundary(w,m);
    if(minorCount(matrix,indices)!==counts[w])throw Error("boundary mismatch "+m+":"+w);
    allWords++;
   }
  }
  if(m<=5){
   const check=unsignedMatcher(m+1);
   for(let w=0;w<counts.length;w++){
    const indices=activeBoundary(w,m);
    if(check(indices)!==counts[w]*3n**BigInt(indices.length/2))throw Error("graph mismatch "+m+":"+w);
    graphCounts++;
   }
  }
  const expanded=nextBoundary(matrix);
  let alternating=0;
  for(let i=0;i<m+1;i+=2)alternating|=1<<i;
  const total=minorCount(expanded,activeBoundary(alternating,m+1));
  if(m<=13){
   if(total!==counts.reduce((a,b)=>a+b,0n))throw Error("total mismatch "+m);
   totals++;
  }
  if(total!==2n*published[m-1])throw Error("OEIS mismatch "+m);
  publishedChecks++;
 }
 return {allWords,graphCounts,totals,publishedChecks};
}

console.log(replay());
