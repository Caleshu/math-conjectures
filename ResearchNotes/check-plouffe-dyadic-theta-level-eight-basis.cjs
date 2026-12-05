
function mul(a,b){
  const result=Array(15).fill(0n);
  for(let i=0;i<8;i++)for(let j=0;j<8;j++)result[i+j]+=a[i]*b[j];
  for(let i=14;i>=8;i--)result[i-8]+=2n*result[i];
  return result.slice(0,8);
}
function prod(a,b){
  const lo=mul(a.slice(0,8),b.slice(0,8)), hi=mul(a.slice(8),b.slice(8));
  const c=mul(a.slice(0,8),b.slice(8)),d=mul(a.slice(8),b.slice(0,8));
  const aa=[0n,0n,1n,0n,1n,0n,0n,1n], bb=[0n,1n,0n,1n,0n,0n,1n,0n];
  const ca=mul(hi,aa),cb=mul(hi,bb);
  return lo.map((v,i)=>v-cb[i]).concat(c.map((v,i)=>v+d[i]-ca[i]));
}
function char(x){
  let powers=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>i===j?1n:0n));
  const traces=[16n], f=[1n];
  for(let i=1;i<=16;i++){
    powers=powers.map(a=>prod(a,x));
    traces.push(powers.reduce((s,row,j)=>s+row[j],0n));
    const c=f.reduce((s,h,j)=>s+h*traces[i-j],0n);
    if(c%BigInt(i))throw Error("nonintegral Newton division");
    f.push(-c/BigInt(i));
  }
  return f.reverse();
}
function determinant(a){
  const n=a.length;
  let old=1n,sign=1n;
  for(let k=0;k<n-1;k++){
    let pivot=k;
    while(pivot<n&&!a[pivot][k])pivot++;
    if(pivot===n)return 0n;
    if(pivot!==k){[a[pivot],a[k]]=[a[k],a[pivot]];sign=-sign;}
    for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
      const value=a[i][j]*a[k][k]-a[i][k]*a[k][j];
      if(value%old)throw Error("nonintegral determinant");
      a[i][j]=value/old;
    }
    old=a[k][k];
    for(let i=k+1;i<n;i++)a[i][k]=0n;
  }
  return sign*a[n-1][n-1];
}
function disc(P){
  const f=P.slice().reverse(),n=f.length-1,g=f.slice(0,-1).map((c,i)=>c*BigInt(n-i));
  const matrix=Array.from({length:2*n-1},()=>Array(2*n-1).fill(0n));
  for(let i=0;i<n-1;i++)f.forEach((c,j)=>{matrix[i][i+j]=c;});
  for(let i=0;i<n;i++)g.forEach((c,j)=>{matrix[n-1+i][i+j]=c;});
  return (-1n)**BigInt(n*(n-1)/2)*determinant(matrix);
}
function basis(index){
  return Array.from({length:16},(_,i)=>i===index?1n:0n);
}
const w=basis(8), f=char(w), d=disc(f);
let odd=d, v=0;
while(odd%2n===0n){odd/=2n;v++;}
if (v !== 66 || f[0] !== -2n || f.slice(0,-1).some(c => c % 2n)) throw Error("Eisenstein discriminant check");
console.log({wPolynomial:f.map(String),localDiscriminant:v,oddDiscriminant:String(odd)});
