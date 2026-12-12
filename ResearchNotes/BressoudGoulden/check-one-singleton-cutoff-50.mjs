const q=(a,b=1)=>[BigInt(a),BigInt(b)], add=(x,y)=>[x[0]*y[1]+y[0]*x[1],x[1]*y[1]], mul=(x,y)=>[x[0]*y[0],x[1]*y[1]], inv=x=>[x[1],x[0]], pow=(x,n)=>[x[0]**BigInt(n),x[1]**BigInt(n)], neg=x=>[-x[0],x[1]], gt=(x,y)=>x[0]*y[1]>y[0]*x[1];
const piLo=q(314159,100000),piHi=q(22,7),A=q(1801,100),y0=q(229,100),r=q(50),v=q(111,80),a=q(223,500),checks=[];
checks.push(["variance < .822",gt(q(411,500),q(51*(101+12*52),18*50*50))]);
checks.push(["alpha normalization",gt(mul(A,q(2499,2500)),q(18))]);
checks.push(["pairing ratio",gt(mul(mul(r,pow(piLo,2)),inv(mul(q(16),A))),q(4,3))]);
checks.push(["theta0 <= b/4",gt(mul(r,pow(piLo,2)),pow(mul(q(16),v),2))]);
checks.push(["Taylor cosine factor",gt(q(12,1000),mul(pow(v,2),q(1,50**3)))]);
checks.push(["exponential exponent bound",gt(a,mul(q(411,1000),inv(add(q(1),neg(mul(pow(v,2),q(1,25)))))))]);
let I=q(0), coeff=[q(1),neg(a),mul(pow(a,2),q(1,2)),mul(pow(a,3),q(-1,6))];
for(let k=0;k<4;k++){
  const d=3+2*k;
  I=add(I,mul(coeff[k],add(mul(pow(v,d),q(1,d)),mul(pow(v,d+2),q(-1,25*(d+2))))));
}
checks.push(["low integral > .258",gt(mul(q(499,1000),I),q(258,1000))]);
checks.push(["y0 <= y",gt(mul(mul(pow(mul(q(7,16),piLo),2),r),inv(A)),pow(y0,2))]);
checks.push(["sqrt A < 4.244",gt(pow(q(4244,1000),2),A)]);
const numer=mul(mul(mul(A,q(4244,1000)),q(1,2)),add(mul(y0,q(1,2)),inv(mul(q(4),y0))));
checks.push(["numerator < 48",gt(q(48),numer)]);
let expArg=q(1311,250),sum=q(1),term=q(1);
for(let i=1;i<=13;i++){term=mul(term,mul(expArg,q(1,i)));sum=add(sum,term);}
checks.push(["exp(y0^2) > 189",gt(pow(y0,2),expArg)&&gt(sum,q(189))]);
checks.push(["mid tail < .254",gt(q(254,1000),q(48,189))]);
checks.push(["sqrt50 upper",gt(pow(q(71,10),2),r)]);
checks.push(["sqrt2 lower",gt(q(2),pow(q(7,5),2))]);
let high1=mul(mul(pow(piHi,3),mul(r,q(71,10))),mul(pow(q(2,3),12),inv(mul(q(44*4096),q(7,5)))));
checks.push(["high first < .0009",gt(q(9,10000),high1)]);
let high2=mul(mul(q(2),piHi),mul(mul(pow(r,4),q(71,10)),inv(pow(q(32),25))));
checks.push(["high second < .0001",gt(q(1,10000),high2)]);
if(checks.some(a=>!a[1]))throw Error(JSON.stringify(checks));console.log(checks.map(c=>c[0]).join("\n"));
