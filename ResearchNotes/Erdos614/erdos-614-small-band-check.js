// Run with Node.js. Exact integer endpoint checks for the ERSS band.
const choose2 = x => x * (x - 1) / 2;
const divCeil = (x, y) => Math.floor((x + y - 1) / y);

function samplingDegree(k, n) {
  const slots = n - k - 2;
  let numerator = 1n;
  let denominator = 1n;
  for (let d = 2; d < n; d++) {
    numerator *= BigInt(Math.max(0, slots - d + 2));
    denominator *= BigInt(n - d + 1);
    const nextNumerator = BigInt(Math.max(0, slots - d + 1));
    const nextDenominator = BigInt(n - d);
    const bad = numerator * (BigInt(d) * nextDenominator - BigInt(d - 1) * nextNumerator);
    if (BigInt(k + 2) * bad < denominator * nextDenominator) return Math.max(3, d);
  }
  throw Error("No sampling degree found");
}

const cache = new Map();
function girthBound(v, g) {
  if (v < g) return Math.max(0, v - 1);
  if (g <= 3) return choose2(v);
  const key = v + "," + g;
  if (cache.has(key)) return cache.get(key);
  const V = BigInt(v);
  const r = Math.floor(g / 2);
  const vr = V ** BigInt(r);
  const powers = Array.from({ length: r }, (_, i) => V ** BigInt(r - 1 - i));
  function allowed(e) {
    const y = BigInt(2 * e - v);
    let sum = 0n, current = 1n;
    for (const power of powers) {
      sum += current * power;
      current *= y;
    }
    return g % 2 ? vr + BigInt(2 * e) * sum <= vr * V : 2n * sum <= vr;
  }
  let low = v, high = choose2(v);
  while (low < high) {
    const mid = Math.floor((low + high + 1) / 2);
    if (allowed(mid)) low = mid;
    else high = mid - 1;
  }
  cache.set(key, low);
  return low;
}

function contractedBound(k, a, l, shortestSupportedEnd) {
  let bound = girthBound(l, shortestSupportedEnd + 1);
  for (let c = 3; c <= Math.min(a, l); c++) {
    bound = Math.max(bound, girthBound(l - c + 1, shortestSupportedEnd + 1 - c));
  }
  return bound;
}

function padding(k, d, m, missing) {
  // Some edge has at least ceil(4e/m - m) common neighbors.
  const seed = 2 + divCeil(4 * (choose2(m) - missing) - m * m, m);
  if (seed < 3) return false;
  if (seed > m - d) return true;
  return missing < Math.min((m - seed) * (seed - 1), d * (m - d - 1));
}

function smallPair(k, n, d) {
  const M = k + 1, l0 = n - M, T = choose2(M) + l0;
  for (let a = 0; a <= M; a++) {
    const m = M - a, l = l0 + a;
    const slack = a * (2 * k + 3 - 2 * d - a) / 2;
    let missing = l0 * (d - 2) - slack;
    if (missing < 0 || (m > 0 && m <= d)) continue;
    if (m === 0) {
      const q = d - 1, deficit = q * n - choose2(d) - T;
      if (deficit < 0 || (deficit < choose2(q) && n - (q - 2) >= k + 2)) continue;
      return false;
    }
    missing = Math.min(missing, contractedBound(k, a, l, a + d - 1) - slack);
    if (missing < 0) continue;
    if (!padding(k, d, m, missing)) return false;
    if (a === 1 && k + 1 - d - l + divCeil(l - 1, 2) <= 0) return false;
    if (a >= 2) {
      const u = Math.min(l, k - 1);
      const proved = contractedBound(k, a, l, k - 1) < slack
        || a * l * (l - 1) < 2 * u * slack;
      if (!proved) return false;
    }
  }
  return true;
}

function largerRow(k) {
  const d = samplingDegree(k, 2 * k);
  for (let a = 0; a <= k + 1; a++) {
    const m = k + 1 - a, l = k - 1 + a;
    const slack = a * (2 * k + 3 - 2 * d - a) / 2;
    const missing = (k - 1) * (d - 2) - slack;
    if (missing < 0) continue;
    const r = m - 1 - Math.floor(2 * missing / m);
    if (m <= d || r <= 0 || r - Math.floor(2 * missing / r) < d ||
        missing >= d * (m - d - 1)) return false;
    if (a === 1 && k + 1 - d - l + divCeil(l - 1, 2) <= 0) return false;
    if (a >= 2 && a * l * (l - 1) >= 2 * (k - 1) * slack) return false;
  }
  return true;
}

const exceptions = [];
let cleared = 0;
for (let k = 5; k <= 36; k++) {
  for (let n = k + 3; n <= 2 * k; n++) {
    if (smallPair(k, n, samplingDegree(k, n))) cleared++;
    else exceptions.push(k + "," + n);
  }
}
for (let k = 37; k <= 293; k++) {
  if (!largerRow(k)) throw Error("Unproved larger row k=" + k);
}
const expected = ["5,10", "6,11", "6,12", "7,13", "7,14", "8,16", "9,17",
  "9,18", "10,20", "11,22", "12,24", "13,26"];
if (String(exceptions) !== String(expected)) throw Error("Unexpected exceptions: " + exceptions);
console.log(JSON.stringify({ cleared, largerRows: 257, exceptions }));
