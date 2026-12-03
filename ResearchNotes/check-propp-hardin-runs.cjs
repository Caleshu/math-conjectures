'use strict';

function requireEqual(actual, expected, label) {
  if (actual !== expected) throw new Error(label + ': ' + actual + ' versus ' + expected);
}

function nextBoundary(previous) {
  const size = previous.length + 1;
  const entry = (i, j) => previous[i]?.[j] ?? 0n;
  return Array.from({length: size}, (_, i) =>
    Array.from({length: size}, (_, j) =>
      entry(i, j) + entry(i - 1, j) + entry(i, j - 1) + entry(i - 1, j - 1)
      + BigInt(Number(j === i + 1) - Number(i === j + 1))));
}

function pfaffian(matrix) {
  if (matrix.length === 0) return 1n;
  const terms = matrix[0].slice(1).map((entry, index) => {
    const partner = index + 1;
    if (entry === 0n) return 0n;
    const keep = (_, i) => i !== 0 && i !== partner;
    const minor = matrix.filter(keep).map(row => row.filter(keep));
    return (partner % 2 === 1 ? entry : -entry) * pfaffian(minor);
  });
  return terms.reduce((sum, term) => sum + term, 0n);
}

function positionSet(word, length) {
  const positions = [];
  let previous = 0;
  for (let i = 0; i <= length; i++) {
    const current = (word >> i) & 1;
    if (current !== previous) positions.push(i);
    previous = current;
  }
  return positions;
}

function trianglesAbove(word, length, previous) {
  let subtotal = 0n;
  for (let upper = 0; upper < previous.length; upper++) {
    let valid = true;
    for (let i = 0; i < length - 1; i++) {
      const bit = (upper >> i) & 1;
      const left = (word >> i) & 1;
      const right = (word >> (i + 1)) & 1;
      if (bit !== left && bit !== right) {
        valid = false;
        break;
      }
    }
    if (valid) subtotal += previous[upper];
  }
  return subtotal;
}

function countNegativeRootBrackets(coefficients) {
  const degree = coefficients.length - 1;
  let sign = 1;
  let changes = 0;
  for (let exponent = -36; exponent <= 18; exponent++) {
    for (let mantissa = 64; mantissa < 128; mantissa++) {
      const numerator = -(BigInt(mantissa) << BigInt(Math.max(0, exponent)));
      const denominator = 64n << BigInt(Math.max(0, -exponent));
      let value = coefficients[degree];
      let power = 1n;
      for (let i = degree - 1; i >= 0; i--) {
        power *= denominator;
        value = value * numerator + coefficients[i] * power;
      }
      if (value === 0n) continue;
      const nextSign = value > 0n ? 1 : -1;
      if (nextSign !== sign) changes++;
      sign = nextSign;
    }
  }
  return changes;
}

let boundary = [[0n]];
let previous = [1n];
let wordsChecked = 0;
let rootsChecked = 0;
for (let length = 1; length <= 11; length++) {
  boundary = nextBoundary(boundary);
  const uniform = Array(Math.floor((length + 1) / 2) + 1).fill(0n);
  const weighted = uniform.slice();
  const positionWeights = Array.from({length: length + 1}, (_, i) => BigInt(i % 4 + 1));
  const next = [];
  for (let word = 0; word < (1 << length); word++) {
    const count = trianglesAbove(word, length, previous);
    next.push(count);
    const indices = positionSet(word, length);
    const minor = indices.map(i => indices.map(j => boundary[i][j]));
    requireEqual(pfaffian(minor), count, 'signed minor at length ' + length + ', word ' + word);
    const runs = indices.length / 2;
    uniform[runs] += count;
    weighted[runs] += count * indices.reduce((value, i) => value * positionWeights[i], 1n);
    wordsChecked++;
  }
  const size = boundary.length + boundary.length % 2;
  for (const x of [0n, 1n, -2n]) {
    const matrix = Array.from({length: size}, (_, i) =>
      Array.from({length: size}, (_, j) => {
        if (i === j) return 0n;
        const sign = (i + j) % 2 === 1 ? 1n : -1n;
        const baseline = i < j ? sign : -sign;
        const entry = boundary[i]?.[j] ?? 0n;
        return baseline + x * entry * (positionWeights[i] ?? 0n) * (positionWeights[j] ?? 0n);
      }));
    const expected = weighted.reduceRight((value, coefficient) => value * x + coefficient, 0n);
    requireEqual(pfaffian(matrix), expected, 'single Pfaffian at length ' + length + ', x=' + x);
  }
  for (const coefficients of [uniform, weighted]) {
    const degree = coefficients.length - 1;
    requireEqual(countNegativeRootBrackets(coefficients), degree, 'root brackets at length ' + length);
    rootsChecked += degree;
  }
  previous = next;
}
console.log({wordsChecked, rootsChecked, singlePfaffianChecks: 33, largestBottomLength: 11});
