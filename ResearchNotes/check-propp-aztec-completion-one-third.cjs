"use strict";

const assert = require("node:assert/strict");

let tilings = 0;
let comparisons = 0;
for (let order = 1; order <= 5; order++) {
  const black = [];
  const width = order + 1;
  const total = order * width;
  let perfectScore = 0;
  for (let i = 1; i <= order; i++) {
    const s = 2 * i - order - 1;
    if (3 * Math.abs(s) > order) {
      perfectScore += s > 0 ? i : width - i;
    }
    for (let j = 0; j <= order; j++) {
      const t = 2 * j - order;
      if (i === 1 && 3 * Math.abs(t) > order) {
        perfectScore += t > 0 ? j : order - j;
      }
      const activeS = 3 * Math.abs(s) > order;
      const activeT = 3 * Math.abs(t) > order;
      const neighbors = [];
      for (const a of [i - 1, i]) {
        for (const b of [j, j + 1]) {
          if (b < 1 || b > order) continue;
          const goodS = (a === i) === (s > 0);
          const goodT = (b === j + 1) === (t < 0);
          neighbors.push({
            white: a * order + b - 1,
            score: Number(activeS && goodS) + Number(activeT && goodT),
            doubleGain: Number(activeS && activeT && !goodS && !goodT),
          });
        }
      }
      black.push(neighbors);
    }
  }

  const startingMatchings = [];
  for (let seed = 1; seed <= 8; seed++) {
    const used = new Set();
    const start = Array(total).fill(null);
    let state = seed;
    const random = (size) => {
      state = (Math.imul(1664525, state) + 1013904223) >>> 0;
      return Math.floor((state / 2 ** 32) * size);
    };
    const visit = [...black.keys()];
    for (let k = total - 1; k > 0; k--) {
      const swap = random(k + 1);
      [visit[k], visit[swap]] = [visit[swap], visit[k]];
    }
    for (const vertex of visit) {
      const free = black[vertex].filter(({white}) => !used.has(white));
      if (free.length === 0) continue;
      const edge = free[random(free.length)];
      start[vertex] = edge;
      used.add(edge.white);
    }
    const score = start.reduce((sum, edge) => sum + (edge?.score ?? 0), 0);
    const doubleGains =
      start.reduce((sum, edge) => sum + (edge?.doubleGain ?? 0), 0);
    startingMatchings.push({
      start,
      lowerBound: perfectScore - score - doubleGains - 2 * (total - used.size),
    });
  }

  const perfect = Array(total).fill(null);
  const occupied = new Set();
  let orderTilings = 0;
  function enumerate(vertex, score) {
    if (vertex === total) {
      assert.equal(score, perfectScore);
      orderTilings++;
      for (const {start, lowerBound} of startingMatchings) {
        const removed = start.filter((edge, index) =>
          edge && edge.white !== perfect[index].white
        ).length;
        assert.ok(removed >= lowerBound);
        comparisons++;
      }
      return;
    }
    for (const edge of black[vertex]) {
      if (occupied.has(edge.white)) continue;
      occupied.add(edge.white);
      perfect[vertex] = edge;
      enumerate(vertex + 1, score + edge.score);
      occupied.delete(edge.white);
    }
  }
  enumerate(0, 0);
  assert.equal(orderTilings, 2 ** (order * (order + 1) / 2));
  tilings += orderTilings;
}
console.log({tilings, comparisons});
