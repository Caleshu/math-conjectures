'use strict';

function secantNumbers(limit){
  const pascal=[[1n]];
  for(let n=1;n<=2*limit;n++){
    const row=[1n];
    for(let j=1;j<n;j++)row.push(pascal[n-1][j-1]+pascal[n-1][j]);
    pascal.push([...row,1n]);
  }
  const sequence=[1n];
  for(let n=1;n<=limit;n++){
    let value=0n;
    for(let j=0;j<n;j++){
      const sign=(n-j)%2?1n:-1n;
      value+=sign*pascal[2*n][2*j]*sequence[j];
    }
    sequence.push(value);
  }
  return sequence;
}
function gcd(a,b){
  while(b)[a,b]=[b,a%b];
  return a;
}
function phi(k){
  let count=0;
  for(let a=1;a<=k;a++)if(gcd(a,k)===1)count++;
  return count;
}
function hasOddPrimeCube(k){
  for(let divisor=3;divisor**3<=k;divisor+=2)if(k%(divisor**3)===0)return true;
  return false;
}
const sequence=secantNumbers(272);
for(let k=1;k<=256;k++){
  const period=phi(k);
  const modulus=BigInt(k);
  const mustFail=hasOddPrimeCube(k);
  const failsAtOne=(sequence[1+period]-sequence[1])%modulus!==0n;
  if(failsAtOne!==mustFail)throw Error('Classification mismatch at modulus '+k);
  if(!mustFail){
    for(let n=1;n<=16;n++){
      if((sequence[n+period]-sequence[n])%modulus!==0n)throw Error('Unexpected period failure');
    }
  }
}
if(sequence[1]%27n!==1n||sequence[19]%27n!==10n)throw Error('Wrong modulo-27 witness');

function matrixEntry(n){
  let vector=Array(n).fill(1n);
  for(let step=0;step<n;step++){
    vector=vector.map((entry,i)=>(vector[i-1]??0n)+(i===n-1?entry:vector[i+1]));
  }
  return vector[n-3];
}
for(let n=3;n<=128;n++){
  if(matrixEntry(n)!==2n**BigInt(n)-BigInt(n)-2n)throw Error('Matrix walk mismatch at '+n);
}
console.log('Secant classification checked through modulus 256 and matrix formula through size 128.');
