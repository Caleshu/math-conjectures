"use strict";
const assert = require("node:assert/strict");

const forced = [
  [[1,-1], [1,0]],
  [[2,0], [2,-1]],
  [[-1,-1], [0,-1]],
  [[0,-2], [1,-2]],
  [[-1,1], [0,1]],
  [[-2,0], [-1,0]],
  [[-3,1], [-3,0]],
  [[-2,-2], [-1,-2]],
  [[3,1], [2,1]],
  [[5,1], [4,1]],
  [[2,2], [3,2]],
  [[3,-1], [3,0]],
  [[0,2], [1,2]],
  [[-1,3], [0,3]],
  [[2,4], [2,3]],
  [[3,3], [3,4]],
  [[3,5], [2,5]],
  [[1,5], [1,4]],
  [[2,6], [1,6]],
  [[0,4], [0,5]],
  [[-1,5], [-1,4]],
  [[-3,3], [-2,3]],
  [[-2,2], [-3,2]],
  [[-4,2], [-4,3]],
  [[-4,0], [-4,-1]],
  [[-3,-1], [-3,-2]],
  [[-4,-2], [-4,-3]],
  [[-3,-3], [-2,-3]],
  [[-1,-3], [0,-3]],
];
const blackHoles = [[0,0],[1,1],[1,3]];
const whiteHoles = [[-1,2],[-2,1],[-2,-1]];

const key = ([x, y]) => [x, y].join(",");
const point = key => key.split(",").map(Number);
const neighbors = ([x, y]) => [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]].map(key);

const blackMate = new Map(forced.map(([black, white]) => [key(black), key(white)]));
const whiteMate = new Map(forced.map(([black, white]) => [key(white), key(black)]));
const blackFree = new Set(blackHoles.map(key));
const whiteFree = new Set(whiteHoles.map(key));
assert.equal(blackMate.size, forced.length);
assert.equal(whiteMate.size, forced.length);
for (const [black, white] of forced) {
  assert((black[0] + black[1]) % 2 === 0);
  assert.equal(Math.abs((white[0] + white[1]) % 2), 1);
  assert(neighbors(black).includes(key(white)));
}
for (const black of blackHoles) {
  assert(!blackMate.has(key(black)));
  assert(neighbors(black).every(white => whiteMate.has(white)));
}
for (const white of whiteHoles) {
  assert(!whiteMate.has(key(white)));
  assert(neighbors(white).every(black => blackMate.has(black)));
}

const candidates = new Set(blackHoles.flatMap(black => neighbors(black).map(white => whiteMate.get(white))));
for (const white of whiteHoles) {
  for (const black of neighbors(white)) candidates.add(black);
}
const paths = [];
for (const center of candidates) {
  const blackNeighbors = neighbors(point(blackMate.get(center)));
  const whiteNeighbors = neighbors(point(center));
  const starts = blackNeighbors.filter(black => blackFree.has(black));
  const ends = whiteNeighbors.filter(white => whiteFree.has(white));
  if (starts.length > 0) assert(whiteNeighbors.every(w => whiteFree.has(w) || whiteMate.has(w)));
  if (ends.length > 0) assert(blackNeighbors.every(b => blackFree.has(b) || blackMate.has(b)));
  for (const black of starts) {
    for (const white of ends) paths.push([black, center, white]);
  }
}
assert.equal(paths.length, 10);

const overlap = (path, other) => path.some((vertex, i) => vertex === other[i]);
const counts = [0, 0, 0, 0];
for (let bits = 1; bits < 1 << paths.length; bits++) {
  const chosen = paths.filter((_, index) => (bits & (1 << index)) !== 0);
  if (chosen.some((path, i) => chosen.some((other, j) => i !== j && overlap(path, other)))) continue;
  if (paths.some(path => chosen.every(other => !overlap(path, other)))) continue;
  counts[chosen.length]++;
}
assert.deepEqual(counts, [0, 1, 11, 4]);

const late = new Set([...whiteMate.keys()].flatMap(white => neighbors(point(white)))
  .filter(black => !blackMate.has(black)));
assert.equal(late.size, 18);
assert(blackHoles.every(black => late.has(key(black))));
const marks = [...blackMate.keys(), ...late].map(point);
assert(marks.every(([x, y]) => x >= -5 && x <= 5 && y >= -4 && y <= 7));
console.log("10 candidate paths, maximal packing counts 1, 11, 4, and 29 early plus 18 late marks.");
