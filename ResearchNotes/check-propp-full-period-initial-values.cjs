'use strict';

function extendBasis(basis, order, mask){
  for(const entry of basis){
    const {row,sign}=entry;
    let sum=0;
    if(sign===1)for(const value of row)sum+=value;
    const next=new Int32Array(order);
    next[0]=(-sum)&mask;
    for(let i=0;i<order-1;i++){
      const left=i>0&&i<=row.length ? row[i-1] : 0;
      const right=i<row.length ? row[i] : 0;
      next[i+1]=(next[i]+left+right)&mask;
    }
    entry.row=next;
    entry.sign=-sign;
  }
  basis.push({row:new Int32Array(order).fill(1),sign:1});
}


function computeBase(k){
 const mod=1<<k, mask=mod-1, rm=2*mod-1, limit=42*(k-1)+7;
 const results=[[],[]], basis=[[],[]], inv=new Int32Array(mod);
 for(let a=1;a<mod;a+=2){
  let b=1;
  for(let bits=1;bits<k;bits*=2)b=Math.imul(b,2-Math.imul(a,b));
  inv[a]=b&mask;
 }
 function gramDet(m,n,B){
  const h=n>>1, odd=n&1, rows=B.map(q=>q.row);
  if(!odd)for(let i=m-1;i>=2;i--){
   const a=rows[i].slice(0,h), b=rows[i-2];
   for(let j=0;j<h;j++)a[j]=(a[j]-b[j])&rm;
   rows[i]=a;
  }
  let value=1;
  for(let parity=0;parity<2;parity++){
   const size=(m+1-parity)>>1;
   const M=Array.from({length:size},()=>new Int32Array(size));
   for(let i=0;i<size;i++){
    const ii=2*i+parity, a=rows[ii], sa=odd?Number(ii<m-1):Number(ii>0);
    for(let j=i;j<size;j++){
     const jj=2*j+parity, b=rows[jj], sb=odd?Number(jj<m-1):Number(jj>0);
     let u=0,v=0,w=0,y=0,q=0;
     for(;q+3<h;q+=4){u+=a[q]*b[q]; v+=a[q+1]*b[q+1]; w+=a[q+2]*b[q+2]; y+=a[q+3]*b[q+3];}
     let dot=u+v+w+y;
     for(;q<h;q++)dot+=a[q]*b[q];
     if(odd)dot=2*dot+a[h]*b[h];
     dot&=rm;
     if((sa||sb)&&(dot&1))throw Error("noninteger entry");
     M[i][j]=(dot>>sa)&mask;
     M[j][i]=(dot>>sb)&mask;
    }
   }
   for(let i=0;i<size;i++){
    const pivot=M[i][i];
    if(!(pivot&1))throw Error("nonunit pivot");
    value=(value*pivot)&mask;
    for(let j=i+1;j<size;j++){
     const factor=(M[j][i]*inv[pivot])&mask;
     if(!factor)continue;
     const from=M[i], to=M[j];
     for(let q=i+1;q<size;q++)to[q]=(to[q]-factor*from[q])&mask;
    }
   }
  }
  return value;
 }
 for(let m=1;m<=limit;m++)for(let p=0;p<2;p++){
  const n=2*m-p;
  extendBasis(basis[p],n,rm);
  results[p].push(gramDet(m,n,basis[p]));
 }
 return results;
}
function certificate(values,k){
 const D=7*(k-1), C=3*(D+1), start=C-D, bound=2*C+1;
 const half=1<<(k-1), mask=2*half-1, wideMask=BigInt(mask);
 const diffs=[0,1].map(p=>{
  let row=Array.from({length:D+1},(_,i)=>values[2*(start+i)+p-1]&mask);
  const first=[];
  while(row.length){
   first.push(BigInt(row[0]));
   row=row.slice(1).map((x,i)=>(x-row[i])&mask);
  }
  return first;
 });
 function at(m){
  if(m<=bound)return values[m-1]&mask;
  const x=BigInt(Math.floor(m/2)-start);
  let binomial=1n, sum=0n;
  for(let j=0;j<=D;j++){
   sum=(sum+binomial*diffs[m&1][j])&wideMask;
   if(j<D)binomial=binomial*(x-BigInt(j))/BigInt(j+1);
  }
  return Number(sum);
 }
 const failed=[];
 for(let m=1;m<=bound;m++)if(((at(m+half)-at(m))&mask)!==half)failed.push(m);
 return {k,bound,failed,at};
}

const residues=computeBase(8);
let comparisons=0;
for(let k=1;k<=8;k++){
 const mask=(1<<k)-1;
 const degree=7*(k-1);
 for(const values of residues)for(let e=0;e<2;e++){
  const series=values.filter((_,i)=>(i+1)%2===e).map(x=>x&mask);
  let differences=series.slice();
  for(let r=0;r<=degree;r++){
    differences=differences.slice(1).map((x,i)=>(x-differences[i])&mask);
  }
  for(const difference of differences){
    if(difference!==0)throw new Error('The finite difference failed at precision '+k);
    comparisons++;
  }
 }
}
console.log({comparisons,directBoardOrder:602});
