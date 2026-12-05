
function inverse(a,m) {
  for(let x=1;x<m;x+=2)if((a*x)%m===1)return x;
  throw Error("odd residue has no inverse");
}
function slopeLog(k) {
  const modulus=2**(k+1), order=2**k, out=new Map();
  let t=0;
  for(let i=0;i<order;i++){
    if(out.has(t))throw Error("slope generator has too short an orbit");
    out.set(t,i);
    t=((t+2)*inverse((1-2*t+2*modulus)%modulus,modulus))%modulus;
  }
  return out;
}
function cycleSizes(size,next) {
  const seen=new Uint8Array(size), counts=new Map();
  for(let i=0;i<size;i++){
    if(seen[i])continue;
    let n=0, j=i;
    do {
      if(seen[j])throw Error("not a permutation");
      seen[j]=1;
      j=next(j);n++;
    }while(j!==i);
    counts.set(n,(counts.get(n)??0)+1);
  }
  return counts;
}
function finiteIrreducibles(p,d) {
  const q=BigInt(p), degree=BigInt(d);
  return d===1?q:(q**degree-q**(degree/2n))/degree;
}
function obstructed(counts,p) {
  return [...counts].some(([d,count])=>BigInt(count)>finiteIrreducibles(p,d));
}
function predictedF(n,p) {
  if(p%8===3)return n>p*(p-1);
  if(p%8===7)return n-2>p*(p-1);
  return false;
}
function predictedM(k,n,p) {
  if(k===1)return false;
  if(k%2===0)return predictedF(n,p);
  if(p%16===3||p%16===11)return 2*n>p**4-p*p;
  if(p%16===7)return 2*n>p*(p-1);
  if(p%16===15)return 2*(n-2)>p*(p-1);
  return false;
}
const prime=[];
for(let p=3;p<=499;p+=2){
  if(!Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).some(d=>p%d===0))prime.push(p);
}
const cyclotomic=new Map([[1,0],[15,0],[5,1],[11,1],[9,2],[7,2],[13,3],[3,3]]);
const output=[];
for(let k=1;k<=12;k++){
  const n=2**k, modulus=2*n, logarithm=slopeLog(k);
  const commonF=[],commonM=[];
  for(const p of prime){
    let shift=0;
    const split=p%4===1, e=cyclotomic.get(p%16);
    if(split){
      for(let b=2;b*b<p;b+=2){
        const a=Math.sqrt(p-b*b);
        if(!Number.isInteger(a))continue;
        shift=logarithm.get((b*inverse(a,modulus))%modulus);
        break;
      }
      if(shift===undefined)throw Error("split slope missing");
    }else shift=p%8===7?0:1;
    const move=i=>(shift+(split?i:-i)+n)%n;
    const f=obstructed(cycleSizes(n,move),p);
    let m=f;
    if(k===1) m=obstructed(cycleSizes(4,i=>(i+e)%4),p);
    else if(k%2) m=obstructed(cycleSizes(2*n,label=>{
      const i=label>>1, j=(i%2)+2*(label%2), y=move(i), z=(j+e)%4;
      if(y%2!==z%2)throw Error("incompatible quadratic restriction");
      return 2*y+(z>>1);
    }),p);
    if(f!==predictedF(n,p)||m!==predictedM(k,n,p))throw Error("threshold mismatch");
    if(f)commonF.push(p);
    if(m)commonM.push(p);
  }
  output.push({k,commonF,commonM});
}
console.log(JSON.stringify({primeCount:prime.length,output}));
