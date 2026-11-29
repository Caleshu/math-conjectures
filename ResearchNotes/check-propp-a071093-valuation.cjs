'use strict';

function prefixSeed(n, seed){
  return Array.from({length:n+1},(_,r)=>Array.from({length:r},(_,i)=>
    r>=seed&&((i<seed)!==(i<r-seed))?1:0));
}
function add(a,b){
  return a.map((row,r)=>row.map((value,i)=>value^b[r][i]));
}
function signedEdges(n){
  const edges=[];
  for(let r=1;r<=n;r++){
    for(let i=0;i<r;i++){
      if(i+1<r)edges.push([r,i,r,i+1,r%2?1:-1]);
      if(r<n){
        edges.push([r,i,r+1,i,1]);
        edges.push([r,i,r+1,i+1,r%2?-1:1]);
      }
    }
  }
  return edges;
}
function boundary(n, seed){
  const row=seed[n],prev=seed[n-1];
  return row.map((_,i)=>(row[i-1]??0)^(row[i+1]??0)^(prev[i-1]??0)^(prev[i]??0));
}
function checkInterior(n,seed){
  for(let r=1;r<n;r++){
    const last=boundary(r,seed);
    const next=seed[r+1];
    if(last.some((value,i)=>value!==(next[i]^next[i+1])))throw Error('Interior equation failed');
  }
}
function signedPair(edges,a,b){
  let sum=0;
  for(const [r,i,s,j,sign] of edges)sum+=sign*(a[r][i]*b[s][j]-b[r][i]*a[s][j]);
  if(sum%2)throw Error('Odd pairing');
  return (sum/2)&1;
}
function fullRank(rows){
  const basis=new Map();
  for(const row of rows){
    let value=row.reduce((mask,entry,i)=>mask|(BigInt(entry)<<BigInt(i)),0n);
    while(value){
      const pivot=value&-value;
      if(!basis.has(pivot)){basis.set(pivot,value);break;}
      value^=basis.get(pivot);
    }
  }
  return basis.size===rows.length;
}
function determinant(matrix){
  const a=matrix.map(row=>row.slice());
  let previous=1n,sign=1n;
  for(let k=0;k<a.length-1;k++){
    if(!a[k][k]){
      const swap=a.findIndex((row,i)=>i>k&&row[k]!==0n);
      if(swap<0)return 0n;
      [a[k],a[swap]]=[a[swap],a[k]];
      sign=-sign;
    }
    const pivot=a[k][k];
    for(let i=k+1;i<a.length;i++)for(let j=k+1;j<a.length;j++){
      const numerator=a[i][j]*pivot-a[i][k]*a[k][j];
      if(numerator%previous)throw Error('Inexact division');
      a[i][j]=numerator/previous;
    }
    previous=pivot;
  }
  return sign*a.at(-1).at(-1);
}
const published=new Map([[3,2n],[4,6n],[7,2196n],[8,37004n],[11,2317631400n],
  [12,216893681800n],[15,2326335506123418128n],[16,1208982377794384163088n]]);
for(let n=1;n<=40;n++){
  const seeds=Array.from({length:n},(_,i)=>prefixSeed(n,i+1));
  for(const [i,seed] of seeds.entries()){
    checkInterior(n,seed);
    const expected=Array.from({length:n},(_,j)=>Number((j===i)!==(j===n-i-1)));
    if(boundary(n,seed).some((value,j)=>value!==expected[j]))throw Error('Boundary equation failed');
  }
  if(n%4!==0&&n%4!==3)continue;
  const edges=signedEdges(n);
  const half=Math.ceil(n/2);
  const basis=seeds.slice(0,half).map((seed,i)=>i===n-i-1?seed:add(seed,seeds[n-i-1]));
  const form=basis.map(a=>basis.map(b=>signedPair(edges,a,b)));
  function seedForm(index){return (Math.floor((n-1)/2)-Math.floor((index-1)/2))&1;}
  for(let i=0;i<half;i++)for(let j=i+1;j<half;j++){
    const expected=(n%2&&j===half-1)
      ? seedForm(j+1)^seedForm(n-i)
      : seedForm(j+1)^seedForm(n-j);
    if(form[i][j]!==expected)throw Error('Reduced form mismatch at '+n);
  }
  if(!fullRank(form))throw Error('Singular reduced form at '+n);
  if(published.has(n)){
    const size=n*(n+1)/2;
    const matrix=Array.from({length:size},()=>Array(size).fill(0n));
    const index=(r,i)=>r*(r-1)/2+i;
    for(const [r,i,s,j,sign] of edges){
      const a=index(r,i),b=index(s,j);
      matrix[a][b]=BigInt(sign);
      matrix[b][a]=-BigInt(sign);
    }
    if(determinant(matrix)!==published.get(n)**2n)throw Error('Wrong exact count at '+n);
  }
}
console.log('Reduced form and binary recurrence agree through side 40, and determinant counts match OEIS through side 16.');
