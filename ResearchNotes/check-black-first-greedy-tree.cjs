function trace(a, degree, panels=200000n) {
 const A=10000000n, Q=10n**18n, D=A*panels;
 const K=BigInt(degree), W=D**(K-1n), numerator=K*W**(K-1n)*Q;
 const span=A-a;
 let floorSum=0n;
 for(let i=0n;i<=panels;i++){
  const k=a*panels+i*span,z=W-k**(K-1n);
  let denominator=0n;
  for(let j=0n;j<K;j++)denominator+=z**j*W**(K-1n-j);
  const weight=i===0n||i===panels?1n:2n;
  floorSum+=weight*(numerator/denominator);
 }
 // Trapezoid interval excluding its truncation error.
 const den=2n*panels*A*Q;
 const low=span*floorSum,high=span*(floorSum+2n*panels);
 // Bounds on |g''| are 258 at degree three and 3024 at degree four.
 // Dividing by 12 and rounding upward gives the error constants.
 const error=degree===3?22n:252n, errorDen=panels**2n;
 return {a:String(a),lower:Number(low)/Number(den)-Number(error)/Number(errorDen),
 upper:Number(high)/Number(den)+Number(error)/Number(errorDen),
 lowerAboveOne:(low-den)*errorDen>error*den,
 upperBelowOne:(den-high)*errorDen>error*den};
}
function signRuns(polynomial) {
 const degree=Math.max(...Object.keys(polynomial).map(Number));
 const coefficients=Array(degree+1).fill(0n);
 for(const [key,value] of Object.entries(polynomial)){
  const i=Number(key), n=degree-i;
  let binomial=1n;
  for(let j=0;j<=n;j++){
   coefficients[i+j]+=BigInt(value)*binomial;
   binomial=binomial*BigInt(n-j)/BigInt(j+1);
  }
 }
 return coefficients.map(c=>c<0n?'-':c>0n?'+':'0').join('');
}
const runs23=signRuns({0:-2,1:3,3:1,5:-3,9:1});
const runs34=signRuns({0:-3,1:4,8:3,10:-6,16:-1,19:4,28:-1});
if (runs23!=='-'.repeat(6)+'++00' || runs34!=='-'.repeat(21)+'+++++000') {
  throw new Error('Speed-crossing sign check failed');
}
for (const [degree,left,right] of [[3,4789053n,4789054n],[4,5554409n,5554410n]]) {
  const lower=trace(left,degree), upper=trace(right,degree);
  if (!lower.lowerAboveOne || !upper.upperBelowOne) {
    throw new Error('Integral bracket failed at degree ' + degree);
  }
  console.log(degree, lower, upper);
}
console.log(runs23,runs34);
