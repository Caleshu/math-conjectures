"use strict";

const assert = require("node:assert/strict");

const binomial = [
  [1n],
  [1n, 1n],
  [1n, 2n, 1n],
  [1n, 3n, 3n, 1n],
  [1n, 4n, 6n, 4n, 1n],
];

function fraction(numerator, denominator) {
  let a = numerator < 0n ? -numerator : numerator;
  let b = denominator;
  while (b) [a, b] = [b, a % b];
  return String(numerator / a) + "/" + String(denominator / a);
}

function adjacency(order) {
  const black = [];
  const white = [];
  for (let u = -order; u <= order; u++) {
    for (let v = -order; v <= order; v++) {
      if ((u - v) % 2 === 0) continue;
      (u % 2 === 0 ? white : black).push([u, v]);
    }
  }
  return black.map(([u, v]) => white.flatMap(([x, y], index) =>
    Math.abs(u - x) === 1 && Math.abs(v - y) === 1 ? [1 << index] : []));
}

function exactMoments(edges) {
  const size = edges.length;
  const maskLimit = 1 << size;
  const weights = [1n];
  for (let count = 1; count <= size; count++) {
    weights.push(weights[count - 1] * BigInt(12 * count));
  }
  const memo = new Map();

  function visit(remaining, occupied, count) {
    if (remaining === 0) return [1n, 0n, 0n, 0n, 0n];
    const key = remaining * maskLimit + occupied;
    if (memo.has(key)) return memo.get(key);
    const moments = [weights[count], 0n, 0n, 0n, 0n];

    for (let black = 0; black < size; black++) {
      const bit = 1 << black;
      if ((remaining & bit) === 0) continue;
      const next = remaining ^ bit;
      const choices = edges[black].filter(white => (occupied & white) === 0);
      if (choices.length === 0) {
        const child = visit(next, occupied, count - 1);
        for (let power = 1; power <= 4; power++) moments[power] += 12n * child[power];
        continue;
      }
      const multiplicity = BigInt(12 / choices.length);
      for (const white of choices) {
        const child = visit(next, occupied | white, count - 1);
        for (let power = 1; power <= 4; power++) {
          for (let exponent = 0; exponent <= power; exponent++) {
            moments[power] += multiplicity * binomial[power][exponent] * child[exponent];
          }
        }
      }
    }
    memo.set(key, moments);
    return moments;
  }

  return visit(maskLimit - 1, 0, size);
}

function exhaustiveMoments(edges) {
  const sums = [0n, 0n, 0n, 0n, 0n];
  function visit(remaining, occupied, matches, weight) {
    if (remaining === 0) {
      for (let power = 0; power <= 4; power++) sums[power] += weight * matches ** BigInt(power);
      return;
    }
    for (let black = 0; black < edges.length; black++) {
      const bit = 1 << black;
      if ((remaining & bit) === 0) continue;
      const choices = edges[black].filter(white => (occupied & white) === 0);
      if (choices.length === 0) {
        visit(remaining ^ bit, occupied, matches, weight * 12n);
        continue;
      }
      for (const white of choices) {
        visit(remaining ^ bit, occupied | white, matches + 1n, weight * BigInt(12 / choices.length));
      }
    }
  }
  visit((1 << edges.length) - 1, 0, 0n, 1n);
  return sums;
}

function cumulants([denominator, first, second, third, fourth]) {
  const variance = second * denominator - first ** 2n;
  const skew = third * denominator ** 2n - 3n * first * second * denominator + 2n * first ** 3n;
  const kurtosis = fourth * denominator ** 3n - 4n * first * third * denominator ** 2n
    - 3n * second ** 2n * denominator ** 2n + 12n * first ** 2n * second * denominator - 6n * first ** 4n;
  return [
    fraction(variance, denominator ** 2n),
    fraction(skew, denominator ** 3n),
    fraction(kurtosis, denominator ** 4n),
  ];
}

const expected = [
  ["0/1", "0/1", "0/1"],
  ["44315159/167961600", "-7036828811/1088391168000", "-525306066596881/4701849845760000"],
  [
    "4516952216259039677202778215911/8182930678279588799777341440000",
    "-1064607274528455785196877224206043373503890563/11703973032138633371219663646990727643136000000",
    "-250049625143777083860118640004731494639710398749146132919921/11160059080921541869654097262379054493474886805723545600000000",
  ],
];

for (let order = 1; order <= 3; order++) {
  const edges = adjacency(order);
  assert.equal(edges.length, order * (order + 1));
  const moments = exactMoments(edges);
  if (order <= 2) assert.deepEqual(moments, exhaustiveMoments(edges));
  const values = cumulants(moments);
  assert.deepEqual(values, expected[order - 1]);
  console.log({ order, variance: values[0], thirdCumulant: values[1], fourthCumulant: values[2] });
}
