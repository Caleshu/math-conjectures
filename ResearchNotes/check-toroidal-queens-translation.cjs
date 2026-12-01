'use strict';

// Enumerate every normalized height function g with z = a*x + g(y)
// on the prime tori of side 23, 29 or 31.
function mod(x, p) {
  return (x % p + p) % p;
}

function character(p) {
  const chi = Array(p).fill(-1);
  chi[0] = 0;
  for (let t = 1; t < p; t++) chi[t * t % p] = 1;
  return chi;
}

function forbiddenSlopes(p, a) {
  const signs = [-1, 0, 1];
  return [...new Set(signs.flatMap(x => signs.map(z => mod(a * x + z, p))))];
}

function enumerate(p, a) {
  const forbidden = forbiddenSlopes(p, a);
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

// Construct all normalized translates of the piecewise-linear character functions
// satisfying the forbidden-slope criterion. Check their secants independently.
function characterFamily(p, a) {
  const forbidden = forbiddenSlopes(p, a);
  const chi = character(p);
  const family = new Set();
  const parameters = [];
  for (let b = 0; b < p; b++) {
    for (let c = 1; c < p; c++) {
      if (!forbidden.every(s => {
        const sign = chi[mod(s - b - c, p)];
        return sign !== 0 && sign === chi[mod(s - b + c, p)];
      })) continue;
      parameters.push([b, c]);
      for (let t = 0; t < p; t++) {
        const u = mod(-t, p);
        const values = Array.from({ length: p }, (_, y) => {
          const v = mod(y - t, p);
          return mod(b * y + c * (v * chi[v] - u * chi[u]), p);
        });
        for (let y = 0; y < p; y++) {
          for (let z = 0; z < y; z++) {
            if (forbidden.some(s => mod(values[y] - values[z] - s * (y - z), p) === 0)) {
              throw Error('Direct secant control failed');
            }
          }
        }
        family.add(values.join(','));
      }
    }
  }
  return { family, parameters };
}

function directBoard29() {
  const p = 29;
  const chi = character(p);
  const height = (x, y) => mod(2 * x + 11 * y * chi[y], p);
  for (let x = 0; x < p; x++) for (let y = 0; y < p; y++) {
    for (let step = 1; step < p; step++) {
      for (const u of [-1, 0, 1]) for (const v of [-1, 0, 1]) {
        if (!u && !v) continue;
        const delta = mod(height(mod(x + step * u, p), mod(y + step * v, p)) - height(x, y), p);
        if ([0, step, p - step].includes(delta)) throw Error('Direct board control failed');
      }
    }
  }
}

directBoard29();
const sides = process.argv.length === 2 ? [23, 29, 31] : [Number(process.argv[2])];
for (const p of sides) {
  if (![23, 29, 31].includes(p)) throw Error('Expected 23, 29 or 31');
  const counts = [];
  for (let a = 2; a <= (p - 1) / 2; a++) {
    const { linear, nonlinear, nodes } = enumerate(p, a);
    const { family, parameters } = characterFamily(p, a);
    if (nonlinear.size !== family.size || [...nonlinear].some(values => !family.has(values))) {
      throw Error('Character family does not equal the exhaustive enumeration');
    }
    counts.push({ a, linear, nonlinear: nonlinear.size, nodes, parameters });
  }
  const affine = 2 * p * counts.reduce((sum, item) => sum + item.linear, 0);
  const nonlinear = 6 * p * counts.reduce((sum, item) => sum + item.nonlinear, 0);
  const expected = { 23: [6624, 0], 29: [15312, 60552], 31: [19344, 0] }[p];
  if (affine !== expected[0] || nonlinear !== expected[1]) throw Error('Unexpected board counts');
  console.log(JSON.stringify({ p, counts, affine, nonlinear, total: affine + nonlinear }));
}
