'use strict';

function choose(n, k) {
  if (n < k || k < 0) return 0n;
  let value = 1n;
  for (let j = 1; j <= k; j++) value = value * BigInt(n + 1 - j) / BigInt(j);
  return value;
}

function formula(n) {
  const vertices = n * (n + 1) * (2 * n + 1) / 6;
  const pairs = 8n * choose(n + 4, 6) + choose(n + 3, 6)
    - 2n * choose(n + 2, 6) + choose(n + 1, 6);
  const forksParity = n % 2 === 0 ? Math.floor(n / 2) : Math.floor((n + 1) / 4);
  let mixedOrbits = 0;
  for (let type = 0; type <= 1; type++) {
    for (let p = 0; 4 * p <= n - 1 - type; p++) {
      for (let u = 1; 4 * p + 3 * u < n - 1 - type; u++) mixedOrbits++;
    }
  }
  const antichainFourParity = (Math.floor((n + 1) / 4) + mixedOrbits) % 2;
  const antichainTwo = choose(vertices, 2) - pairs;
  const antichainThreeModFour = (choose(vertices, 3) - pairs * BigInt(vertices - 2)
    + 2n * BigInt(forksParity)) & 3n;
  const residue = Number((1n + 2n * BigInt(vertices) + 4n * antichainTwo
    + 8n * antichainThreeModFour + 16n * BigInt(antichainFourParity)) & 31n);
  return {vertices, pairs, antichainTwo, antichainThreeModFour, antichainFourParity, residue};
}

function poset(n) {
  const points = [];
  for (let type = 0; type <= 1; type++) {
    const sum = n - 1 - type;
    for (let a = 0; a <= sum; a++) {
      for (let b = 0; a + b <= sum; b++) {
        for (let c = 0; a + b + c <= sum; c++) {
          points.push([a, b, c, sum - a - b - c]);
        }
      }
    }
  }
  return points;
}

function ge(a, b) {
  return a[0] >= b[0] && a[1] >= b[1] && a[2] <= b[2] && a[3] <= b[3];
}

function antichains(n, limit = 4) {
  const points = poset(n);
  const incompatible = points.map(a => points.map(b => ge(a, b) || ge(b, a)));
  const counts = Array(limit + 1).fill(0n);
  function visit(start, picked) {
    counts[picked.length]++;
    if (picked.length === limit) return;
    for (let j = start; j < points.length; j++) {
      if (picked.every(i => !incompatible[i][j])) visit(j + 1, [...picked, j]);
    }
  }
  visit(0, []);
  return counts;
}

function bruteTiles(n) {
  const coords = [];
  const lookup = new Map();
  function key(x, y) { return x + ',' + y; }
  for (let y = -n; y < n; y++) for (let x = -n; x < n; x++) {
    if (Math.abs(2*x+1) + Math.abs(2*y+1) > 2*n) continue;
    lookup.set(key(x, y), coords.length);
    coords.push([x, y]);
  }
  const bits = coords.map((_, i) => 1n << BigInt(i));
  const shapes = [[[0, 0], [1, 0]], [[0, 0], [0, 1]], [[0, 0], [1, 0], [0, 1], [1, 1]]];
  const masks = coords.map(([x, y]) => shapes.flatMap(shape => {
    const indices = shape.map(([dx, dy]) => lookup.get(key(x+dx, y+dy)));
    return indices.includes(undefined) ? [] : [indices.reduce((m, i) => m | bits[i], 0n)];
  }));
  const memo = new Map([[0n, 1n]]);
  function count(left) {
    if (memo.has(left)) return memo.get(left);
    const first = bits.findIndex(bit => left & bit);
    let result = 0n;
    for (const mask of masks[first]) if ((left & mask) === mask) result += count(left ^ mask);
    memo.set(left, result);
    return result;
  }
  return count((1n << BigInt(coords.length)) - 1n);
}

function orbitCounter(n) {
  const points = poset(n);
  const id = p => p.join(',');
  const all = new Map(points.map((p, i) => [id(p), i]));
  const seen = new Set();
  const small = [];
  for (const v of points) {
    if (seen.has(id(v))) continue;
    const [a,b,c,d] = v;
    const orbit = new Set([[a,b,c,d], [b,a,c,d], [a,b,d,c], [b,a,d,c],
      [c,d,a,b], [d,c,a,b], [c,d,b,a], [d,c,b,a]].map(id));
    const values = [...orbit].map(s => points[all.get(s)]);
    for (const s of orbit) seen.add(s);
    if (values.length > 4 || values.some((p,i) => values.some((q,j) => i !== j && ge(p,q)))) continue;
    small.push(values);
  }
  function count(start, chosen) {
    if (chosen.length === 4) return 1;
    let total = 0;
    for (let i = start; i < small.length; i++) {
      const orbit = small[i];
      if (chosen.length + orbit.length > 4) continue;
      if (chosen.some(p => orbit.some(q => ge(p,q) || ge(q,p)))) continue;
      total += count(i+1, [...chosen, ...orbit]);
    }
    return total;
  }
  return count(0, []);
}

function coordinateCertificate(n) {
  const points = poset(n);
  let pairs = 0n;
  let forks = 0n;
  for (const [a,b,c,d] of points) {
    const type = n - 1 - a - b - c - d;
    let down = -1;
    for (let i = 0; i <= a; i++) for (let j = 0; j <= b; j++) {
      for (let lowerType = 0; lowerType <= 1; lowerType++) {
        down += Math.max(0, i+j+type-lowerType+1);
      }
    }
    pairs += BigInt(down);
    forks += choose(down, 2);
  }
  const N = points.length;
  const A4 = orbitCounter(n);
  const counts = [1n, BigInt(N), choose(N,2)-pairs, choose(N,3)-pairs*BigInt(N-2)+2n*forks, BigInt(A4)];
  const residue = Number(counts.reduce((sum, c, i) => sum + (c << BigInt(i)), 0n) & 31n);
  return {pairs:Number(pairs), forkParity:Number(forks & 1n), invariantFourOrbits:A4, residue};
}

const published = [
  1n,3n,19n,293n,10917n,996599n,222222039n,121552500713n,162860556763865n,
  535527565429290907n,4318205059450240425083n,85475498697714319842817853n,4151186175463797888945512144221n
];
for (let n = 0; n <= 12; n++) {
  if (formula(n).residue !== Number(published[n] & 31n)) throw Error('published order ' + n);
  if (n <= 6) {
    if (bruteTiles(n) !== published[n]) throw Error('brute tiles ' + n);
    const found = antichains(n);
    const residue = Number(found.reduce((sum, c, i) => sum + (c << BigInt(i)), 0n) & 31n);
    if (residue !== formula(n).residue) throw Error('brute antichains ' + n);
  }
}
for (const n of [0, 1, 3, 26, 29, 32, 33, 48]) {
  const separate = coordinateCertificate(n);
  if (separate.residue !== formula(n).residue) throw Error('coordinate order ' + n);
  console.log({n, ...separate});
}
for (let n = 0; n < 96; n++) {
  if (formula(n).residue !== formula(n+96).residue) throw Error('period ' + n);
  if ((formula(n).residue & 15) !== (1+2*Math.floor((n+1)/2))%16) throw Error('modulo 16 ' + n);
}
console.log({publishedCounts:13, bruteTileOrders:7, bruteAntichainOrders:7});

function hotDistribution(n) {
  const coords = [];
  const lookup = new Map();
  const key = (x,y) => x + ',' + y;
  for (let y = -n; y < n; y++) for (let x = -n; x < n; x++) {
    if (Math.abs(2*x+1) + Math.abs(2*y+1) <= 2*n) {
      lookup.set(key(x,y), coords.length);
      coords.push([x,y]);
    }
  }
  const bits = coords.map((_,i) => 1n << BigInt(i));
  const localEdges = coords.map(([x,y], i) => [[x+1,y],[x,y+1]].flatMap(([u,v]) => {
    const j = lookup.get(key(u,v));
    return j === undefined ? [] : [bits[i] | bits[j]];
  }));
  const hotPairs = coords.flatMap(([x,y], i) => {
    const neighbors = [[x+1,y],[x,y+1],[x+1,y+1]].map(([u,v]) => lookup.get(key(u,v)));
    if (neighbors.includes(undefined)) return [];
    const [east,north,corner] = neighbors;
    const evenSquare = (x+y-n+1)%2 === 0;
    return [evenSquare ? [bits[i]|bits[north],bits[east]|bits[corner]]
      : [bits[i]|bits[east],bits[north]|bits[corner]]];
  });
  const counts = Array(coords.length+1).fill(0n);
  function visit(remaining, chosen) {
    if (remaining === 0n) {
      const hot = hotPairs.filter(([a,b]) => chosen.has(a) && chosen.has(b)).length;
      counts[hot]++;
      return;
    }
    const next = bits.findIndex(bit => bit & remaining);
    for (const edge of localEdges[next]) {
      if ((edge & remaining) === edge) visit(remaining^edge, new Set([...chosen,edge]));
    }
  }
  visit((1n<<BigInt(bits.length))-1n, new Set());
  return counts;
}
for(let n=0;n<=4;n++){
 const direct=hotDistribution(n);
 const poset=antichains(n,direct.length-1);
 if(direct.some((count,k)=>count!==poset[k]))throw Error('hot-square distribution '+n);
}
console.log({fullHotSquareDistributions:5});
