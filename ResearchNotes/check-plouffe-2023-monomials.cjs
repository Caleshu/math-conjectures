'use strict';
function requireThat(condition,label){if(!condition)throw Error(label);}
const gcd=(a,b)=>b?gcd(b,a%b):a;
function properUnitary(n){
  let sum=0;
  for(let d=1;d<n;d++)if(n%d===0&&gcd(d,n/d)===1)sum+=d;
  return sum;
}
const divisors=[2,3,7];
function rem(p,q){
  const deg=x=>31-Math.clz32(x);
  while(p&&deg(p)>=deg(q))p^=q<<(deg(p)-deg(q));
  return p;
}
function stern(n){
  if(n<2)return [n];
  if(n%2===0)return [0,...stern(n/2)];
  const a=stern((n-1)/2),b=stern((n+1)/2);
  return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0)+(b[i]??0));
}
const mod2=a=>a.reduce((m,c,i)=>m|((c%2)<<i),0);
for(const [n,k,index] of [[6,4,19],[10,4,49]]){
  requireThat(n*(n-1)/2+k===index&&n*n%k===0&&n%k!==0,"triangle witness");
}
for(const [m,n] of [[6,6],[30,42],[42,54],[54,30]])
  requireThat(properUnitary(m)===n,"unitary cycle");
for(const [n,factor,binaryR,sternR] of [[25,5,2,3],[55,5,1,1],[65,5,1,2]]){
  requireThat(n%factor===0&&factor>1&&factor<n,"compositeness");
  const b=stern(n);
  requireThat(b.at(-1)===1&&b.length<=6,"monic Stern polynomial");
  requireThat(divisors.map(d=>rem(mod2(b),d)).join()===[1,1,sternR].join(),"Stern remainders");
  if(n!==65)requireThat(divisors.map(d=>rem(n,d)).join()===[1,1,binaryR].join(),"binary remainders");
  else requireThat(n===((1<<6)|1),"binary factorization input"); // x^6+1=(x^2+1)(x^4-x^2+1)
}
console.log("All eight positive coefficient witnesses and the index-65 disagreement passed.");
