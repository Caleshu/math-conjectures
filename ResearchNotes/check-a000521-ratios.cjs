const check = () => {
function multiply(a, b, degree) {
  const result = Array(degree + 1).fill(0n);
  for (let i = 0; i <= degree; i++) {
    for (let j = 0; j <= degree - i; j++) {
      result[i+j] += a[i] * b[j];
    }
  }
  return result;
}
function coeffs(degree) {
  const e4 = Array(degree + 1).fill(0n);
  const sigma1 = Array(degree + 1).fill(0n);
  e4[0] = 1n;
  for (let d = 1; d <= degree; d++) {
    const bigD = BigInt(d);
    for (let j = d; j <= degree; j += d) {
      e4[j] += 240n * bigD ** 3n;
      sigma1[j] += bigD;
    }
  }
  // Logarithmic derivative of product(1-q^d)^(-24).
  const p24 = Array(degree + 1).fill(0n);
  p24[0] = 1n;
  for (let n = 1; n <= degree; n++) {
    let sum = 0n;
    for (let j = 1; j <= n; j++) sum += sigma1[j] * p24[n-j];
    const numerator = 24n * sum;
    if (numerator % BigInt(n) !== 0n) throw Error("nonintegral product term");
    p24[n] = numerator / BigInt(n);
  }
  const e4Cube = multiply(multiply(e4, e4, degree), e4, degree);
  return multiply(e4Cube, p24, degree);
}
const values = coeffs(1002);
const sanity = [1n, 744n, 196884n, 21493760n, 864299970n];
if (!sanity.every((c, n) => c === values[n])) throw Error("wrong coefficient offset");
const c = n => values[n+1];
for (let n = 0; n < 1000; n++) {
  if (c(n+1)**2n <= c(n)*c(n+2)) throw Error("curvature at " + n);
}
return {checked: 1000, firstGap: String(c(1)**2n-c(0)*c(2))};
};
console.log(check());
