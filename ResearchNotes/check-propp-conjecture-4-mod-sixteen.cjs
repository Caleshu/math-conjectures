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



function predictedOdd(m) {
  let product=(2*m-1)&15;
  for(let j=1;j<m;j++){
    const t=m-j;
    const flagged=(t&1)?Math.floor(j/2):Math.floor((j-1)/2);
    const entry=(2*j-1)**2+8*j*Math.floor((t-1)/2)+4*flagged+2*Number(t%2===0);
    product=(product*entry)&15;
  }
  const r=Math.floor(m/2);
  return (product*(1-4*r*(r-1)/2-8*r*(m&1)))&15;
}

const values=[[],[]], bases=[[],[]], diagonals=[[]];
let norms=0, firstCrossChecks=0, periodChecks=0, birthShiftChecks=0, oddCrossChecks=0;
for(let m=1;m<=160;m++){
 for(const parity of [0,1]) {
  const order=2*m-parity;
  extendBasis(bases[parity],order,31);
  const value=normalized(order,16,bases[parity]);
  values[parity].push(value);
  if(parity===1){
   if(value!==predictedOdd(m))throw Error("odd determinant "+m);
   for(let j=1;j<m;j++){
    const t=m-j,{row,sign}=bases[1][j-1];
    const flagged=(t&1)?Math.floor(j/2):Math.floor((j-1)/2);
    const expected=((2*j-1)**2+8*j*Math.floor((t-1)/2)+4*flagged+2*Number(t%2===0))&15;
    let norm=0,total=0;
    for(const x of row){norm+=x*x;total+=x;}
    if((norm&31)/2!==expected || (total&7)!==(sign===1?(4*j)&7:0))throw Error(["odd entries",m,j]);
    oddCrossChecks++;
   }
  }
 }
 const rows=bases[0].map(entry=>entry.row.slice(0,m));
 for(let i=m-1;i>=2;i--)for(let p=0;p<m;p++)rows[i][p]=(rows[i][p]-rows[i-2][p])&31;
 const d=rows.map((row,i)=>row.reduce((s,x)=>s+x*x,0)%(i===0?16:32)/(i===0?1:2));
 diagonals[m]=d;
 const r=Math.floor((m-1)/2);
 let product=(1-8*r)&15;
 for(let i=1;i<=m;i++){
  product=product*d[i-1]&15;
  if(i===1 && d[0]!==((1+4*Math.floor(m/2)+4*r*(r+1))&15))throw Error("first norm "+m);
  if(i>=2&&i%2===1){
   let dot=0;
   for(let k=0;k<m;k++)dot+=rows[0][k]*rows[i-1][k];
   if((dot&7)!==4)throw Error(["even first cross",m,i,dot]);
   firstCrossChecks++;
  }
  if(i>=2&&m-8>=i){
   if(d[i-1]!==diagonals[m-8][i-1])throw Error(["extension norm period",m,i]);
   periodChecks++;
  }
  if(i>=10){
   if(d[i-1]!==diagonals[m-8][i-9])throw Error(["birth shift",m,i]);
   birthShiftChecks++;
  }
  norms++;
 }
 if(product!==values[0][m-1])throw Error(["even determinant",m,product,values[0][m-1]]);
}
for(const v of values)if(v.some((x,i)=>x!==v[i%16]))throw Error("period");
console.log({orders:320,norms,firstCrossChecks,periodChecks,birthShiftChecks,oddCrossChecks,evenBlock:values[0].slice(0,16),oddBlock:values[1].slice(0,16)});
