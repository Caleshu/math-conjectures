"use strict";
const assert = require("node:assert/strict");

function check(order) {
  const black = [];
  const white = [];
  for (let i = 1; i <= order; i++) {
    for (let j = 0; j <= order; j++) {
      black.push([i, j]);
      white.push([j, i]);
    }
  }
  const size = black.length;
  const edges = black.map(([i, j]) => white.flatMap(([a, b], id) => (
    (a === i - 1 || a === i) && (b === j || b === j + 1) ? [id] : []
  )));
  const masks = white.map((_, id) => 1 << id);
  const mate = Array(size);
  const shortPlus = Array(order + 1).fill(0);
  const longPlus = Array(order + 1).fill(0);
  const expectedMoment = order % 2 === 0 ? order ** 2 / 2 : (order + 1) ** 2 / 2;
  let tilings = 0;

  function enumerate(k, used, score) {
    if (k === size) {
      tilings++;
      assert.equal(score, expectedMoment);
      for (let i = 1; i <= order; i++) assert.equal(shortPlus[i], i);
      for (let j = 0; j <= order; j++) assert.equal(longPlus[j], order - j);

      let partialScore = 0;
      let whiteHoles = 0;
      let blackHoles = 0;
      for (let id = 0; id < size; id++) {
        const [i, j] = black[id];
        const [a] = white[mate[id]];
        const bValue = Math.abs(-order + 2 * i - 1);
        const wValue = Math.abs(-order + 2 * a);
        if ((i + 2 * j) % 3 === 0) {
          whiteHoles += wValue;
          blackHoles += bValue;
        } else partialScore += wValue - bValue;
      }
      assert.equal(expectedMoment - partialScore, whiteHoles - blackHoles);
      return;
    }
    const [i, j] = black[k];
    for (const id of edges[k]) {
      if ((used & masks[id]) !== 0) continue;
      const [a, b] = white[id];
      const s = a === i ? 1 : 0;
      const t = b === j + 1 ? 1 : 0;
      const weight = Math.abs(-order + 2 * a) - Math.abs(-order + 2 * i - 1);
      shortPlus[i] += s;
      longPlus[j] += t;
      mate[k] = id;
      enumerate(k + 1, used | masks[id], score + weight);
      shortPlus[i] -= s;
      longPlus[j] -= t;
    }
  }
  enumerate(0, 0, 0);
  assert.equal(tilings, 2 ** (order * (order + 1) / 2));
  return tilings;
}

const counts = [];
for (let n = 1; n <= 5; n++) counts.push(check(n));
assert.deepEqual(counts, [2, 8, 64, 1024, 32768]);
console.log({ counts, checked: counts.reduce((a, b) => a + b, 0) });
