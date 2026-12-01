'use strict';

// A scan of period planes in normal form. Rédei's theorem excludes the
// nonlinear graphs whenever more than (p-3)/2 finite slopes are forbidden.
function mod(x, p) {
  return (x % p + p) % p;
}

function enumerate(p, forbidden) {
  const mask = 2 ** p - 1;
  const domains = Array(p).fill(mask);
  const relative = Array.from({ length: p }, (_, delta) => forbidden.reduce(
    (bits, slope) => bits | (1 << mod(slope * delta, p)), 0,
  ));
  const conflict = relative.map(bits => Array.from({ length: p }, (_, height) =>
    ((bits << height) & mask) | (bits >>> (p - height)),
  ));
  const values = Array(p).fill(-1);
  const nonlinear = new Set();
  let nodes = 0;
  let linear = 0;

  function visit(pivot, height, active, available) {
    nodes++;
    values[pivot] = height;
    if (active.length === 1) {
      if (values.every((z, y) => z === y * values[1] % p)) {
        linear++;
      } else {
        nonlinear.add(values.join(','));
      }
      return;
    }

    const next = available.slice();
    let best = -1;
    let bestSize = Infinity;
    for (const y of active) {
      if (y === pivot) continue;
      const candidates = next[y] & ~conflict[mod(y - pivot, p)][height];
      if (!candidates) return;
      next[y] = candidates;
      let size = 0;
      for (let bits = candidates; bits; bits &= bits - 1) size++;
      if (size < bestSize) {
        best = y;
        bestSize = size;
      }
    }

    const rest = active.filter(y => y !== pivot);
    let bits = next[best];
    while (bits) {
      const bit = bits & -bits;
      bits ^= bit;
      visit(best, 31 - Math.clz32(bit), rest, next);
    }
  }

  visit(0, 0, Array.from({ length: p }, (_, y) => y), domains);
  if (linear !== p - forbidden.length) throw Error('Linear control failed');
  return { linear, nonlinear, nodes };
}


function quotientDirections(p) {
  const signs = [-1, 0, 1];
  const directions = [];
  for (const x of signs) for (const y of signs) for (const u of signs) for (const v of signs) {
    const direction = [x, y, u, v];
    if (direction.find(Boolean) === 1) directions.push(direction);
  }
  const inverse = Array(p).fill(0);
  for (let i = 1; i < p; i++) {
    for (let j = 1; j < p; j++) {
      if (i * j % p === 1) {
        inverse[i] = j;
        break;
      }
    }
  }

  let admissible = 0;
  let minimum = p;
  let nearBound = 0;
  const remaining = new Map();
  for (let b = 0; b < p; b++) for (let c = 0; c < p; c++) {
    const horizontal = directions.map(([x, y, u]) => mod(u - b * x - c * y, p));
    for (let a = 0; a < p; a++) for (let d = 0; d < p; d++) {
      let mask = 0;
      let allowed = true;
      for (const [i, [x, y, , v]] of directions.entries()) {
        const h = horizontal[i];
        const z = mod(v - a * x - d * y, p);
        if (h) {
          mask |= 1 << (z * inverse[h] % p);
        } else if (!z) {
          allowed = false;
          break;
        }
      }
      if (!allowed) continue;
      admissible++;
      let size = 0;
      for (let bits = mask; bits; bits &= bits - 1) size++;
      minimum = Math.min(minimum, size);
      if (size <= (p - 3) / 2) {
        nearBound++;
        remaining.set(mask, Array.from({ length: p }, (_, i) => i).filter(i => mask & (1 << i)));
      }
    }
  }
  for (const slopes of remaining.values()) {
    const { nonlinear } = enumerate(p, slopes);
    if (nonlinear.size) throw Error('Nonlinear quotient found');
  }
  return { admissible, minimum, nearBound, distinctRemaining: remaining.size };
}

function affineCount(p) {
  function append(sums, remaining) {
    if (!remaining) return 1;
    let count = 0;
    for (let a = 1; a < p; a++) {
      const shifted = sums.map(s => (s + a) % p);
      if (shifted.every(s => !sums.includes(s))) count += append(sums.concat(shifted), remaining - 1);
    }
    return count;
  }
  return p * append([0, 1], 3);
}
const sides = process.argv.length === 2 ? [23, 29, 31] : [Number(process.argv[2])];
for (const p of sides) {
  if (![23, 29, 31].includes(p)) throw Error('Expected 23, 29 or 31');
  const { admissible, minimum, nearBound, distinctRemaining } = quotientDirections(p);
  const affine = affineCount(p);
  const expected = { 23: [261160, 15, 0, 22080], 29: [677368, 13, 8, 116928], 31: [889288, 15, 0, 178560] }[p];
  if (JSON.stringify([admissible, minimum, nearBound, affine]) !== JSON.stringify(expected)) {
    throw Error(JSON.stringify({ p, admissible, minimum, nearBound, affine }));
  }
  console.log(JSON.stringify({ p, admissible, minimum, nearBound, distinctRemaining, affine }));
}
