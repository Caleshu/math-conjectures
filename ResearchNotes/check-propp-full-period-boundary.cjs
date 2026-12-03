'use strict';

function extendBoundary(basis, order) {
  for (const seed of basis) {
    const old = seed.row;
    const row = Array(order).fill(0n);
    if (seed.symmetric) row[0] = -old.reduce((a, b) => a + b, 0n);
    for (let i = 0; i + 1 < order; i++) {
      row[i + 1] = row[i] + (old[i - 1] ?? 0n) + (old[i] ?? 0n);
    }
    seed.row = row;
    seed.symmetric = !seed.symmetric;
  }
  basis.push({row: Array(order).fill(1n), symmetric: true});
}

function pad(row, length) {
  return Array.from({length}, (_, i) => row[i] ?? 0n);
}

function evenBirth(seed) {
  if (seed === 1) return [1n];
  const i = BigInt(seed);
  const a = i - 2n;
  return Array.from({length: seed}, (_, index) => {
    const p = BigInt(index + 1);
    return 2n * (p + a * a - p * p + 2n * a)
      + (p === i - 1n ? 1n : 0n)
      + (p === i ? 1n + 2n * i : 0n);
  });
}

function evenHalf(seed, finalLength) {
  let row = evenBirth(seed);
  for (let end = seed + 1; end <= finalLength; end++) {
    const prefix = (end - seed) % 2 === 1;
    const values = pad(row, end);
    row = values.map((value, p) => value + 2n * row.reduce((sum, entry, q) =>
      sum + ((prefix ? q < p : p < q) ? entry : 0n), 0n));
  }
  return row;
}

function oddHalf(seed, m) {
  if (seed === m) return {row: Array(m - 1).fill(1n), center: 1n};
  let row = Array.from({length: seed}, (_, index) =>
    -2n * BigInt(index + 1) + (index + 1 === seed ? 1n : 0n));
  for (let end = seed + 2; end < m; end += 2) {
    const values = pad(row, end);
    row = values.map((value, p) => value + row.reduce((sum, entry, q) => {
      const suffix = p < q ? 2n : 0n;
      const prefix = q < p ? 2n : 0n;
      const compound = 4n * BigInt(Math.min(p, q));
      return sum + (suffix + prefix + 2n + compound) * entry;
    }, 0n));
  }
  if (row.length === m - 1) return {row, center: 0n};
  const center = 2n * row.reduce((a, b) => a + b, 0n);
  const final = pad(row, m - 1).map((value, p) => value + 2n * row.reduce((sum, entry, q) =>
    sum + (p < q ? entry : 0n), 0n));
  return {row: final, center};
}

function checkUpToSign(expected, actual, label) {
  if (![1n, -1n].some(sign => expected.every((value, i) => value === sign * actual[i]))) {
    throw new Error(label);
  }
}

const bases = [[], []];
let rows = 0;
for (let m = 1; m <= 40; m++) {
  for (let odd = 0; odd <= 1; odd++) {
    const order = 2 * m - odd;
    const basis = bases[odd];
    const half = order >> 1;
    extendBoundary(basis, order);
    for (let seed = 1; seed <= m; seed++) {
      const full = basis[seed - 1].row;
      let expected = full.slice(0, half).reverse();
      if (odd) {
        const adjusted = oddHalf(seed, m);
        expected.push(full[half]);
        checkUpToSign(expected, [...adjusted.row, adjusted.center], 'odd ' + m + ',' + seed);
      } else {
        if (seed >= 3) {
          const old = basis[seed - 3].row.slice(0, half).reverse();
          expected = expected.map((value, index) => value - old[index]);
        }
        checkUpToSign(expected, evenHalf(seed, m), 'even ' + m + ',' + seed);
      }
      rows++;
    }
  }
}
console.log({rows, directBoundaryLargestOrder: 80});
