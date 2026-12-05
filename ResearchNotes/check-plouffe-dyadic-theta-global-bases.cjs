
function scalar(n,e=0) {
  if(n===0n)return [0n,0];
  if(e<0)return [n<<BigInt(-e),0];
  while(e>0&&n%2n===0n){n/=2n;e--;}
  return [n,e];
}
const Q={
  zero:[[0n,0]],one:[[1n,0]],
  add(a,b){const [u,i]=a[0],[v,j]=b[0],e=Math.max(i,j);return [scalar((u<<BigInt(e-i))+(v<<BigInt(e-j)),e)];},
  neg(a){return [[-a[0][0],a[0][1]]];},
  mul(a,b){return [scalar(a[0][0]*b[0][0],a[0][1]+b[0][1])];},
  inv(a){let [n,e]=a[0];if(!n)throw Error("zero inverse");while(n%2n===0n){n/=2n;e--;}if(n!==1n&&n!==-1n)throw Error("nondyadic inverse");return [scalar(n,-e)];},
};
function constant(F,n){return F.one.map(([x,e])=>scalar(x*n,e));}
function extend(F,delta){
  const n=F.one.length;
  const embed=x=>x.concat(F.zero);
  const add=(a,b)=>F.add(a.slice(0,n),b.slice(0,n)).concat(F.add(a.slice(n),b.slice(n)));
  const mul=(a,b)=>{
    const x=a.slice(0,n),y=a.slice(n),z=b.slice(0,n),w=b.slice(n);
    return F.add(F.mul(x,z),F.mul(delta,F.mul(y,w))).concat(F.add(F.mul(x,w),F.mul(y,z)));
  };
  const neg=a=>a.map(([i,e])=>[-i,e]);
  const inv=a=>{
    const x=a.slice(0,n),y=a.slice(n);
    const norm=F.add(F.mul(x,x),F.neg(F.mul(delta,F.mul(y,y))));
    const inverse=F.inv(norm);
    return F.mul(x,inverse).concat(F.neg(F.mul(y,inverse)));
  };
  return {embed,gen:F.zero.concat(F.one),zero:embed(F.zero),one:embed(F.one),add,mul,neg,inv};
}
function power(F,a,k){
  let z=F.one;
  for(let i=0;i<k;i++)z=F.mul(z,a);
  return z;
}
function integral(a){return a.every(([,e])=>e===0);}
function residue(a){if(!integral(a))throw Error("expected an integral element");return Number((a[0][0]%2n+2n)%2n);}
function valuation(F,a){
  if(a.every(([n])=>n===0n))throw Error("zero has no finite valuation");
  let v=0;
  const inverse=F.inv(F.gen);
  while(!residue(a)){a=F.mul(a,inverse);v++;}
  return v;
}
let F=extend(Q,constant(Q,2n));
let t=F.mul(constant(F,4n),F.gen), A=null, B=null;
const output=[];
for(let k=1;k<=6;k++){
  const mu=k===1?5:3;
  if(valuation(F,t)!==mu)throw Error("wrong t valuation");
  if(k>=2){
    const D=F.add(F.mul(A,A),F.neg(F.mul(constant(F,4n),B)));
    const av=valuation(F,A), bv=valuation(F,B), dv=valuation(F,D);
    if(av!==2||bv!==1||dv!==4)throw Error("wrong basis valuations");
    output.push({k,baseDegree:F.one.length,multiplierTowerDegree:2*F.one.length,aValuation:av,bValuation:bv,relativeDiscriminant:dv});
  }
  if(k===6)break;
  const f=power(F,F.gen,(mu-1)/2), delta=F.mul(t,F.inv(F.mul(f,f)));
  if(valuation(F,delta)!==1)throw Error("not Eisenstein");
  const G=extend(F,delta), tau=G.gen, tau2=G.embed(delta);
  const newT=G.mul(G.mul(tau,G.embed(f)),G.embed(F.add(F.one,F.mul(constant(F,4n),F.inv(t)))));
  if(k===1){
    A=G.add(power(G,tau,2),power(G,tau,3));
    B=tau;
  }else{
    const delta2=F.mul(delta,delta);
    const eta=residue(F.mul(F.add(B,delta),F.inv(delta2)));
    const c=G.add(tau,G.mul(constant(G,BigInt(eta)),tau2));
    const a=G.embed(A), b=G.embed(B), inv2=G.inv(tau2);
    A=G.mul(G.add(a,G.mul(constant(G,2n),c)),inv2);
    B=G.mul(G.add(G.add(G.mul(c,c),G.mul(a,c)),b),G.mul(inv2,inv2));
    output.at(-1).nextCorrection=eta;
  }
  F=G;t=newT;
}
console.log(JSON.stringify(output));
