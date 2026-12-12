import assert from "node:assert/strict";

function gaussian(b, h) {
  const g = Array(b * h + 1).fill(0n);
  g[0] = 1n;
  for (let i = 1; i <= h; i++) {
    for (let k = i; k < g.length; k++) g[k] += g[k - i];
  }
  for (let i = 1; i <= h; i++) {
    for (let k = g.length - 1; k >= b + i; k--) g[k] -= g[k - b - i];
  }
  return g;
}
let shifts = 0, comparisons = 0;
const bad = [], repair = [];
for (let m = 6; m <= 9; m++) {
  for (let j = 2; j <= 100; j++) {
    const h = m - 1, b = m * (j - 1);
    const g = gaussian(b, h);
    const at = k => g[k] ?? 0n;
    const d = k => at(k) - at(k - 1);
    for (let t = (j - 1) % 2; t < j; t += 2) {
      shifts++;
      const s = m * t;
      for (let k = 0; k <= Math.floor((h * b + s) / 2); k++) {
        comparisons++;
        const v = d(k) + d(k - s);
        if (v < 0n) bad.push([m, j, s, k, v]);
      }
    }
    if (m === 7 && j === 3) {
      for (let k = 0; k <= 52; k++) {
        const v = d(k) + d(k - 7) + d(k - 14) + d(k - 21);
        assert(v >= 0n);
        if (k >= 43) repair.push(Number(v));
      }
    }
  }
}
assert.equal(shifts, 10196);
assert.equal(comparisons, 18065046);
assert.deepEqual(bad, [[7, 3, 14, 49, -6n]]);
assert.deepEqual(repair, [142, 136, 123, 112, 97, 85, 67, 52, 35, 17]);

const fac = n => n <= 1 ? 1n : BigInt(n) * fac(n - 1);
function* types(n, low = 1) {
  if (!n) { yield []; return; }
  for (let i = low; i <= n; i++) {
    for (const rest of types(n - i, i)) yield [i, ...rest];
  }
}
const expected = [[45, 74], [30, 689], [21, 490, 4528], [28, 427, 39864]];
for (let h = 5; h <= 8; h++) {
  const counts = expected[h - 5].map(() => 0n);
  for (const type of types(h)) {
    const f = type.filter(i => i === 1).length;
    if (f === h) continue;
    const L = h - type.length + Math.min(f, 2) - 2;
    assert(L >= 1);
    let denom = 1n;
    for (let i = 1; i <= h; i++) {
      const a = type.filter(x => x === i).length;
      denom *= BigInt(i) ** BigInt(a) * fac(a);
    }
    counts[Math.min(L, counts.length) - 1] += fac(h) / denom;
  }
  assert.deepEqual(counts.map(Number), expected[h - 5]);
}
for (const [b, a, den, e1, e2, e3] of [
  [247n,3n,8n,90n,150n,0n], [204n,1n,3n,60n,1383n,0n],
  [169n,229n,768n,42n,992n,9056n], [235n,13n,48n,56n,878n,79728n],
]) assert(den * (e1*b*b + e2*b + e3) < a*b*b*b);
console.log({shifts, comparisons, repaired: bad.map(row => row.map(String)), repair});
