'use strict';

// Rows above quality 1.5 in the de Smit catalogue, transcribed from NumberDB T62.
// Source: https://numberdb.org/Abc-triples_of_high_quality
const triples = [
  [
    "2",
    "6436341",
    "6436343"
  ],
  [
    "121",
    "48234375",
    "48234496"
  ],
  [
    "24833",
    "5020969537415167",
    "5020969537440000"
  ],
  [
    "283",
    "8251953125",
    "8251953408"
  ],
  [
    "1",
    "4374",
    "4375"
  ],
  [
    "343",
    "59049",
    "59392"
  ],
  [
    "2477678547239",
    "613474843408551921511",
    "613474845886230468750"
  ],
  [
    "125",
    "11174240024064",
    "11174240024189"
  ],
  [
    "611596453",
    "5368709120",
    "5980305573"
  ],
  [
    "20218313059443",
    "121517356341481357",
    "121537574654540800"
  ],
  [
    "188728275341281",
    "30687043271724658719",
    "30687232000000000000"
  ],
  [
    "10023806115968",
    "236997656946088771",
    "237007680752204739"
  ],
  [
    "239",
    "1919140625",
    "1919140864"
  ]
].map(row => row.map(BigInt));

function gcd(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

function factors(n) {
  const result = [];
  for (let p = 2n; p * p <= n; p = p === 2n ? 3n : p + 2n) {
    let exponent = 0;
    while (n % p === 0n) {
      exponent++;
      n /= p;
    }
    if (exponent) result.push([p, exponent]);
  }
  if (n > 1n) result.push([n, 1]);
  return result;
}

function minimumMultiplier(k, uFactors, wFactors) {
  let g = 1n;
  for (const [p, e] of uFactors) g *= p ** BigInt((k - e % k) % k);
  for (const [p, e] of wFactors) g *= p ** BigInt(k * Math.ceil(e / (2 * k)));
  return g;
}

const cutoff = 2n ** 67n;
let inRange = 0;
let closeGap = 0;
let exponentChecks = 0;
for (const [v, w, u] of triples) {
  if (v + w !== u || v > w || gcd(v, w) !== 1n) throw new Error("Bad transcription");
  if (u > cutoff) continue;
  inRange++;
  if (v ** 4n >= w) continue;
  closeGap++;
  const uFactors = factors(u);
  const wFactors = factors(w);
  const radical = [...uFactors, ...wFactors, ...factors(v)].reduce((r, [p]) => r * p, 1n);
  if (radical ** 3n >= u ** 2n) throw new Error("Quality threshold mismatch");
  for (let k = 3; 2n ** BigInt(k) * v ** 2n < w; k++) {
    const minimum = minimumMultiplier(k, uFactors, wFactors);
    if (minimum * v ** 2n < w) throw new Error("A candidate survives");
    exponentChecks++;
  }
}

const witnesses = [
  [5n, 2n, 10n, 1],
  [18n, 4n, 6n, 2],
  [1323n, 36n, 42n, 2],
  [20808n, 144n, 204n, 2],
  [5145000n, 2268n, 3150n, 2],
  [1119456n, 1058n, 3588n, 2]
];
for (const [x, y, B, k] of witnesses) {
  const N = B ** BigInt(k);
  const g = gcd(N, y);
  const u = N / g;
  const v = y / g;
  const w = u - v;
  const minimum = minimumMultiplier(k, factors(u), factors(w));
  if ((g ** 2n * u * v ** 2n) / w !== x || g % minimum !== 0n ||
      (g * g) % w !== 0n || g * v ** 2n >= w || B * g * v ** 2n < w) {
    throw new Error("Failed to reconstruct a known digital anomaly");
  }
}
console.log({listed: triples.length, inRange, closeGap, exponentChecks, reconstructed: witnesses.length});
