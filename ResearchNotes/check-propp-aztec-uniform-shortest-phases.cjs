"use strict";

const assert = require("node:assert/strict");

const paths = [
  ["B", "a", "W1"], ["B", "a", "W2"], ["B", "b", "W0"], ["B", "b", "W1"],
  ["C", "b", "W0"], ["C", "b", "W1"], ["B", "c", "W2"], ["C", "d", "W0"],
  ["D", "d", "W0"], ["D", "e", "W0"],
];
const conflicts = paths.map(path => paths.reduce((mask, other, i) => (
  path.some((resource, index) => resource === other[index]) ? mask | (1 << i) : mask
), 0));
const frequencies = [0, 0, 0, 0];

function enumerate(remaining, blocked, count) {
  if (remaining === 0) {
    frequencies[count]++;
    return;
  }
  for (let i = 0; i < paths.length; i++) {
    const bit = 1 << i;
    if ((remaining & bit) === 0) continue;
    if (blocked & bit) enumerate(remaining ^ bit, blocked, count);
    else enumerate(remaining ^ bit, blocked | conflicts[i], count + 1);
  }
}

enumerate((1 << paths.length) - 1, 0, 0);
assert.deepEqual(frequencies, [0, 362880, 2032128, 1233792]);
assert.equal(frequencies.reduce((sum, count) => sum + count), 3628800);

function certifyCorridor(length) {
  const from = v => v.join(",");
  const neighbors = ([x, y]) => [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]];
  const black = ([x, y]) => (x + y) % 2 === 0;
  const origin = "0,0";
  const target = from([length, 0]);

  function mate([x, y]) {
    const vertex = from([x, y]);
    if (vertex === origin || vertex === target) return null;
    const reversed = y === 0 && x > 0 && x < length;
    const direction = black([x, y]) === reversed ? -1 : 1;
    return [x + direction, y];
  }

  const owners = new Map();
  const whites = new Map();
  function register(vertex, partner) {
    assert.deepEqual(mate(partner), vertex);
    const b = black(vertex) ? vertex : partner;
    const w = black(vertex) ? partner : vertex;
    assert(neighbors(b).some(v => from(v) === from(w)));
    assert.equal(black(w), false);
    if (owners.has(from(b))) assert.deepEqual(owners.get(from(b)), w);
    if (whites.has(from(w))) assert.deepEqual(whites.get(from(w)), b);
    owners.set(from(b), w);
    whites.set(from(w), b);
  }
  for (let x = -length; x <= 2 * length; x++) {
    for (let y = -length; y <= length; y++) {
      const vertex = [x, y];
      const partner = mate(vertex);
      if (partner !== null) register(vertex, partner);
      else assert([origin, target].includes(from(vertex)));
    }
  }
  assert.equal(owners.size, whites.size);
  assert(!owners.has(origin));
  assert(!whites.has(target));
  assert(neighbors([0, 0]).every(w => whites.has(from(w))));
  assert(neighbors([length, 0]).every(b => owners.has(from(b))));
  for (let x = 1; x < length; x++) {
    assert.deepEqual(mate([x, 0]), [x + (x % 2 === 1 ? 1 : -1), 0]);
  }
  const late = [...whites.keys()].flatMap(v => neighbors(v.split(",").map(Number)))
    .filter(v => !owners.has(from(v)));
  const relevant = [...owners.keys()].map(v => v.split(",").map(Number)).concat(late);
  assert(relevant.every(([x, y]) => (
    x >= -length - 2 && x <= 2 * length + 2 && y >= -length - 2 && y <= length + 2
  )));
  assert(3 * length + 4 < 4 * (length + 2));
}

for (let length = 3; length <= 99; length += 2) certifyCorridor(length);
console.log({ frequencies, corridorLengthsChecked: 49 });
