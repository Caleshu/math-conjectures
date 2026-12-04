const radicands=[2n,3n,5n];
const integer=(n)=>[BigInt(n),0n,0n,0n,0n,0n,0n,0n];
const radical=(i)=>integer(0).map((v,j)=>j===(1<<i)?1n:v);
const plus=(a,b)=>a.map((x,i)=>x+b[i]);
const scale=(a,n)=>a.map(x=>x*BigInt(n));
const minus=(a,b)=>plus(a,scale(b,-1));
function times(a,b){
  const out=integer(0);
  for(let i=0;i<8;i++)for(let j=0;j<8;j++){
    let c=a[i]*b[j];
    for(let k=0;k<3;k++)if((i&j)&(1<<k))c*=radicands[k];
    out[i^j]+=c;
  }
  return out;
}
function power(a,e){
  let result=integer(1);
  while(e>0){
    if(e%2)result=times(result,a);
    a=times(a,a);
    e=Math.floor(e/2);
  }
  return result;
}
const one=integer(1),u=radical(0),r=radical(1),s=radical(2);
const U=plus(integer(2),u),V=plus(one,r),W=plus(one,s),F=minus(integer(5),s);
const P="pi",G="gamma";
const expr=(...terms)=>terms;
const concat=(...parts)=>parts.flat();
const scaled=(x,m)=>x.map(([a,e])=>[a,e*m]);
const ratio8=expr([integer(2),1/4],[P,1/2],[G,-1],[minus(integer(2),u),1/2]);
const CbyB=expr([integer(2),1/4],[P,1/2],[integer(3),-1/8],[minus(r,one),1/2],[G,-1]);
const AB=expr([integer(2),1/2],[integer(3),-1/4],[G,2]);
const CA=concat(CbyB,AB);
const A3B2C=concat(CbyB,scaled(AB,3));
const ratio5=expr([integer(2),12/5],[P,1],[minus(integer(10),scale(s,2)),-1/2],[minus(s,one),1],[W,-1]);
const T=expr([P,1/4],[G,-1]);
const theta={
  1:T,
  2:concat(T,expr([U,1/2],[integer(2),-1])),
  3:concat(T,expr([minus(scale(r,6),integer(9)),-1/4])),
  5:concat(T,expr([minus(scale(s,5),integer(10)),-1/2]))
};
const cases=[
 ["A320069",[-1,-2],concat(expr([integer(4),1],[P,1/2],[minus(integer(2),u),1/2],[U,-1]),scaled(ratio8,-2))],
 ["A320070",[-1,-2,-3],concat(expr([integer(32),1],[integer(9),-1],[P,15/4],[r,1],[minus(integer(2),u),1/2],[V,-1],[plus(integer(17),scale(u,12)),-1],[integer(12),1]),scaled(ratio8,-8),scaled(A3B2C,-1))],
 ["A236928",[1,1,1,2],concat(expr([integer(8),-1],[plus(integer(3),scale(u,2)),1],[U,1/2],[P,-1]),scaled(ratio8,4))],
 ["A034933",[1,1,3],concat(expr([integer(8),-1],[P,1/4],[r,1],[u,1],[V,1],[G,-8]),A3B2C)],
 ["A320124",[1,1,2,3],concat(expr([integer(128),-1],[integer(2),3/4],[U,3],[V,1],[P,-2]),CA,scaled(ratio8,5))],
 ["A320126",[1,1,2,5],concat(expr([integer(6400),-1],[u,1],[integer(5),3/4],[plus(integer(3),scale(u,2)),1],[F,3/2],[U,1/2],[W,3],[P,-1]),scaled(ratio8,4))],
 ["A320138",[1,2,3,3],concat(expr([integer(128),-1],[plus(scale(u,7),integer(10)),1],[plus(integer(2),r),1],[u,1],[U,1/2],[P,-3]),scaled(CA,2),scaled(ratio8,6))],
 ["A320140",[1,2,3,5],concat(expr([integer(128),1],[integer(15),-1],[minus(integer(3),r),1],[integer(10),1/4],[minus(integer(2),u),9/2],[plus(integer(5),scale(s,2)),1],[integer(2),-1],[P,4],[U,-1/2],[F,3/2],[W,-3]),scaled(ratio8,-9),scaled(A3B2C,-1))],
 ["A320147",[1,1,3,5],concat(expr([integer(320),-1],[integer(2),1/10],[integer(5),1/4],[V,1],[plus(integer(5),s),1],[W,2],[P,-1/2],[G,-5]),CA,ratio5)],
 ["A320149",[1,2,2,2],concat(expr([integer(16),-1],[plus(integer(3),scale(u,2)),1],[U,1/2],[P,-1],[minus(integer(2),u),-1]),scaled(ratio8,4))],
 ["A320150",[1,2,2,3],concat(expr([integer(48),-1],[integer(3),3/4],[integer(2),1/4],[U,3/2],[minus(r,one),-1],[minus(u,one),-1],[P,-1]),CbyB,scaled(ratio8,3))],
 ["A320151",[1,2,2,5],concat(expr([integer(25600),-1],[integer(5),3/4],[plus(integer(3),scale(u,2)),1],[u,1],[F,3/2],[scale(U,2),1],[W,3],[P,-1]),scaled(ratio8,4))]
];
for(const [id,levels,actual] of cases){
  const reference=concat(...levels.map(n=>scaled(theta[Math.abs(n)],Math.sign(n))));
  const expected=id==="A320140"?scaled(reference,-1):reference;
  let left=integer(1),right=integer(1),pi=0,gamma=0;
  for(const [base,exp] of concat(actual,scaled(expected,-1))){
    const n=exp*40;
    if(!Number.isInteger(n))throw Error("exponent outside denominator 40");
    if(base===P){pi+=n;continue;}
    if(base===G){gamma+=n;continue;}
    if(n>0)left=times(left,power(base,n));
    if(n<0)right=times(right,power(base,-n));
  }
  if(pi||gamma||left.some((value,i)=>value!==right[i]))throw Error(id+" failed");
}
console.log({checked:cases.length,refuted:"A320140 (printed value is the exact reciprocal)",ids:cases.map(([id])=>id)});
