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

function normalized(order, modulus, basis) {
  const n=order, mask=2*modulus-1;
  const rows=basis.map(({row})=>row.slice());
  const signs=basis.map(({sign})=>sign);
  const size=rows.length, half=n>>1, odd=n%2;
  if(!odd){
    for(let i=size-1;i>=2;i--)for(let j=0;j<half;j++)rows[i][j]=(rows[i][j]-rows[i-2][j])&mask;
  }
  const matrix=Array.from({length:size},()=>new Int32Array(size));
  for(let i=0;i<size;i++)for(let j=i;j<size;j++){
    if(signs[i]!==signs[j])continue;
    let dot=0;
    for(let p=0;p<half;p++)dot+=rows[i][p]*rows[j][p];
    if(odd)dot=2*dot+rows[i][half]*rows[j][half];
    dot &= mask;
    const divideI=odd ? i<size-1 : i>0;
    const divideJ=odd ? j<size-1 : j>0;
    if((divideI||divideJ)&&(dot&1))throw Error('fractional normalization');
    matrix[i][j]=(divideI ? dot/2 : dot)&(modulus-1);
    matrix[j][i]=(divideJ ? dot/2 : dot)&(modulus-1);
  }
  let det=1;
  const modMask=modulus-1;
  const inverses=new Int32Array(modulus);
  for(let i=1;i<modulus;i+=2){
    let inv=1;
    while(((inv*i)&modMask)!==1)inv+=2;
    inverses[i]=inv;
  }
  for(let k=0;k<size;k++){
    const pivot=matrix[k][k];
    if(!(pivot&1))throw Error('nonunit pivot');
    det=(det*pivot)&modMask;
    for(let i=k+1;i<size;i++){
      const factor=(matrix[i][k]*inverses[pivot])&modMask;
      if(factor===0)continue;
      for(let j=k+1;j<size;j++)matrix[i][j]=(matrix[i][j]-factor*matrix[k][j])&modMask;
    }
  }
  return det;
}

const expectedPublished = [1,1,3,5,91,247,109,63,77,37,223,209,87,11,185];
const series = [[],[]];
const bases = [[],[]];
const modulus=256;
for(let n=1;n<=560;n++){
  const parity=n%2;
  const basis=bases[parity];
  extendBasis(basis,n,2*modulus-1);
  const value=normalized(n,modulus,basis);
  if(n<=expectedPublished.length && value!==expectedPublished[n-1]){
    throw Error("Published count mismatch at order "+n+": "+value);
  }
  const m=Math.ceil(n/2);
  const sign=Math.floor((m-1)/2)%2 ? -1:1;
  const expected=(sign*(parity ? 2*m-1:1))&3;
  if((value&3)!==expected)throw Error("Modulo-four formula mismatch at order "+n);
  series[parity].push(value);
}
const results=[];
for(let mod=2;mod<=modulus;mod*=2){
  let comparisons=0;
  for(const values of series){
    for(let i=0;i+mod<values.length;i++){
      if((values[i]-values[i+mod])&(mod-1))throw Error("Period mismatch modulo "+mod+" at index "+(i+1));
      comparisons++;
    }
  }
  results.push([mod,comparisons]);
}
console.log(results);
