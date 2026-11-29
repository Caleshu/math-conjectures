'use strict';

const assert = require('node:assert/strict');

const published = [
  1n, 1n, 2n, 6n, 40n, 364n, 7904n, 226152n, 15835008n, 1439900880n,
  324189571584n, 94080051207136n, 68041472016287744n, 63145927127133361600n,
  146637148542938673930240n, 435697213021432661980535936n,
];

function boundaryBasis(order) {
  const parity = order % 2;
  const basis = [];
  for (let seed = parity || 2; seed <= order; seed += 2) {
    let row = Array(seed).fill(1n);
    let reversal = 1;
    for (let size = seed + 2; size <= order; size += 2) {
      const head = reversal === 1 ? -row.reduce((sum, entry) => sum + entry, 0n) : 0n;
      const next = [head];
      for (let i = 0; i < size - 1; i++) {
        next.push(next[i] + (row[i - 1] ?? 0n) + (row[i] ?? 0n));
      }
      row = next;
      reversal = -reversal;
    }
    assert.deepEqual(row.slice().reverse(), row.map(entry => BigInt(reversal) * entry));
    basis.push({row, reversal});
  }
  return basis;
}

function gram(basis) {
  return basis.map(({row: left}) => basis.map(({row: right}) =>
    left.reduce((sum, entry, i) => sum + entry * right[i], 0n)));
}

function determinant(matrix) {
  if (matrix.length === 0) return 1n;
  const a = matrix.map(row => row.slice());
  let previous = 1n;
  let sign = 1n;
  for (let k = 0; k < a.length - 1; k++) {
    if (a[k][k] === 0n) {
      const swap = a.findIndex((row, i) => i > k && row[k] !== 0n);
      if (swap < 0) return 0n;
      [a[k], a[swap]] = [a[swap], a[k]];
      sign = -sign;
    }
    const pivot = a[k][k];
    for (let i = k + 1; i < a.length; i++) {
      for (let j = k + 1; j < a.length; j++) {
        const numerator = a[i][j] * pivot - a[i][k] * a[k][j];
        assert.equal(numerator % previous, 0n);
        a[i][j] = numerator / previous;
      }
    }
    previous = pivot;
  }
  return sign * a.at(-1).at(-1);
}

function signedGraph(order) {
  const rows = [];
  const counts = [0, 0];
  for (let y = 0; y < 2 * order; y++) {
    const length = Math.min(y + 1, 2 * order - y);
    rows.push(Array.from({length}, () => counts[y % 2]++));
  }
  assert.equal(counts[0], counts[1]);
  const matrix = Array.from({length: counts[0]}, () => Array(counts[1]).fill(0n));
  function edge(y, i, j, sign) {
    const upper = rows[y][i];
    const lower = rows[y + 1][j];
    if (y % 2 === 0) matrix[upper][lower] = sign;
    else matrix[lower][upper] = sign;
  }
  for (let y = 0; y < rows.length - 1; y++) {
    const current = rows[y].length;
    const following = rows[y + 1].length;
    if (current === following) {
      for (let i = 0; i < current; i++) edge(y, i, i, 1n);
    } else {
      const length = Math.min(current, following);
      const rightSign = (order - length) % 2 ? -1n : 1n;
      for (let i = 0; i < length; i++) {
        edge(y, i, i, 1n);
        if (current < following) edge(y, i, i + 1, rightSign);
        else edge(y, i + 1, i, rightSign);
      }
    }
  }
  return matrix;
}

function valuation(value) {
  assert(value > 0n);
  let exponent = 0;
  for (; value % 2n === 0n; value /= 2n) exponent++;
  return exponent;
}

for (let n = 1; n <= 100; n++) {
  const basis = boundaryBasis(n);
  const g = gram(basis);
  const count = determinant(g);
  assert.equal(valuation(count), n % 2 ? (n - 1) / 2 : n - 1);
  if (n < published.length) assert.equal(count, published[n]);
  if (n <= 16) {
    const full = determinant(signedGraph(n));
    assert.equal(full < 0n ? -full : full, count);
  }
  for (let i = 0; i < g.length; i++) {
    for (let j = i; j < g.length; j++) {
      const value = g[i][j];
      if (basis[i].reversal !== basis[j].reversal) assert.equal(value, 0n);
      if (n % 2) {
        const expected = i !== j ? 0n : i === g.length - 1 ? BigInt(n % 4) : 2n;
        assert.equal((value - expected) % 4n, 0n);
      } else if (basis[i].reversal === basis[j].reversal) {
        assert.equal((value - 2n * BigInt(i + 1)) % 8n, 0n);
      }
    }
  }
}
console.log('Published values through 15, full signed determinants through 16, and valuations and Gram congruences through 100 agree.');
