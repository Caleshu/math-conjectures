"use strict";

const assert = require("node:assert/strict");

function tuples(alphabet, length) {
  if (length === 0) return [[]];
  return tuples(alphabet, length - 1).flatMap((prefix) =>
    alphabet.map((value) => [...prefix, value]),
  );
}

function gcd(a, b) {
  a = Math.abs(a);
  while (b) [a, b] = [b, a % b];
  return a;
}

function mod(n, modulus) {
  return ((n % modulus) + modulus) % modulus;
}

function ordinaryAttack(points) {
  for (let i = 0; i < points.length; i++) {
    for (let j = 0; j < i; j++) {
      const gaps = points[i].map((value, k) => Math.abs(value - points[j][k]));
      const step = Math.max(...gaps);
      if (step > 0 && gaps.every((gap) => gap === 0 || gap === step)) return true;
    }
  }
  return false;
}

function unitCriterion(n, coefficients, directions) {
  return directions.every((v) =>
    gcd(v.at(-1) - coefficients.reduce((sum, a, i) => sum + a * v[i], 0), n) === 1,
  );
}

function predictedCubeCount(n) {
  let remaining = n;
  let count = n;
  for (let p = 2; p <= remaining; p++) {
    if (remaining % p !== 0) continue;
    if (p <= 7) return 0;
    remaining /= p;
    count *= (p - 7) * (p - 5);
    while (remaining % p === 0) {
      remaining /= p;
      count *= p * p;
    }
  }
  return count;
}

const cases = [
  {dimension: 2, maxOrder: 20},
  {dimension: 3, maxOrder: 17},
  {dimension: 4, maxOrder: 8},
  {dimension: 5, maxOrder: 4},
];
let checked = 0;
const cubeCounts = {};
for (const {dimension, maxOrder} of cases) {
  const directions = tuples([-1, 0, 1], dimension).filter((v) => v.some(Boolean));
  for (let n = 1; n <= maxOrder; n++) {
    const residues = Array.from({length: n}, (_, i) => i);
    const bases = tuples(residues, dimension - 1);
    let ordinaryCount = 0;
    for (const coefficients of bases) {
      const accepted = unitCriterion(n, coefficients, directions);
      const heights = bases.map((x) => coefficients.reduce((sum, a, i) => sum + a * x[i], 0));
      for (const offset of residues) {
        const points = bases.map((x, i) => [...x, mod(heights[i] + offset, n)]);
        const ordinary = !ordinaryAttack(points);
        assert.equal(ordinary, accepted, JSON.stringify({dimension, n, coefficients, offset}));
        ordinaryCount += Number(ordinary);
        checked++;
      }
    }
    if (dimension === 3) {
      assert.equal(ordinaryCount, predictedCubeCount(n));
      if (ordinaryCount) cubeCounts[n] = ordinaryCount;
    }
  }
}
const cubeDirections = tuples([-1, 0, 1], 3).filter((v) => v.some(Boolean));
const compositeCubeCounts = {};
for (const n of [121, 143, 169, 221, 242]) {
  let validSlopes = 0;
  for (let a = 0; a < n; a++) {
    for (let b = 0; b < n; b++) {
      validSlopes += Number(unitCriterion(n, [a, b], cubeDirections));
    }
  }
  const count = n * validSlopes;
  assert.equal(count, predictedCubeCount(n));
  compositeCubeCounts[n] = count;
}
console.log(JSON.stringify({checked, cubeCounts, compositeCubeCounts}));
