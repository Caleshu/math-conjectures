"use strict";
const assert = require("node:assert/strict");

function numerator(n, i, a) {
  if (a === i - 1) return n + 1 - i;
  if (a === i) return i;
  return 0;
}

function vertices(n) {
  const black = [];
  const white = [];
  for (let i = 1; i <= n; i++) {
    for (let j = 0; j <= n; j++) {
      black.push([i, j]);
      white.push([j, i]);
    }
  }
  return { black, white };
}

function verifyWeightTable(n) {
  const { black, white } = vertices(n);
  const dimension = n * (n + 1);
  const entries = black.map(([i, j]) => {
    return white.map(([a, b]) => numerator(n, i, a) * numerator(n, b, j));
  });
  for (const row of entries) assert.equal(row.reduce((a, b) => a + b, 0), dimension);
  for (let w = 0; w < dimension; w++) {
    assert.equal(entries.reduce((sum, row) => sum + row[w], 0), dimension);
  }

  // In rotated coordinates the two axes may be swapped to put the shorter one first.
  const blackCoordinates = ([i, j]) => [-n + 2 * i - 1, -n + 2 * j];
  const whiteCoordinates = ([a, b]) => [-n + 2 * a, -n + 2 * b - 1];
  for (let k = 0; k < dimension; k++) {
    const [u, v] = blackCoordinates(black[k]);
    for (let w = 0; w < dimension; w++) {
      const [s, t] = whiteCoordinates(white[w]);
      assert.equal(entries[k][w] > 0, Math.abs(u - s) === 1 && Math.abs(v - t) === 1);
    }
  }

  const gram = entries.map(row => entries.map(other => (
    row.reduce((total, weight, w) => total + weight * other[w], 0)
  )));
  const index = (i, j) => (i - 1) * (n + 1) + j;
  const congestion = 8 * n * (n + 1) ** 2;
  for (let i = 1; i <= n; i++) {
    for (let j = 0; j <= n; j++) {
      const v = index(i, j);
      if (i < n) {
        const routes = 2 * i * (n - i) * (n + 1);
        assert(routes * dimension ** 2 <= congestion * gram[v][index(i + 1, j)]);
      }
      if (j < n) {
        const routes = 2 * (j + 1) * (n - j) * n;
        assert(routes * dimension ** 2 <= congestion * gram[v][index(i, j + 1)]);
      }
    }
  }

  if (dimension > 12) return 0;
  let checked = 0;
  for (let set = 1; set < (1 << dimension) - 1; set++) {
    let size = 0;
    const alpha = Array(dimension).fill(0);
    for (let v = 0; v < dimension; v++) {
      if ((set & (1 << v)) === 0) continue;
      size++;
      for (let w = 0; w < dimension; w++) alpha[w] += entries[v][w];
    }
    const neighboring = alpha.filter(weight => weight > 0).length;
    const cut = alpha.reduce((total, weight) => total + weight * (dimension - weight), 0);
    assert((neighboring - size) * dimension ** 2 >= cut);
    assert(size * (dimension - size) * dimension ** 2 <= congestion * cut);
    assert((neighboring - size) * 16 * (n + 1) >= Math.min(size, dimension - size));
    checked++;
  }
  return checked;
}

let cuts = 0;
for (let n = 1; n <= 8; n++) cuts += verifyWeightTable(n);
assert.equal(cuts, 4158);
console.log({ orders: 8, cuts, checks: "integer edge weights, cut inequalities and route loads" });
