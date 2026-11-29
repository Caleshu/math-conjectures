'use strict';

const assert = require('node:assert/strict');
const published = [
  1n, 1n, 2n, 10n, 116n, 3212n, 209152n, 32133552n, 11631456480n,
  9922509270288n, 19946786274879008n, 94492874103638971552n,
  1054865198752147761744448n,
];

function matchingGraph(order) {
  const sizes = Array.from({length: order}, (_, i) => i + 1);
  sizes.push(...sizes.slice().reverse());
  const vertices = sizes.flatMap((size, row) =>
    Array.from({length: size}, (_, column) => [row, 2 * column - size + 1]));
  const adjacency = vertices.map(() => 0n);
  for (let i = 0; i < vertices.length; i++) {
    const [row, x] = vertices[i];
    for (let j = 0; j < i; j++) {
      const [otherRow, otherX] = vertices[j];
      const horizontal = row === otherRow && Math.abs(x - otherX) === 2;
      const adjoiningRows = row === otherRow + 1 && Math.abs(x - otherX) <= 1;
      if (horizontal || adjoiningRows) {
        adjacency[i] |= 1n << BigInt(j);
        adjacency[j] |= 1n << BigInt(i);
      }
    }
  }
  return adjacency;
}

function nullity(adjacency) {
  const basis = new Map();
  for (let row of adjacency) {
    while (row) {
      const pivot = row.toString(2).length;
      if (!basis.has(pivot)) {
        basis.set(pivot, row);
        break;
      }
      row ^= basis.get(pivot);
    }
  }
  return adjacency.length - basis.size;
}

function coverCount(placements) {
  const memo = new Map([[0n, 1n]]);
  function count(remaining) {
    if (memo.has(remaining)) return memo.get(remaining);
    const first = remaining & -remaining;
    const index = first.toString(2).length - 1;
    let total = 0n;
    for (const placement of placements[index]) {
      if ((placement & remaining) === placement) total += count(remaining ^ placement);
    }
    memo.set(remaining, total);
    return total;
  }
  return count((1n << BigInt(placements.length)) - 1n);
}

function matchingPlacements(adjacency) {
  return adjacency.map((row, i) => {
    const placements = [];
    while (row) {
      const bit = row & -row;
      row ^= bit;
      placements.push((1n << BigInt(i)) | bit);
    }
    return placements;
  });
}

function literalTilings(order) {
  const cells = [];
  const indices = new Map();
  for (let y = 0; y < 2 * order; y++) {
    const width = Math.min(y + 1, 2 * order - y);
    for (let x = -width; x < width; x++) {
      indices.set(`${x},${y}`, cells.length);
      cells.push([x,y]);
    }
  }
  const tiles = [
    [[0,0],[1,0],[2,0],[3,0]],
    [[0,0],[1,0],[0,1],[1,1]],
    [[0,0],[1,0],[1,1],[2,1]],
    [[0,0],[1,0],[-1,1],[0,1]],
  ];
  const placements = cells.map(() => []);
  for (const [x,y] of cells) {
    for (const tile of tiles) {
      const positions = tile.map(([dx,dy]) => indices.get(`${x+dx},${y+dy}`));
      if (positions.some(position => position === undefined)) continue;
      const mask = positions.reduce((bits, index) => bits | (1n << BigInt(index)), 0n);
      for (const position of positions) placements[position].push(mask);
    }
  }
  return coverCount(placements);
}

for (let n = 0; n <= 32; n++) {
  const graph = matchingGraph(n);
  assert.equal(nullity(graph), 2 * Math.floor(n / 2), `nullity at n=${n}`);
  if (n < published.length) {
    assert.equal(coverCount(matchingPlacements(graph)), published[n], `matchings at n=${n}`);
  }
  if (n <= 7) assert.equal(literalTilings(n), published[n], `literal tilings at n=${n}`);
}
console.log('Exact matchings through order 12, literal tilings through order 7, and binary nullities through order 32 agree.');
