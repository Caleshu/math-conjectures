function pair(n,p){
  if(n===0)return [0,1];
  const [a,b]=pair(Math.floor(n/2),p);
  const c=((a*(2*b-a))%p+p)%p;
  const d=(a*a+b*b)%p;
  return n%2?[d,(c+d)%p]:[c,d];
}
const f=(n,p)=>pair(n,p)[0];
const l=(n,p)=>{const [a,b]=pair(n,p);return ((2*b-a)%p+p)%p;};
function primes(limit){
  const result=[];
  for(let n=2;n<=limit;n++)if(!result.some(p=>p*p<=n&&n%p===0))result.push(n);
  return result;
}
function pisano(p){
  let a=0,b=1,t=0;
  do{[a,b]=[b,(a+b)%p];t++;}while(a!==0||b!==1);
  return t;
}
function calculate(p){
 const split=p%5===1||p%5===4;
 const q=p+(split?-1:1);
 let rank=1;
 while(f(rank,p))rank++;
 const absent=rank%2===1;
 const original=split?q%4===0&&f(q/2,p)===0&&f(q/4,p)===0:f(q,p)===0&&f(q/2,p)===0;
 return [p,rank,absent,original,pisano(p),q,split];
}
function assert(condition, description){
  if(!condition)throw new Error(description);
}
let primeCount=0, progressionCount=0;
const falsePositives=[];
for(const p of primes(4999).filter(p=>p>=5)){
  primeCount++;
  const [,rank,absent,original,period,q,split]=calculate(p);
  assert(absent===(period%4===0&&period%8!==0), "Period criterion at "+p);
  if(p!==5){
    let oddPart=q;
    while(oddPart%2===0)oddPart/=2;
    assert(absent===(f(oddPart,p)===0), "Odd-part criterion at "+p);
    assert(!absent||original, "Necessary direction at "+p);
    if(original&&!absent)falsePositives.push(p);
  }
  if(!absent&&p<=100){
    for(let m=1;m<=3;m++){
      for(let i=0;i<6;i++){
        const index=(rank/2)*p**(m-1)*(2*i+1);
        assert(l(index,p**m)===0, "Forberg progression at "+p+", "+m+", "+i);
        progressionCount++;
      }
    }
  }
}
assert(falsePositives[0]===401,"Expected smallest false positive 401");
console.log(JSON.stringify({primeCount,progressionCount,firstFalsePositives:falsePositives.slice(0,5),residues401:[50,100,200].map(n=>[n,f(n,401),l(n,401)])}));
