
function v2(x) {
  if (!x) return Infinity;
  let n = 0;
  while (x % 2n === 0n) { x /= 2n; n++; }
  return n;
}
function audit(level) {
  const modulus = 2 ** (level + 1), reps = Math.max(modulus, 16), order = 2 ** level;
  function inverse(x) {
    for (let a = 1; a < modulus; a += 2) if ((a * x) % modulus === 1) return a;
    throw Error("no inverse");
  }
  let slope = 0;
  const exponent = new Map();
  for (let j = 0; j < order; j++) {
    if (exponent.has(slope)) throw Error("generator repeated");
    exponent.set(slope, j);
    slope = ((slope + 2) * inverse((1 - 2 * slope + 2 * modulus) % modulus)) % modulus;
  }
  const max = Array(order).fill(-1), twisted = Array(order).fill(-1);
  const unitCharacter = new Map([[1, 0], [5, 1], [9, 2], [13, 3]]);
  for (let a = 1; a < reps; a += 2) {
    for (let b = 0; b < reps; b += 2) {
      if (a === 1 && b === 0) continue;
      const depth = v2(BigInt((a - 1) ** 2 + b * b));
      const e = exponent.get((b * inverse(a)) % modulus), s = unitCharacter.get((a*a+b*b)%16);
      if (e === undefined || s === undefined) throw Error("unit parametrization");
      for (let c = 0; c < order; c++) {
        if (c * e % order) max[c] = Math.max(max[c], depth);
        if ((4 * c * e + s * order) % (4 * order)) twisted[c] = Math.max(twisted[c], depth);
      }
    }
  }
  for (let c = 0; c < order; c++) {
    const exact = c ? level - v2(BigInt(c)) : 0;
    const pure = exact ? 2 * exact + 2 : 0;
    const twist = exact < 2 ? 6 : exact === 2 ? 5 : pure;
    if (max[c] + 1 !== pure || twisted[c] + 1 !== twist) throw Error("conductor mismatch");
  }
  return [level, order];
}
function determinant(a) {
  const n = a.length;
  let prior = 1n, sign = 1n;
  for (let k = 0; k < n - 1; k++) {
    let pivot = k;
    while (pivot < n && a[pivot][k] === 0n) pivot++;
    if (pivot === n) return 0n;
    if (pivot !== k) { [a[pivot], a[k]] = [a[k], a[pivot]]; sign = -sign; }
    for (let i = k + 1; i < n; i++) for (let j = k + 1; j < n; j++) {
      const num = a[i][j] * a[k][k] - a[i][k] * a[k][j];
      if (num % prior !== 0n) throw Error("nonintegral Bareiss division");
      a[i][j] = num / prior;
    }
    prior = a[k][k];
    for (let i = k + 1; i < n; i++) a[i][k] = 0n;
  }
  return sign * a[n - 1][n - 1];
}
function discriminant(poly) {
  const f = poly.slice().reverse(), n = f.length - 1;
  const d = f.slice(0, -1).map((c, i) => c * BigInt(n - i));
  const a = Array.from({length: 2 * n - 1}, () => Array(2 * n - 1).fill(0n));
  for (let i = 0; i < n - 1; i++) f.forEach((c, j) => { a[i][i + j] = c; });
  for (let i = 0; i < n; i++) d.forEach((c, j) => { a[n - 1 + i][i + j] = c; });
  return (-1n) ** BigInt(n * (n - 1) / 2) * determinant(a) / f[0];
}
function sqrtFloor(a) {
  let root = 1n << BigInt(Math.ceil(a.toString(2).length / 2));
  for (;;) {
    const next = (root + a / root) / 2n;
    if (next >= root) return root;
    root = next;
  }
}
const p4 = [1n,-155776n,1198848n,-17721344n,183134208n,-1051525120n,3925475328n,-10958667776n,26417299456n,-62243471360n,143948513280n,-295815872512n,488015659008n,-601295421440n,515396075520n,-274877906944n,68719476736n];
const scaled4 = p4.map((c, i) => {
  const a = c * 8n ** BigInt(16 - i);
  if (a % p4.at(-1)) throw Error("scaling");
  return a / p4.at(-1);
});
const cases = [
  [1, [2n,0n,-4n,0n,1n]],
  [2, [8n,-32n,24n,-8n,1n]],
  [3, [16n,0n,-84608n,0n,-42592n,0n,-13504n,0n,1688n,0n,-992n,0n,104n,0n,-16n,0n,1n]],
  [4, scaled4],
];
const indices = cases.map(([k, poly]) => {
  const disc = discriminant(poly);
  const v = v2(disc), e = k === 1 ? 11 : k % 2 ? (k + 1) * 2 ** (k + 1) + 2 : (k + 1) * 2 ** k - 1;
  if (v < e || (v - e) % 2) throw Error("index mismatch");
  let odd = disc >> BigInt(v);
  if (odd < 0n) odd = -odd;
  const root = sqrtFloor(odd);
  if (root * root !== odd) throw Error("odd discriminant factor not a square");
  return {k, fieldExponent: e, polynomialExponent: v, index2: (v - e) / 2, indexOdd: String(root)};
});
console.log(JSON.stringify({conductors: Array.from({length: 6}, (_,i) => audit(i + 1)), indices}));
