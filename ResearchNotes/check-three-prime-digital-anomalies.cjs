const run = () => {
function gcd(a,b){while(b!==0n)[a,b]=[b,a%b];return a<0n?-a:a;}
class Fraction {
  constructor(n,d=1n){const g=gcd(n,d)*(d<0n?-1n:1n); this.n=n/g;this.d=d/g;}
  add(t){return new Fraction(this.n*t.d+t.n*this.d,this.d*t.d);}
  sub(t){return new Fraction(this.n*t.d-t.n*this.d,this.d*t.d);}
  mul(t){return new Fraction(this.n*t.n,this.d*t.d);}
  div(t){return new Fraction(this.n*t.d,this.d*t.n);}
  gt(t){return this.n*t.d>t.n*this.d;}
  nearest(){return this.n<0n?-new Fraction(-this.n,this.d).nearest():(2n*this.n+this.d)/(2n*this.d);}
}
const F = (n,d)=>new Fraction(n,d);
const dot=(a,b)=>a.reduce((sum,x,i)=>sum.add(x.mul(b[i])),F(0n));
function gramSchmidt(basis){
  const perpendicular=[], norm=[], mu=[];
  for(const vector of basis){
    const original=vector.map(x=>F(x));
    let residual=original;
    const row=[];
    for(let j=0;j<perpendicular.length;j++){
      const multiple=dot(original,perpendicular[j]).div(norm[j]);
      row.push(multiple);
      residual=residual.map((x,i)=>x.sub(multiple.mul(perpendicular[j][i])));
    }
    perpendicular.push(residual);
    norm.push(dot(residual,residual));
    mu.push(row);
  }
  return {norm,mu};
}
function reduceBasis(input){
  const basis=input.map(row=>row.slice());
  for(let k=1;k<basis.length;){
    for(let j=k-1;j>=0;j--){
      const factor=gramSchmidt(basis).mu[k][j].nearest();
      basis[k]=basis[k].map((x,i)=>x-factor*basis[j][i]);
    }
    const {norm,mu}=gramSchmidt(basis);
    const multiple=mu[k][k-1];
    if (F(3n,4n).sub(multiple.mul(multiple)).mul(norm[k-1]).gt(norm[k])){
      [basis[k-1],basis[k]]=[basis[k],basis[k-1]];
      k=Math.max(1,k-1);
    }else{
      k++;
    }
  }
  return basis;
}
const SCALE=10n**125n;
function logRatio(a,b){
  const x=a-b,y=a+b;
  if (!(b<=a&&a<=2n*b&&SCALE<3n**400n)) throw Error("series");
  let low=0n;
  for(let j=1n;j<400n;j+=2n)low+=2n*SCALE*x**j/(j*y**j);
  return [low,low+201n];
}
function log(n){
  const e=BigInt(n.toString(2).length-1);
  const [lo2,hi2]=logRatio(2n,1n);
  const [lo,hi]=logRatio(n,2n**e);
  return [e*lo2+lo,e*hi2+hi];
}
function scaledLog(p,M){
  const [lo,hi]=log(p);
  if(lo*M/SCALE!==hi*M/SCALE)throw Error("floor");
  return lo*M/SCALE;
}
function certify(primes,M,K,kLimit){
  if(30n**(K/2n)<=2n*M)throw Error("upper bound");
  const [a,b,c]=primes.map(p=>scaledLog(p,M));
  const basis=reduceBasis([[1n,0n,a],[0n,1n,b],[0n,0n,c]]);
  const {norm}=gramSchmidt(basis);
  const bound=F((50n*kLimit)**2n);
  if(!norm.every(n=>n.gt(bound)))throw Error(primes+" short vector bound");
  return norm.map(n=>(n.n/n.d).toString().length);
}
function exact(base,primes,exponents){
  const witnesses=[];
  for(let k=1n;k<30n;k++){
    const n=base**k;
    const [powersP,powersQ,powersR]=primes.map((p,i)=>{
      const values=[1n];
      for(let j=1n;j<=3n*exponents[i]*k;j++)values.push(values[values.length-1]*p);
      return values;
    });
    for(const p of powersP){
      if(p>=n)break;
      let r=powersR.length-1;
      for(const q of powersQ){
        if(p*q>=n)break;
        while(p*q*powersR[r]>=n)r--;
        for(let i=r;i>=0;i--){
          const d=p*q*powersR[i];
          const y=n-d;
          if(y*y>=d)break;
          const numerator=n*y*y;
          if(numerator%d===0n&&numerator/d>=n/base){
            const x=numerator/d;
            if(!(x<n&&n*x===n*y*y+x*y))throw Error("witness");
            witnesses.push([base,k,x,y].join(","));
          }
        }
      }
    }
  }
  return witnesses;
}
const results=[];
for(const base of [30n,42n,60n,66n,70n,78n,84n,90n]){
  let remaining=base;
  const primes=[],exponents=[];
  for(let p=2n;remaining>1n;p++){
    let a=0n;
    while(remaining%p===0n){remaining/=p;a++;}
    if(a>0n){primes.push(p);exponents.push(a);}
  }
  const first=certify(primes,10n**100n,200n,10n**23n);
  const second=certify(primes,10n**18n,30n,200n);
  results.push({base:Number(base),first,second,witnesses:exact(base,primes,exponents)});
}
return results;
};
console.log(run());
