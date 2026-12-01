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


const bases=[[],[]], values=[[],[]], mask=15;
let evenCrossCount=0;
for(let m=1;m<=160;m++){
 for(const odd of [1,0])extendBasis(bases[odd],2*m-odd,mask);
 // Check the full transformed even Gram matrix used by the argument.
 const rows=bases[0].map(({row})=>row.slice(0,m));
 for(let i=m-1;i>=2;i--)for(let p=0;p<m;p++)rows[i][p]=(rows[i][p]-rows[i-2][p])&mask;
 for(let i=0;i<m;i++){
  let norm=0;
  for(const x of rows[i])norm+=x*x;
  const h=i-1, count=Math.floor((m-1)/2)-Math.floor(i/2);
  const diag=i===0?1+4*Math.floor(m/2):1+2*h*(h+1)+2*h*(h&1)+4*count;
  if((i===0?norm&7:(norm&15)/2)!==(diag&7))throw Error("Even diagonal at "+[m,i,norm,diag]);
  for(let j=i+2;j<m;j+=2){
   let dot=0;
   for(let p=0;p<m;p++)dot+=rows[i][p]*rows[j][p];
   if((i>0 && (dot&7))||(i===0&&(dot&3)))throw Error("Even cross "+[m,i,j,dot]);
   evenCrossCount++;
  }
 }
 let even=(1+4*Math.floor(m/2))&7;
 for(let i=2;i<=m;i++){
  const h=i-2, count=Math.floor((m-1)/2)-Math.floor((i-1)/2);
  even=(even*(1+2*h*(h+1)+2*h*(h&1)+4*count))&7;
 }
 const t=Math.floor(m/2), odd=(2*t+1)&7;
 for(const [parity,expected] of [[0,even],[1,odd]]){
  const observed=normalized(2*m-parity,8,bases[parity]);
  if(observed!==expected)throw Error("Bad residue "+[m,parity,expected,observed]);
  values[parity].push(observed);
 }
}
for(const series of values)if(series.some((v,i)=>v!==series[i%8]))throw Error("Period");
console.log({testedOrders:320,evenCrossCount,evenBlock:values[0].slice(0,8),oddBlock:values[1].slice(0,8)});
