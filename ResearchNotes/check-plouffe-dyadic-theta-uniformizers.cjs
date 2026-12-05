
function multiply(a,b,P) {
  const n=P.length-1,z=Array(2*n-1).fill(0n);
  for(let i=0;i<n;i++)if(a[i])for(let j=0;j<n;j++)if(b[j])z[i+j]+=a[i]*b[j];
  for(let k=z.length-1;k>=n;k--)if(z[k])for(let j=0;j<n;j++)z[k-n+j]-=z[k]*P[j];
  return z.slice(0,n);
}
function characteristic(numerator,denominator,P) {
  const n=P.length-1;
  let powers=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?1n:0n));
  const traces=[BigInt(n)], coefficients=[1n];
  for(let k=1;k<=n;k++){
    powers=powers.map(row=>multiply(row,numerator,P));
    traces.push(powers.reduce((sum,row,i)=>sum+row[i],0n));
    const c=coefficients.reduce((sum,value,i)=>sum+value*traces[k-i],0n);
    if(c%BigInt(k))throw Error("Newton identity failed");
    coefficients.push(-c/BigInt(k));
  }
  return coefficients.map((c,i)=>{
    const divisor=denominator**BigInt(i);
    if(c%divisor)throw Error("nonintegral characteristic polynomial");
    return c/divisor;
  }).reverse();
}
function advance(P) {
  const n=P.length-1,d=P[0],num=P.slice(1).map(c=>-16n*c);
  num[0]+=8n*d;
  num[1]+=d;
  const char=characteristic(num,d,P), out=Array(2*n+1).fill(0n);
  char.forEach((c,i)=>{out[2*i]=c;});
  return out;
}
function uniformizer(P) {
  const n=P.length-1;
  let b=1;
  while((3*b)%n!==1)b++;
  const a=(1-(n===2?5:3)*b)/n,t=Array(n).fill(0n);
  let num=Array(n).fill(0n);
  t[1]=1n;num[0]=1n;
  for(let i=0;i<b;i++)num=multiply(num,t,P);
  return characteristic(num,2n**BigInt(-a),P);
}
function determinant(a) {
  const n=a.length;
  let prior=1n,sign=1n;
  for(let k=0;k<n-1;k++){
    let p=k;
    while(p<n&&a[p][k]===0n)p++;
    if(p===n)return 0n;
    if(p!==k){[a[p],a[k]]=[a[k],a[p]];sign=-sign;}
    for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
      const value=a[i][j]*a[k][k]-a[i][k]*a[k][j];
      if(value%prior)throw Error("nonintegral Bareiss division");
      a[i][j]=value/prior;
    }
    prior=a[k][k];
    for(let i=k+1;i<n;i++)a[i][k]=0n;
  }
  return sign*a[n-1][n-1];
}
function discriminant(P) {
  const f=P.slice().reverse(), n=f.length-1;
  const g=f.slice(0,-1).map((c,i)=>c*BigInt(n-i));
  const a=Array.from({length:2*n-1},()=>Array(2*n-1).fill(0n));
  for(let i=0;i<n-1;i++)f.forEach((c,j)=>{a[i][i+j]=c;});
  for(let i=0;i<n;i++)g.forEach((c,j)=>{a[n-1+i][i+j]=c;});
  return (-1n)**BigInt(n*(n-1)/2)*determinant(a);
}

let t=[-32n,0n,1n];
for(let k=1;k<=5;k++){
  const f=uniformizer(t);
  if((f[0]!==2n&&f[0]!==-2n)||f.slice(0,-1).some(c=>c%2n))throw Error("uniformizer is not Eisenstein");
  const d=discriminant(f);
  let v=0,odd=d;
  if(!odd)throw Error("vanishing discriminant");
  while(odd%2n===0n){odd/=2n;v++;}
  if(v!==(k+1)*2**k-1)throw Error("wrong 2-adic discriminant");
  console.log({k,degree:f.length-1,constant:String(f[0]),localDiscriminantExponent:v,polynomial:k<=3?f.map(String):undefined});
  if(k<5)t=advance(t);
}
