"use strict";
const assert=(p,message)=>{if(!p)throw Error(message);};
const R=(a,b=1)=>[BigInt(a),BigInt(b)];
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const neg=([a,b])=>[-a,b];
const sub=(a,b)=>add(a,neg(b));
const mul=([a,b],[c,d])=>[a*c,b*d];
const div=([a,b],[c,d])=>[a*d,b*c];
const pow=([a,b],n)=>[a**BigInt(n),b**BigInt(n)];
const lt=([a,b],[c,d])=>a*d<c*b;
function expBounds(x){
  let term=R(1),sum=term;
  for(let k=1;k<=16;k++){
    term=div(mul(term,x),R(k));
    sum=add(sum,term);
  }
  const firstOmitted=div(mul(term,x),R(17));
  return [sum,add(sum,div(firstOmitted,sub(R(1),div(x,R(18)))))];
}
const low=R(43,1000), high=R(44,1000), thetaUpper=R(109,100);
assert(lt(expBounds(R(22,7))[1],div(R(1),low)),"lower q bound");
assert(lt(div(R(1),high),expBounds(R(157,50))[0]),"upper q bound");
assert(lt(add(R(1),div(mul(R(2),high),sub(R(1),pow(high,3)))),thetaUpper),"theta upper bound");
const literal294Lower=sub(div(R(768),pow(thetaUpper,4)),div(R(1),pow(low,2)));
const printed294Upper=mul(R(768),pow(high,2));
assert(lt(printed294Upper,literal294Lower),"A319294 inequality");
const printed306Lower=div(mul(R(2**20),pow(low,4)),pow(thetaUpper,20));
assert(lt(R(1),add(mul(sub(R(1),pow(high,4)),printed306Lower),mul(R(232),pow(low,2)))),"A319306 inequality");
for(const [id,value] of [["A007191",8],["A007246",32],["A029845",32],["A007267",648],["A107080",40]]){
  if(value===8)assert(lt(R(value),div(R(1),high)),id);
  else assert(lt(mul(R(value),high),sub(R(value),div(R(1),low))),id);
}
const q=Math.exp(-Math.PI);
function product(x,term){
  let a=1;
  for(let n=1;n<=40;n++)a*=term(x**n,n);
  return a;
}
const odds=product(q,(term,n)=>1-q**(2*n-1));
const t=odds**24/q;
const theta=(x,shift=0,sign=1)=>[0,1,2,3,4,5].reduce((v,j)=>v+(j===0&&shift===0?1:2)*sign**j*x**((j+shift)**2),0);
const T=theta(q),j2=theta(q,1/2),j4=theta(q,0,-1);
const delta=q**2*product(q*q,x=>1-x)**24;
const eta=(x)=>x**(1/24)*product(x,y=>1-y);
const comparisons=[
 ["A007191",t,8,1],
 ["A007246",t+24,32,1],
 ["A029845",16*(T/j2)**4,32,1],
 ["A007267",t+4096/t+128,648,1],
 ["A107080",(eta(q*q)**2/(eta(q)*eta(q**4)))**24-24,40,1],
 ["A319294",128*((T**4+j4**4)/j2**8+(j4**4-j2**4)/T**8),768/T**4,2],
 ["A319306",(7*j4**20*j2**8+7*j4**24*j2**4+2*j4**28)/(2*delta**2),2**20/T**20,4],
 ["A000521",(t+256)**3/t**2,66**3,1]
];
for(const [id,direct,F,pole] of comparisons){
  assert(Math.abs(direct/F-1)<1e-11,id+" numerical check");
  if(id!=="A000521")console.log(id,{printed:q**pole*F,literal:F-q**(-pole)+(pole===4?232*q**-2:0)});
}
console.log("A000521 includes its pole and passes");
