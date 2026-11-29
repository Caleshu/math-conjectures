// Node.js. Exact exhaustive check of Mandal's four-prime case.
const isPrime = p => {
  if (p < 2) return false;
  for (let d=2; d*d<=p; ++d) if (p%d===0) return false;
  return true;
};
function check(k0, startingPrimes) {
  const k=BigInt(k0), seen=new Set();
  let leaves=0;
  function factors(P,A,E=0) {
    let N=1n,T=k;
    for (let i=0;i<P.length;++i) {
      const p=BigInt(P[i]), e=A[i]||E, x=e ? p**BigInt(e-1) : 1n;
      N*=p*x; T*=(p-1n)*x+(e?1n:0n);
    }
    return [N,T];
  }
  function visit(P,A) {
    const key=JSON.stringify([P,A]);
    if (seen.has(key)) return;
    seen.add(key);
    const [N,T]=factors(P,A);
    const m=4-P.length, U=A.flatMap((e,i)=>e ? [] : [i]);
    if (!m&&!U.length) {
      ++leaves;
      if (N-T===1n) throw Error("Solution: "+key);
      return;
    }
    let Q=0;
    if (T>=N) {
      if (!m) return;
      if (T===N) throw Error("Unexpected equal limit");
      Q=Number(BigInt(m)*T/(T-N)+1n);
      if (!Number.isSafeInteger(Q)) throw Error("Cutoff is too large");
    } else {
      let E=2;
      if (m) {
        Q=2;
        while(BigInt(Q)**2n*(N-T)<=4n*N) Q*=2;
        if (!Number.isSafeInteger(Q)) throw Error("Cutoff is too large");
      }
      for (;;++E) {
        const [a,b]=factors(P,A,E);
        if (m ? BigInt(Q)**2n*(a-b)>a : a-b>1n) break;
      }
      for (const i of U) for(let e=2;e<E;++e) {
        const B=A.slice(); B[i]=e; visit(P,B);
      }
    }
    for (let p=(P.at(-1)??2)+1;p<Q;++p)
      if (isPrime(p) && k%BigInt(p)!==0n) visit([...P,p],[...A,0]);
  }
  visit(startingPrimes,startingPrimes.map(()=>0));
  return {states:seen.size,leaves};
}
console.log("odd",check(2,[]));
for (const r of [11,13,17,19,23,29,31]) console.log("even",r,check(3,[2,5,7,r]));
