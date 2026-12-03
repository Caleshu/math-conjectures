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

const c = coeffs(102);
let checks = 0, positive = 0;
for (const m of [0, -1]) {
  for (let n = 1; n <= 100; n++) {
    const S = b => c.slice(m + 1, b + 2);
    const degree = 2 * (n - m);
    const conv = (x, y) => {
      const u = Array(degree + 2).fill(0n);
      for (let i = 0; i < x.length; i++) for (let j = 0; j < y.length; j++) u[i+j] += x[i] * y[j];
      return u;
    };
    const a = conv(S(n), S(n));
    const b = conv(S(n - 1), S(n + 1));
    for (let e = 2 * m; e <= 2 * n + 1; e++) {
      const k = e - n;
      const idx = e - 2 * m;
      const actual = (a[idx] || 0n) - (b[idx] || 0n);
      const expected = k === m ? c[n+1] * c[m+1] :
        m < k && k <= n ? c[n+1] * c[k+1] - c[n+2] * c[k] : 0n;
      if (actual !== expected || (m <= k && k <= n && actual <= 0n)) throw Error(`Mismatch at ${m},${n},${e}`);
      checks++;
      if (actual > 0n) positive++;
    }
  }
}
console.log({checks, positive});
