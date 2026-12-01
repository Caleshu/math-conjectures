'use strict';

// Exact count of three-dimensional boards whose period-line quotient is a
// nonaffine graph determining the minimum possible number of directions.
function count(p) {
  const mod = x => (x % p + p) % p;
  const inverse = Array(p).fill(0);
  for (let x = 1; x < p; x++) for (let y = 1; y < p; y++) {
    if (x * y % p === 1) { inverse[x] = y; break; }
  }
  const chi = Array(p).fill(-1);
  chi[0] = 0;
  for (let x = 1; x < p; x++) chi[x * x % p] = 1;
  const signs = [-1, 0, 1];
  const attacks = [];
  for (const x of signs) for (const y of signs) for (const z of signs) {
    const v = [x, y, z];
    if (v.find(Boolean) === 1) attacks.push(v);
  }
  const periods = [];
  for (let a = 0; a < p; a++) for (let b = 0; b < p; b++) periods.push([1, a, b]);
  for (let a = 0; a < p; a++) periods.push([0, 1, a]);
  periods.push([0, 0, 1]);

  let admissible = 0;
  let active = 0;
  let modelCount = 0;
  const bySize = {};
  for (const direction of periods) {
    const pivot = direction.findIndex(Boolean);
    const [i, j] = [0, 1, 2].filter(k => k !== pivot);
    const forbidden = new Set();
    let valid = true;
    for (const v of attacks) {
      const x = mod(v[i] - v[pivot] * direction[i]);
      const y = mod(v[j] - v[pivot] * direction[j]);
      if (x) forbidden.add(y * inverse[x] % p);
      else if (!y) { valid = false; break; }
    }
    if (!valid) continue;
    admissible++;
    const bySignature = new Map();
    for (let slope = 0; slope < p; slope++) {
      let signature = 0;
      let allowed = true;
      for (const s of forbidden) {
        const symbol = chi[mod(slope - s)];
        if (!symbol) { allowed = false; break; }
        signature = 2 * signature + Number(symbol === 1);
      }
      if (allowed) bySignature.set(signature, 1 + (bySignature.get(signature) ?? 0));
    }
    const orderedPairs = [...bySignature.values()].reduce((sum, n) => sum + n * (n - 1), 0);
    if (orderedPairs) active++;
    const n = p * p * orderedPairs;
    modelCount += n;
    bySize[forbidden.size] = (bySize[forbidden.size] ?? 0) + n;
  }
  if (admissible !== p * p + p + 1 - 13) throw Error('Period line count failed');
  return { p, active, modelCount, bySize };
}
const expected = {5:0, 7:0, 11:0, 13:0, 17:0, 19:0, 23:0, 29:181656,
  31:0, 37:558552, 41:1048944, 43:710016, 47:1060320, 101:211283112};
const expectedDistinct = {5:0, 7:0, 11:0, 13:0, 17:0, 19:0, 23:0, 29:0,
  31:0, 37:0, 41:0, 43:88752, 47:0, 101:62674944};
const sides = process.argv.length === 2 ? Object.keys(expected).map(Number) : process.argv.slice(2).map(Number);
for (const p of sides) {
  if (!Number.isInteger(p) || p < 5 ||
      Array.from({ length: Math.floor(Math.sqrt(p)) - 1 }, (_, i) => i + 2).some(i => p % i === 0)) {
    throw Error('Expected primes at least 5');
  }
  const result = count(p);
  if (p in expected && result.modelCount !== expected[p]) throw Error('Reference census mismatch');
  if (p in expectedDistinct && (result.bySize[12] ?? 0) !== expectedDistinct[p])
    throw Error('Distinct-direction census mismatch');
  console.log(JSON.stringify(result));
}
