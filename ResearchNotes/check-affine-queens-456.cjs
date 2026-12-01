'use strict';

const polynomials = {
  4: [-2145, 503, -39, 1],
  5: [872929, -112200, 5470, -120, 1],
  6: [-2691439347, 165591769, -4182690, 54310, -363, 1]
};
const exceptions = new Map([
  [67, 23040], [71, 161280], [73, 334080],
  [79, 1589760], [83, 3686400], [89, 10656000]
]);

function evaluate(d, p) {
  return polynomials[d].reduceRight((sum, coefficient) => sum * p + coefficient, 0);
}

function isPrime(n) {
  if (n < 2) return false;
  for (let divisor = 2; divisor * divisor <= n; divisor++) {
    if (n % divisor === 0) return false;
  }
  return true;
}

function signPermutationFactor(d) {
  let factor = 1;
  for (let j = 1; j < d; j++) factor *= 2 * j;
  return factor;
}

function countByBitsets(d, p) {
  const modulusMask = (1n << BigInt(p)) - 1n;
  const largestRepresentative = (p - 1) / 2;
  const left = Array.from({length: largestRepresentative + 1}, (_, i) => BigInt(i));
  const right = left.map(i => BigInt(p) - i);

  function visit(occupied, first, remaining) {
    if (!remaining) return 1;
    let count = 0;
    for (let a = first; a <= largestRepresentative - remaining + 1; a++) {
      const shifted = ((occupied << left[a]) | (occupied >> right[a])) & modulusMask;
      if (!(shifted & occupied)) count += visit(occupied | shifted, a + 1, remaining - 1);
    }
    return count;
  }

  return signPermutationFactor(d) * visit(3n, 2, d - 1);
}

function countByResidueArrays(d, p) {
  const largestRepresentative = (p - 1) / 2;

  function visit(residues, first, remaining) {
    if (!remaining) return 1;
    const occupied = new Uint8Array(p);
    for (const r of residues) occupied[r] = 1;
    let count = 0;
    for (let a = first; a <= largestRepresentative - remaining + 1; a++) {
      const shifted = [];
      for (const r of residues) {
        const s = (r + a) % p;
        if (occupied[s]) break;
        shifted.push(s);
      }
      if (shifted.length === residues.length) {
        count += visit(residues.concat(shifted), a + 1, remaining - 1);
      }
    }
    return count;
  }

  return signPermutationFactor(d) * visit([0, 1], 2, d - 1);
}

function check(d, p, expected) {
  const obtained = countByBitsets(d, p);
  if (obtained !== expected) throw new Error(JSON.stringify({d, p, expected, obtained}));
}

const runFull = typeof process !== "undefined" && process.argv.includes("--full");
for (const [p, expected] of exceptions) {
  check(6, p, expected);
  if (countByResidueArrays(6, p) !== expected) throw new Error("Independent count disagrees");
}
for (const p of [17, 19, 23, 29, 31, 37, 41]) check(4, p, evaluate(4, p));
for (const p of [37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83]) check(5, p, evaluate(5, p));
for (const p of [97, 101, 109, 127]) check(6, p, evaluate(6, p));
if (runFull) {
  for (let p = 97; p <= 216; p++) if (isPrime(p)) check(6, p, evaluate(6, p));
  for (const p of [223, 227, 229, 233, 239]) check(6, p, evaluate(6, p));
}
console.log(JSON.stringify({runFull, exceptions: [...exceptions], independentExceptionChecks: exceptions.size}));
