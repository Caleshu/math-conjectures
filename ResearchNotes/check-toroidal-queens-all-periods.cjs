'use strict';

// Enumerate full placements with a nonzero period on prime three-tori.
function mod(x, p) {
  return (x % p + p) % p;
}

function character(p) {
  const chi = Array(p).fill(-1);
  chi[0] = 0;
  for (let t = 1; t < p; t++) chi[t * t % p] = 1;
  return chi;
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

// Construct all normalized translates of the piecewise-linear character functions
// satisfying the forbidden-slope criterion. Check their secants independently.
function characterFamily(p, forbidden) {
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

const signs = [-1, 0, 1];

function allNonzeroCoordinatePeriods(p) {
  const inverse = Array(p).fill(0);
  for (let x = 1; x < p; x++) {
    for (let y = 1; y < p; y++) {
      if (x * y % p === 1) {
        inverse[x] = y;
        break;
      }
    }
  }
  const groups = new Map();
  for (let b = 1; b < p; b++) {
    for (let a = 1; a < p; a++) {
      const forbidden = new Set();
      let attacks = false;
      for (const u of signs) for (const v of signs) for (const w of signs) {
        if (!u && !v && !w) continue;
        const horizontal = mod(v - b * u, p);
        const vertical = mod(w - a * u, p);
        if (horizontal) {
          forbidden.add(vertical * inverse[horizontal] % p);
        } else if (!vertical) {
          attacks = true;
        }
      }
      if (attacks) continue;

      // Compare slope sets up to invertible affine transformations.
      let key = Infinity;
      for (const s of forbidden) for (const t of forbidden) {
        if (s === t) continue;
        let mask = 0;
        for (const slope of forbidden) {
          mask |= 1 << mod((slope - s) * inverse[mod(t - s, p)], p);
        }
        key = Math.min(key, mask);
      }
      if (!groups.has(key)) groups.set(key, { forbidden: [...forbidden], periods: [] });
      groups.get(key).periods.push([b, a]);
    }
  }
  return [...groups.values()];
}

function verifyWitness() {
  const p = 29;
  const chi = character(p);
  const height = (x, y) => {
    const s = mod(y - x, p);
    return mod(2 * x + 15 * s + 9 * s * chi[s], p);
  };
  const graph = (x, y, z) => height(x, y) === mod(z, p);
  for (let x = 0; x < p; x++) for (let y = 0; y < p; y++) {
    const z = height(x, y);
    if (!graph((x + 1) % p, (y + 1) % p, z + 2)) throw Error('Missing period');
    for (let step = 1; step < p; step++) {
      for (const u of signs) for (const v of signs) for (const w of signs) {
        if (!u && !v && !w) continue;
        if (graph(mod(x + step * u, p), mod(y + step * v, p), z + step * w)) {
          throw Error('Witness contains an attack');
        }
      }
    }
  }
}

verifyWitness();
const sides = process.argv.length === 2 ? [23, 29, 31] : [Number(process.argv[2])];
for (const p of sides) {
  if (![23, 29, 31].includes(p)) throw Error('Expected 23, 29 or 31');
  const groups = allNonzeroCoordinatePeriods(p);
  let periodCount = 0;
  let affineIncidences = 0;
  let nonlinearBoards = 0;
  let activeDirections = 0;
  let nodes = 0;
  for (const { forbidden, periods } of groups) {
    const { linear, nonlinear, nodes: used } = enumerate(p, forbidden);
    const { family } = characterFamily(p, forbidden);
    if (nonlinear.size !== family.size || [...nonlinear].some(values => !family.has(values))) {
      throw Error('Character family does not equal the exhaustive enumeration');
    }
    periodCount += periods.length;
    affineIncidences += periods.length * linear * p;
    nonlinearBoards += periods.length * nonlinear.size * p;
    if (nonlinear.size) activeDirections += periods.length;
    nodes += used;
  }
  const expected = { 23: [63, 139104, 0], 29: [103, 413424, 121104], 31: [118, 560976, 0] }[p];
  if (periodCount !== (p - 1) ** 2 - 4 ||
      JSON.stringify([groups.length, affineIncidences, nonlinearBoards]) !== JSON.stringify(expected)) {
    throw Error(JSON.stringify({ p, periodCount, groups: groups.length, affineIncidences, nonlinearBoards }));
  }
  console.log(JSON.stringify({ p, periodCount, groups: groups.length, affineIncidences, activeDirections, nonlinearBoards, nodes }));
}
