const run = (limit) => {
  function gcd(a, b) {
    while (b) [a,b] = [b,a%b];
    return a;
  }
  function primesThrough(n) {
    const composite = new Uint8Array(n+1);
    const primes = [];
    for (let p=2; p<=n; p++) {
      if (composite[p]) continue;
      primes.push(p);
      for (let j=p*p;j<=n;j+=p) composite[j]=1;
    }
    return primes;
  }
  function coefficients(degree) {
    let values=Array(degree+1).fill(0n);
    values[0]=691n;
    for(let i=1;i<=degree;i++){
      const contribution=65520n*BigInt(i)**11n;
      for(let n=i;n<=degree;n+=i) values[n]+=contribution;
    }
    const terms=[];
    for(let j=1;j*(j+1)/2<=degree;j++){
      terms.push([j*(j+1)/2, (j%2? -1n:1n)*BigInt(2*j+1)]);
    }
    for(let pass=0;pass<8;pass++){
      const quotient=Array(degree+1).fill(0n);
      for(let n=0;n<=degree;n++){
        let value=values[n];
        for(const [power,coefficient] of terms){
          if(power>n) break;
          value-=coefficient*quotient[n-power];
        }
        quotient[n]=value;
      }
      values=quotient;
    }
    values[1]+=432000n;
    return values.map(x=>{
      if(x%691n!==0n)throw Error("691 divide");
      return x/691n;
    });
  }
  function isPowerOfExponent(x, p, bitLength) {
    const exponent=BigInt(p);
    let root=1n << BigInt(Math.ceil(bitLength/p));
    for(;;){
      const next=((exponent-1n)*root+x/root**(exponent-1n))/exponent;
      if(next>=root) {
        const power=root**exponent;
        if(power>x || (root+1n)**exponent<=x) throw Error("root bracket");
        return power===x;
      }
      root=next;
    }
  }
  for (const p of [2, 3, 5, 251]) {
    const known = 57n ** BigInt(p);
    for (const x of [known - 1n, known, known + 1n]) {
      if (isPowerOfExponent(x, p, x.toString(2).length) !== (x === known)) throw Error("bad root control");
    }
  }
  const values=coefficients(limit+1);
  if(values.some((value,i)=>i>0 && value<=values[i-1])) throw Error("coefficient order");
  const expected=[1n,744n,196884n,21493760n,864299970n];
  if(!expected.every((c,i)=>values[i]===c))throw Error("offset");
  const smallPrimes=primesThrough(31).map(p=>BigInt(p));
  const possibleExponents=primesThrough(values[limit+1].toString(2).length);
  const modularPrimes=[37n,41n,43n,47n,53n,59n,61n,67n,71n,73n,79n,83n,89n,97n];
  const residues=new Map();
  for(const prime of modularPrimes){
    for(const exponent of possibleExponents){
      if((prime-1n)%BigInt(exponent)!==0n)continue;
      const allowed=new Set();
      for(let x=0n;x<prime;x++)allowed.add(x**BigInt(exponent)%prime);
      const checks=residues.get(exponent)??[];
      checks.push([prime,allowed]);
      residues.set(exponent,checks);
    }
  }
  const results={smallPrimeExcluded:0,noSmallPrimeDivisor:0,modularEliminations:0,integerRoots:0,rootsAfter12000:0,witnesses:[],squareCubeRootChecks:0};
  for(let n=0;n<=limit;n++){
    const coefficient=values[n+1];
    if(coefficient<2n)throw Error("nonpositive");
    let valuationGcd=0;
    for(const prime of smallPrimes){
      let remaining=coefficient;
      let valuation=0;
      while(remaining%prime===0n){remaining/=prime;valuation++;}
      valuationGcd=gcd(valuationGcd,valuation);
      if(valuationGcd===1)break;
    }
    if(valuationGcd===1){
      results.smallPrimeExcluded++;
      continue;
    }
    if(valuationGcd===0)results.noSmallPrimeDivisor++;
    const bitLength=coefficient.toString(2).length;
    for(const exponent of possibleExponents){
      if(exponent>=bitLength)break;
      if(valuationGcd%exponent!==0)continue;
      if((residues.get(exponent)??[]).some(([prime,allowed])=>!allowed.has(coefficient%prime))){
        results.modularEliminations++;
        continue;
      }
      results.integerRoots++;
      if(n>12000)results.rootsAfter12000++;
      if(exponent===2 || exponent===3) results.squareCubeRootChecks++;
      if(isPowerOfExponent(coefficient,exponent,bitLength)) results.witnesses.push([n,exponent]);
    }
  }
  return results;
};
console.log(run(20000));
