'use strict';

function triangle(n, removedSide = () => 0) {
  const vertices = [];
  const index = new Map();
  for (let x = 0; x < n; x++) {
    for (let y = 0; y <= x; y++) {
      index.set(x * n + y, vertices.length);
      vertices.push([x, y]);
    }
  }

  function isRemoved([x, y], [a, b]) {
    if (x + y !== n - 1) return false;
    const side = removedSide(x - n / 2);
    return side !== 0 && side === Math.sign(a + b - x - y);
  }

  const edges = [];
  for (const [i, [x, y]] of vertices.entries()) {
    const neighbors = [[x + 1, y], [x, y + 1]];
    if ((x + y) % 2 === 0) neighbors.push([x + 1, y - 1], [x + 1, y + 1]);
    for (const [a, b] of neighbors) {
      if (a >= n || b < 0 || b > a) continue;
      const j = index.get(a * n + b);
      if (!isRemoved([x, y], [a, b]) && !isRemoved([a, b], [x, y])) {
        edges.push([i, j]);
      }
    }
  }
  const rows = vertices.map(() => 0n);
  for (const [i, j] of edges) {
    rows[i] |= 1n << BigInt(j);
    rows[j] |= 1n << BigInt(i);
  }
  return rows;
}

function nullity(rows) {
  const matrix = rows.slice();
  let rank = 0;
  for (let col = 0; col < matrix.length; col++) {
    const bit = 1n << BigInt(col);
    let pivot = rank;
    while (pivot < matrix.length && !(matrix[pivot] & bit)) pivot++;
    if (pivot === matrix.length) continue;
    [matrix[rank], matrix[pivot]] = [matrix[pivot], matrix[rank]];
    for (let j = rank + 1; j < matrix.length; j++) {
      if (matrix[j] & bit) matrix[j] ^= matrix[rank];
    }
    rank++;
  }
  return matrix.length - rank;
}

function matchingCount(rows) {
  const memo = new Map([[0n, 1n]]);
  function count(mask) {
    if (memo.has(mask)) return memo.get(mask);
    let vertex = 0;
    while (!(mask & (1n << BigInt(vertex)))) vertex++;
    const remainder = mask ^ (1n << BigInt(vertex));
    let neighbors = rows[vertex] & remainder;
    let total = 0n;
    while (neighbors) {
      const bit = neighbors & -neighbors;
      total += count(remainder ^ bit);
      neighbors ^= bit;
    }
    memo.set(mask, total);
    return total;
  }
  return count((1n << BigInt(rows.length)) - 1n);
}

function boundaryMatrix(q) {
  const rows = Array(q).fill(0n);
  const bit = i => i === q ? 0n : 1n << BigInt(i);
  const coordinate = (u, v) => bit(v) ^ bit(u + 1);
  function addEdge(a, b) {
    for (let i = 0; i < q; i++) {
      if (a & bit(i)) rows[i] ^= b;
      if (b & bit(i)) rows[i] ^= a;
    }
  }
  for (let u = 0; u < q; u++) {
    for (let v = 0; v <= u; v++) {
      if (v < u) addEdge(coordinate(u, v), coordinate(u, v + 1));
      if (u + 1 < q) addEdge(coordinate(u, v), coordinate(u + 1, v));
    }
    rows[u] ^= bit(u);
  }
  return rows;
}

const known = new Map([[3, 3n], [4, 6n], [7, 1065n], [8, 6276n],
  [11, 45949563n], [12, 807343128n]]);
for (const [n, expected] of known) {
  if (matchingCount(triangle(n)) !== expected) throw new Error("Incorrect published count");
  if (n % 4) continue;
  for (const parity of [0, 1]) {
    for (let word = 0; word < (1 << (n / 4)); word++) {
      const rows = triangle(n, k => k % 2 === parity ? (word & (1 << (k >> 1)) ? 1 : -1) : 0);
      if ((matchingCount(rows) << BigInt(n / 4)) !== expected) throw new Error("Incorrect reduction count");
    }
  }
}
for (let m = 1; m <= 16; m++) {
  for (const parity of [0, 1]) {
    const rows = triangle(4 * m, k => k % 2 === parity ? 1 : 0);
    if (nullity(rows) !== 0) throw new Error("Singular reduced adjacency");
  }
}
for (let q = 2; q <= 64; q += 2) {
  const rows = boundaryMatrix(q);
  const bit = i => i >= q ? 0n : 1n << BigInt(i);
  const expected = rows.map((_, i) => {
    let row = bit(i);
    if (i === 0) {
      for (let j = 2; j < q; j++) row |= bit(j);
    } else {
      if (i >= 2) row |= bit(0) | bit(i - 1);
      row |= bit(i + 1);
    }
    return row;
  });
  if (rows.some((row, i) => row !== expected[i])) throw new Error("Wrong boundary matrix");

  for (let j = 0; j < q / 2; j++) {
    const columns = j === 0 ? bit(0) : bit(2 * j - 1) | bit(2 * j);
    for (let i = 0; i < q / 2; i++) {
      let mask = (rows[2 * i] ^ rows[2 * i + 1]) & columns;
      let value = 0;
      while (mask) {
        value ^= 1;
        mask &= mask - 1n;
      }
      if (value !== Number(j === i || j === i + 1)) throw new Error("Wrong bidiagonal matrix");
    }
  }
}
console.log("Six published counts, 28 exact reductions, 32 parity checks through n=64, and 32 boundary identities.");
