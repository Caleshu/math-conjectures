const run = () => {
const SCALE = 10n ** 80n;
const V_LIMIT = 10n ** 17n;
const SMALL_V = 40n;
const assert = (condition, label) => {
  if (!condition) throw Error(String(label));
};
function logRatio(a, b) {
  assert(b <= a && a <= 2n * b, "log interval");
  const x = a - b, y = a + b;
  let low = 0n;
  for (let j = 1n; j < 200n; j += 2n) {
    low += 2n * SCALE * x ** j / (j * y ** j);
  }
  assert(SCALE < 3n ** 200n, "tail bound");
  return [low, low + 101n];
}
function log(n) {
  const e = BigInt(n.toString(2).length - 1);
  const [twoLow, twoHigh] = logRatio(2n, 1n);
  const [low, high] = logRatio(n, 2n ** e);
  return [e * twoLow + low, e * twoHigh + high];
}
function checkConvergents(p, q) {
  const [pLow, pHigh] = log(p);
  const [qLow, qHigh] = log(q);
  let [an, ad, bn, bd] = [qLow, pHigh, qHigh, pLow];
  let [jPrev, j, lPrev, l] = [0n, 1n, 1n, 0n];
  let checked = 0;
  for (;;) {
    const a = an / ad;
    assert(a === bn / bd, [p, q, "common prefix"]);
    [jPrev, j] = [j, a * j + jPrev];
    [lPrev, l] = [l, a * l + lPrev];
    if (l >= V_LIMIT) return checked;
    const lowerGap = l * qLow - j * pHigh;
    const upperGap = l * qHigh - j * pLow;
    if (upperGap >= 0n) {
      const half = (l > SMALL_V ? l : SMALL_V) / 2n;
      const shift = half < 200n ? half : 200n;
      assert(lowerGap > 0n && (lowerGap << shift) > 2n * SCALE, [p, q, j, l]);
    }
    checked++;
    [an, ad, bn, bd] = [bd, bn - a * bd, ad, an - a * ad];
    assert(ad > 0n && bd > 0n, [p, q, "remainders"]);
  }
}
function primePowers(base) {
  const factors = [];
  for (let p = 2n, remaining = base; remaining > 1n; p++) {
    let e = 0n;
    while (remaining % p === 0n) {
      remaining /= p;
      e++;
    }
    if (e > 0n) factors.push({power: p ** e, p, e});
  }
  return factors.sort((a,b) => a.power < b.power ? -1 : 1);
}
function smallExponents(base, p, a, q, b) {
  const solutions = new Set();
  for (let v = 1n; v < SMALL_V; v++) {
    const qPower = q ** v;
    for (let u = 0n, pPower = 1n; pPower < qPower; u++, pPower *= p) {
      const difference = qPower - pPower;
      for (let k = (v + b - 1n) / b; ; k++) {
        const n = base ** k;
        if (difference ** 2n * n >= qPower ** 2n) break;
        const d = p ** (a * k + u) * q ** (b * k - v);
        const y = n - d;
        const numerator = n * y * y;
        const x = numerator / d;
        if (numerator % d === 0n && n / base <= x && x < n) {
          assert(n * x === n * y * y + x * y, [base, k, x, y]);
          solutions.add([base, k, x, y].join(","));
        }
      }
    }
  }
  return solutions;
}
function direct(base) {
  const solutions = new Set();
  for (let k = 1n; k <= 4n; k++) {
    const n = base ** k;
    for (let y = 1n; y * y < n; y++) {
      const d = n - y;
      const numerator = n * y * y;
      const x = numerator / d;
      if (numerator % d === 0n && n / base <= x && x < n) {
        solutions.add([base, k, x, y].join(","));
      }
    }
  }
  return solutions;
}
const convergents = new Map();
const solutions = [];
let bases = 0;
for (let base = 2n; base <= 100n; base++) {
  const factors = primePowers(base);
  if (factors.length !== 2) continue;
  const [{p, e: a}, {p: q, e: b}] = factors;
  const key = [p, q].join(",");
  if (!convergents.has(key)) convergents.set(key, checkConvergents(p, q));
  const fromSmallExponents = smallExponents(base, p, a, q, b);
  const fromDirect = direct(base);
  const smallWitnesses = [...fromSmallExponents].filter(s => BigInt(s.split(",")[1]) <= 4n);
  assert(smallWitnesses.length === fromDirect.size && smallWitnesses.every(s => fromDirect.has(s)), base);
  solutions.push(...fromSmallExponents);
  bases++;
}
return {bases, pairs: convergents.size, convergents: [...convergents.values()].reduce((a,b)=>a+b,0), solutions};
};
console.log(run());
