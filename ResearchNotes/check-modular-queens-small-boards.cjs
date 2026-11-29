"use strict";

const assert = require("node:assert/strict");

function compatible(a, b, n) {
  const distances = a.map((x, i) => {
    const delta = Math.abs(x - b[i]);
    return Math.min(delta, n - delta);
  }).filter(distance => distance !== 0);
  return distances.some(distance => distance !== distances[0]);
}

function checkWitness(points, n) {
  for (let i = 0; i < points.length; i++) {
    for (let j = 0; j < i; j++) assert(compatible(points[i], points[j], n));
  }
}

const sixSquare = [[0, 0], [2, 1], [5, 2], [1, 3]];
const sixCube = [
  [0, 0, 0], [2, 1, 0], [5, 2, 0], [1, 3, 0],
  [4, 0, 1], [3, 3, 1], [5, 4, 1], [2, 5, 1],
];
checkWitness(sixSquare, 6);
checkWitness(sixCube, 6);

const n = 5;
const points = Array.from({length: n ** 3}, (_, i) =>
  [i % n, Math.floor(i / n) % n, Math.floor(i / (n * n))]);
const origin = points[0];
const candidates = points.map((_, i) => i)
  .filter(i => compatible(origin, points[i], n));
const neighbors = new Map(candidates.map(i => [i,
  new Set(candidates.filter(j => compatible(points[i], points[j], n)))]));
const counts = [0, 1];
let witness = [0];

// Recursively append larger indices. Every independent set through the
// origin follows exactly one branch, and no other set is visited.
function visit(path, available) {
  for (let j = 0; j < available.length; j++) {
    const i = available[j];
    const extended = [...path, i];
    const size = extended.length;
    counts[size] = (counts[size] ?? 0) + 1;
    if (size > witness.length) witness = extended;
    visit(extended, available.slice(j + 1).filter(k => neighbors.get(i).has(k)));
  }
}
visit([0], candidates);
assert.deepEqual(counts, [0, 1, 72, 1452, 10504, 28458, 25824, 5712]);
assert.equal(witness.length, 7);
checkWitness(witness.map(i => points[i]), n);
console.log(JSON.stringify({counts: counts.slice(1), witness: witness.map(i => points[i])}));
