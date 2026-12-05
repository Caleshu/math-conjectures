const degrees=[1,2,4];
const count=a=>a.reduce((s,v)=>s+v,0);
const weight=a=>a.reduce((s,v,i)=>s+degrees[i]*v,0);
const choose2=n=>n*(n-1)/2;
function minimalIndex(p,groups) {
  const max=degrees.findLast((_,i)=>groups[i]>0);
  const memo=new Map(), shapes=new Map();
  function children(e) {
    if(shapes.has(e))return shapes.get(e);
    const q=p**e;
    const types=[[e,q]];
    if(2*e<=max)types.push([2*e,(q*q-q)/2]);
    if(4*e<=max)types.push([4*e,(q**4-q*q)/4]);
    shapes.set(e,types);
    return types;
  }
  function allocationOptions(e,n,forbidWhole) {
    const maxes=n.map((v,i)=>degrees[i]%e===0?v:0);
    const out=[];
    for(let a=0;a<=maxes[0];a++)for(let b=0;b<=maxes[1];b++)for(let c=0;c<=maxes[2];c++){
      if(forbidWhole&&a===n[0]&&b===n[1]&&c===n[2])continue;
      const g=[a,b,c];
      out.push([g,best(e,g)]);
    }
    return out;
  }
  function distribute(e,n,isRoot=false) {
    const [a,b,c]=n, s1=(b+1)*(c+1),s2=c+1,dim=(a+1)*s1;
    const index=(i,j,k)=>i*s1+j*s2+k;
    let costs=Array(dim).fill(Infinity);
    costs[0]=0;
    for(const [child,number] of children(e)){
      const opts=allocationOptions(child,n,!isRoot&&child===e);
      for(let j=0;j<Math.min(number,count(n));j++){
        const next=Array(dim).fill(Infinity);
        for(let A=0;A<=a;A++)for(let B=0;B<=b;B++)for(let C=0;C<=c;C++){
          const value=costs[index(A,B,C)];
          if(!Number.isFinite(value))continue;
          for(const [[u,v,w],extra] of opts){
            if(A+u>a||B+v>b||C+w>c)continue;
            const i=index(A+u,B+v,C+w);
            next[i]=Math.min(next[i],value+extra);
          }
        }
        costs=next;
      }
    }
    return costs.at(-1);
  }
  function best(e,n) {
    if(weight(n)<=e)return 0;
    const key=[e,...n].join(",");
    if(memo.has(key))return memo.get(key);
    const own=e*choose2(weight(n)/e);
    const result=own+distribute(e,n);
    memo.set(key,result);
    return result;
  }
  return distribute(1,groups,true);
}
function groupsFor(k,p,full) {
  const n=2**k;
  if(!full||k%2===0)return p%8===3?[0,n/2,0]:[2,(n-2)/2,0];
  if(p%16===3||p%16===11)return [0,0,n/2];
  if(p%16===7)return [0,n,0];
  if(p%16===15)return [4,n-2,0];
  throw Error("the prime must be inert in the Gaussian field");
}
const rows=[];
for(let k=2;k<=7;k++){
  const n=2**k;
  const primes=[3,7,11,19,23,31];
  for(const full of [false,true]){
    if(full&&k%2===0)continue;
    const output={k,field:full?"multiplier":"square",factors:[]};
    for(const p of primes){
      const g=groupsFor(k,p,full);
      const obstruction=g[0]>p||g[1]>(p*p-p)/2||g[2]>(p**4-p*p)/4;
      if(!obstruction)continue;
      const valuation=minimalIndex(p,g);
      if(!(valuation>0))throw Error("positive index valuation expected");
      output.factors.push([p,valuation]);
    }
    rows.push(output);
  }
}
console.log(JSON.stringify(rows));
