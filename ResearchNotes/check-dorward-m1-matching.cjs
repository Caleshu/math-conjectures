"use strict";

const assert = require("node:assert/strict");

function check(n) {
  const masks = 1 << n;
  const top = n * (n + 1) / 2 + n - 2;
  const length = new Uint8Array(masks);
  const sum = new Uint16Array(masks);
  const ranks = Array.from({length: top + 1}, () => []);
  for (let mask = 1; mask < masks; mask++) {
    const bottom = mask & -mask;
    length[mask] = length[mask ^ bottom] + 1;
    sum[mask] = sum[mask ^ bottom] + 32 - Math.clz32(bottom);
    for (let mark = 0; mark < length[mask]; mark++) {
      ranks[sum[mask] + mark - 1].push(mask * n + mark);
    }
  }

  function covers(id, up) {
    const mask = Math.floor(id / n);
    const mark = id % n;
    const adjacent = [];
    if (up) {
      if (mark + 1 < length[mask]) adjacent.push(id + 1);
      if (!(mask & 1)) adjacent.push((mask | 1) * n + mark);
      const movable = mask & ~(mask >> 1) & ((masks >> 1) - 1);
      for (let bits = movable; bits; bits &= bits - 1) {
        const part = bits & -bits;
        adjacent.push((mask ^ part ^ (part << 1)) * n + mark);
      }
    } else {
      if (mark) adjacent.push(id - 1);
      if ((mask & 1) && mark + 1 < length[mask]) {
        adjacent.push((mask ^ 1) * n + mark);
      }
      const movable = mask & ~(mask << 1) & (masks - 2);
      for (let bits = movable; bits; bits &= bits - 1) {
        const part = bits & -bits;
        adjacent.push((mask ^ part ^ (part >> 1)) * n + mark);
      }
    }
    return adjacent;
  }

  const mate = new Int32Array(masks * n);
  const distance = new Int32Array(masks * n);
  let edges = 0;
  let width = 0;

  for (const rank of ranks) width = Math.max(width, rank.length);
  for (let rank = 0; rank < top; rank++) {
    const up = ranks[rank].length <= ranks[rank + 1].length;
    const left = ranks[rank + (up ? 0 : 1)];
    const right = ranks[rank + (up ? 1 : 0)];
    for (const id of left) mate[id] = 0;
    for (const id of right) mate[id] = 0;

    let matched = 0;
    for (const x of left) {
      for (const y of covers(x, up)) {
        if (mate[y]) continue;
        mate[x] = y;
        mate[y] = x;
        matched++;
        break;
      }
    }

    while (matched < left.length) {
      const queue = [];
      for (const x of left) {
        distance[x] = mate[x] ? -1 : 0;
        if (!mate[x]) queue.push(x);
      }
      let shortest = Infinity;
      for (let i = 0; i < queue.length; i++) {
        const x = queue[i];
        if (distance[x] >= shortest) continue;
        for (const y of covers(x, up)) {
          const z = mate[y];
          if (!z) {
            shortest = Math.min(shortest, distance[x] + 1);
          } else if (distance[z] < 0) {
            distance[z] = distance[x] + 1;
            queue.push(z);
          }
        }
      }
      assert(Number.isFinite(shortest), "no saturating matching at n=" + n + ", rank=" + rank);

      function augment(x) {
        for (const y of covers(x, up)) {
          const z = mate[y];
          const usable = z
            ? distance[z] === distance[x] + 1 && augment(z)
            : distance[x] + 1 === shortest;
          if (!usable) continue;
          mate[x] = y;
          mate[y] = x;
          return true;
        }
        distance[x] = -1;
        return false;
      }
      for (const x of left) if (!mate[x] && augment(x)) matched++;
    }

    for (const x of left) {
      const y = mate[x];
      assert(y !== 0 && mate[y] === x);
      assert(covers(x, up).includes(y));
      assert(covers(y, !up).includes(x));
    }
    edges += matched;
  }

  const elements = ranks.reduce((a, rank) => a + rank.length, 0);
  assert.equal(elements, n * (masks >> 1));
  assert.equal(elements - edges, width);
  return {n, elements, adjacentPairs: top, chains: elements - edges, width};
}

const maximum = Number(process.argv[2] ?? 18);
assert(Number.isInteger(maximum) && maximum >= 1 && maximum <= 18);
for (let n = 1; n <= maximum; n++) console.log(JSON.stringify(check(n)));
