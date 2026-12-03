const run = () => {
  function coefficients(degree) {
    let values=Array(degree+1).fill(0n);
    values[0]=691n;
    for(let i=1;i<=degree;i++){
      const contribution=65520n*BigInt(i)**11n;
      for(let n=i;n<=degree;n+=i) values[n]+=contribution;
    }
    const terms=[];
    for(let j=1;j*(j+1)/2<=degree;j++){
      terms.push([j*(j+1)/2, (j%2? -1n:1n)*BigInt(2*j+1)]);
    }
    for(let pass=0;pass<8;pass++){
      const quotient=Array(degree+1).fill(0n);
      for(let n=0;n<=degree;n++){
        let value=values[n];
        for(const [power,coefficient] of terms){
          if(power>n) break;
          value-=coefficient*quotient[n-power];
        }
        quotient[n]=value;
      }
      values=quotient;
    }
    values[1]+=432000n;
    return values.map(x=>{
      if(x%691n!==0n)throw Error("691 divide");
      return x/691n;
    });
  }

const max=20000;
const a=coefficients(max+1);
const sigma7=new Uint8Array(max+1), sigma5=new Uint8Array(max+1);
for(let d=1;d<=max;d++){
  for(let n=d;n<=max;n+=d){
    sigma7[n]=(sigma7[n]+(d%7)**3)%7;
    sigma5[n]=(sigma5[n]+d)%5;
  }
}
const results={sevenChecks:0, exactSeven:0, sevenFirstPower:0, fiveChecks:0, mod4Checks:0, mod4Two:0};
for (const [prime,unit,extra,sigma,checks] of [[7,5n,0,sigma7,"sevenChecks"],[5,3n,1,sigma5,"fiveChecks"]]){
  for(let n=prime;n<=max;n+=prime){
    let m=n,e=0n;
    while(m%prime===0){m/=prime;e++;}
    const p=BigInt(prime);
    const scale=p**(e+BigInt(extra));
    const modulus=p*scale;
    if((a[n+1]+scale*unit**(e-1n)*BigInt(m)*BigInt(sigma[m]))%modulus!==0n)throw Error("mod "+prime+" "+n);
    if(prime===7&&(m*sigma[m])%7!==0){
      results.exactSeven++;
      if(e===1n)results.sevenFirstPower++;
    }
    results[checks]++;
  }
}
const hmax=Math.floor((max+1)/8);
const partitions=new Uint8Array(Math.floor(hmax/4)+1);
partitions[0]=1;
for(let j=1;j<partitions.length;j++){
  for(let h=j;h<partitions.length;h++)partitions[h]=(partitions[h]+partitions[h-j])%4;
}
const euler=Array(hmax+1).fill(0);
euler[0]=1;
for(let j=1;j*(3*j-1)/2<=hmax;j++){
  const lo=j*(3*j-1)/2, hi=j*(3*j+1)/2;
  const sign=j%2?-1:1;
  euler[lo]=sign;
  if(hi<=hmax)euler[hi]=sign;
}
for(let h=1;h<=hmax;h++){
  let value=0;
  for(let j=0;j<=Math.floor(h/4);j++)value+=euler[h-4*j]*partitions[j];
  const residue=Number(a[8*h]%4n);
  if(residue!==((value%4)+4)%4)throw Error("mod4 "+h);
  if(residue===2)results.mod4Two++;
  results.mod4Checks++;
}
return results;
};
console.log(run());
