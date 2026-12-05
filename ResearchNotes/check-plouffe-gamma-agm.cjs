function certifiedGamma(digits) {
  const guard = 10n ** 24n;
  const scale = (10n ** BigInt(digits)) * guard;
  function floorSqrt(n) {
    if (n < 2n) return n;
    let root = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
    for (;;) {
      const next = (root + n / root) / 2n;
      if (next >= root) return root;
      root = next;
    }
  }
  function atanReciprocal(x) {
    let low = 0n;
    let high = 0n;
    let power = x;
    for (let k = 0n; ; k++, power *= x * x) {
      const floor = scale / ((2n * k + 1n) * power);
      if (floor === 0n) return k % 2n === 0n ? [low, high + 1n] : [low - 1n, high];
      if (k % 2n === 0n) {
        low += floor;
        high += floor + 1n;
      } else {
        low -= floor + 1n;
        high -= floor;
      }
    }
  }
  const [a5, b5] = atanReciprocal(5n);
  const [a239, b239] = atanReciprocal(239n);
  const piLow = 16n * a5 - 4n * b239;
  const piHigh = 16n * b5 - 4n * a239;
  const piQuarterLow = floorSqrt(scale * floorSqrt(scale * piLow));
  const piQuarterHigh = floorSqrt(scale * (floorSqrt(scale * piHigh) + 1n)) + 1n;
  let al = scale;
  let ah = scale;
  let gl = floorSqrt(scale * scale / 2n);
  let gh = gl + 1n;
  for (let iteration = 0; iteration < 64; iteration++) {
    const gammaLo = piQuarterLow * floorSqrt(scale * gl) / scale;
    const gammaHi = (piQuarterHigh * (floorSqrt(scale * ah) + 1n) + scale - 1n) / scale;
    if (gammaLo / guard === gammaHi / guard) {
      const decimal = (gammaLo / guard).toString();
      return {value:decimal.slice(0, 1) + "." + decimal.slice(1), iteration};
    }
    [al, ah, gl, gh] = [(al + gl) / 2n, (ah + gh + 1n) / 2n, floorSqrt(al * gl), floorSqrt(ah * gh) + 1n];
  }
  throw new Error("The interval did not certify the requested truncation.");
}
const check = certifiedGamma(5000);
if (check.iteration !== 12 || !check.value.endsWith("15593662257199693721")) {
  throw new Error("Unexpected 5,000-digit interval check result.");
}
const shorter = certifiedGamma(1000);
if (shorter.iteration!==10 || !check.value.startsWith(shorter.value)) throw new Error("Unexpected 1,000-digit replay");
console.log(JSON.stringify({checks:[{digits:1000,iterations:shorter.iteration},{digits:5000,iterations:check.iteration}],suffix:check.value.slice(-20)}));
