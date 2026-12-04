'use strict';

function checkDeletionInvariant() {
  function occupy(order, neighbors) {
    let mask = 0;
    for (const vertex of order) {
      for (const w of neighbors[vertex]) {
        if ((mask & (1 << w)) === 0) {
          mask |= 1 << w;
          break;
        }
      }
    }
    return mask;
  }
  const orders = [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
  let deletions = 0;
  for(let graph = 0; graph < 512; graph++) {
    for(let directions = 0; directions < 8; directions++) {
      const neighbors = Array.from({length:3},(_,b) => {
        const candidates = [0,1,2].filter(w => graph & (1 << (3*b+w)));
        return (directions & (1 << b)) ? candidates.reverse() : candidates;
      });
      for(const order of orders) {
        const full = occupy(order,neighbors);
        for(const omit of order) {
          const reduced = occupy(order.filter(b => b !== omit),neighbors);
          const difference = full ^ reduced;
          if ((reduced & ~full) || (difference & (difference-1))) throw Error('deletion');
          deletions++;
        }
      }
    }
  }
  return deletions;
}

function runSimulation() {
  function sfc32(a, b, c, d) {
    return function nextWord() {
      const result = (a + b + d) >>> 0;
      d = (d + 1) | 0;
      a = b ^ (b >>> 9);
      b = (c + (c << 3)) | 0;
      c = ((c << 21) | (c >>> 11)) + result | 0;
      return result;
    };
  }

  function randBelow(next, bound) {
    const limit = 0x100000000 - (0x100000000 % bound);
    let word;
    do {
      word = next();
    } while (word >= limit);
    return word % bound;
  }

  function sample(width, isDiamond, next) {
    const active = new Uint8Array(width * width);
    const black = [];
    const shifts = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    for (let y = 0; y < width; y++) {
      for (let x = 0; x < width; x++) {
        if (isDiamond && Math.abs(2*x + 1 - width) + Math.abs(2*y + 1 - width) > width) continue;
        const index = y * width + x;
        active[index] = 1;
        if ((x + y) % 2 === 0) black.push(index);
      }
    }
    if (isDiamond && black.length !== (width / 2) * (width / 2 + 1)) throw Error("wrong diamond size");
    const options = new Int32Array(4);
    let matches = 0;
    for (let i = black.length - 1; i >= 0; i--) {
      const draw = randBelow(next, i + 1);
      const vertex = black[draw];
      black[draw] = black[i];
      const x = vertex % width;
      const y = (vertex - x) / width;
      let size = 0;
      for (const [dx, dy] of shifts) {
        const nx = x + dx;
        const ny = y + dy;
        if (isDiamond && (nx < 0 || nx >= width || ny < 0 || ny >= width)) continue;
        const neighbor = ((ny + width) % width) * width + ((nx + width) % width);
        if (active[neighbor]) options[size++] = neighbor;
      }
      if (size > 0) {
        active[options[randBelow(next, size)]] = 0;
        matches++;
      }
    }
    return { matches, black: black.length };
  }

  const next = sfc32(0x6e789e6a, 0x8ed712d4, 0xf2cc7c49, 0x3c12622d);
  for (let i = 0; i < 20; i++) next();
  const tori = Array.from({length: 16}, () => sample(1024, false, next));
  const diamonds = [32, 64, 128, 256, 512].map(n =>
    ({ n, ...sample(2*n, true, next) })
  );
  const total = tori.reduce((a,b) => ({ matches:a.matches+b.matches, black:a.black+b.black }));
  const rate = total.matches/total.black;
  const halfWidth = Math.sqrt(Math.log(2e9)/(2*total.black));
  return { tori, diamonds, total, rate, halfWidth };
}

const deletionCases = checkDeletionInvariant();
const result = runSimulation();
if (deletionCases !== 73728 || result.total.matches !== 7707268 || result.total.black !== 8388608) {
  throw Error("The deletion invariant or the deterministic simulation did not replay.");
}
console.log(JSON.stringify({ deletionCases, ...result }, null, 2));
