'use strict';
// Enclose logarithms by integer arithmetic, then certify every continued
// fraction candidate for 4 <= v < 10^15. See DecimalDigitalAnomalies.md.
const S = 10n ** 65n;
function logInterval(b) {
  let sum = 0n, power = b;
  for (let i = 0n; i < 80n; i++) {
    sum += 2n * S / ((2n * i + 1n) * power);
    power *= b * b;
  }
  if (2n * S * b * b >= 161n * power * (b * b - 1n))
    throw Error('Series tail bound failed');
  return [sum, sum + 81n];
}
const [L2,H2] = logInterval(3n);
const [L54,H54] = logInterval(9n);
const L5 = 2n * L2 + L54, H5 = 2n * H2 + H54;
let [n,m,N,M] = [L5,H2,H5,L2];
let [p0,p1,q0,q1] = [0n,1n,1n,0n];
let cases = 0;
while (m > 0n && M > 0n) {
  const a = n / m, A = N / M;
  if (a !== A) throw Error('Continued fraction interval not narrow enough');
  const p = a*p1+p0, q = a*q1+q0;
  if (q > 10n**15n) {
    if (cases !== 32 || q !== 2793390253400937n) throw Error('Unexpected endpoint');
    console.log('Certified 32 convergents; next denominator ' + q);
    break;
  }
  const lo = p*L2-q*H5, hi = p*H2-q*L5;
  if (lo <= 0n && hi >= 0n) throw Error('Could not certify sign');
  if (hi < 0n) {
    const w = q < 4n ? 4n : q;
    const f = w/2n < 50n ? w/2n : 50n;
    if ((-hi)*10n**f <= 2n*S) throw Error('Could not rule out convergent');
  }
  cases++;
  [p0,p1,q0,q1] = [p1,p,q1,q];
  [n,m,N,M] = [M,N-A*M,m,n-a*m];
}
if (cases !== 32 || m <= 0n || M <= 0n) throw Error('Incomplete replay');
