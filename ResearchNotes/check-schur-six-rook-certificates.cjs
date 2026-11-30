"use strict";
const certificates = {
  "3412": [["4444","1","3"],["3334","2","3"],["2244","1","1"]],
  "6712345": [["7777777","29","720"],["6666667","253","720"],["5555577","157","240"],["5555567","77","120"],["4444777","157","144"],["4444667","47","24"],["4444567","1","8"],["3336667","47","36"],["3335577","23","24"],["3335567","3","4"],["2244667","1","8"]],
  "17823456": [["77777778","29","720"],["66666678","253","720"],["55555778","157","240"],["55555678","77","120"],["44447778","157","144"],["44446678","47","24"],["44445678","1","8"],["33366678","47","36"],["33355778","23","24"],["33355678","3","4"],["22446678","1","8"]],
  "67123458": [["77777778","29","720"],["66666678","253","720"],["55555778","157","240"],["55555678","77","120"],["44447778","157","144"],["44446678","47","24"],["44445678","1","8"],["33366678","47","36"],["33355778","23","24"],["33355678","3","4"],["22446678","1","8"]],
  "68123457": [["88888888","29","5040"],["77777778","5","84"],["66666688","43","180"],["66666678","2","15"],["55555888","31","90"],["55555778","41","40"],["55555678","1","30"],["44448888","31","144"],["44447778","43","36"],["44446688","5","4"],["44446678","13","24"],["33366688","47","36"],["33366678","5","18"],["33355778","5","4"],["22446688","1","8"]],
  "71823456": [["88888888","29","5040"],["77777778","5","84"],["66666688","43","180"],["66666678","2","15"],["55555888","31","90"],["55555778","41","40"],["55555678","1","30"],["44448888","31","144"],["44447778","43","36"],["44446688","5","4"],["44446678","13","24"],["33366688","47","36"],["33366678","5","18"],["33355778","5","4"],["22446688","1","8"]],
  "78123456": [["88888888","1","72"],["77777778","7","45"],["66666688","31","90"],["66666678","37","90"],["55555888","13","18"],["55555778","3","2"],["55555678","1","5"],["44448888","37","72"],["44447778","53","18"],["44446688","7","6"],["44446678","1","1"],["33366688","13","9"],["33366678","1","1"],["33355778","4","3"],["22446688","1","4"]]
};

function* permutations(word) {
  if (!word.length) { yield ""; return; }
  for (let i = 0; i < word.length; i++) {
    for (const tail of permutations(word.slice(0, i) + word.slice(i + 1))) {
      yield word[i] + tail;
    }
  }
}
function cycleType(w) {
  const seen = new Set();
  const sizes = [];
  for (let i = 0; i < w.length; i++) {
    if (seen.has(i)) continue;
    let j = i, size = 0;
    while (!seen.has(j)) { seen.add(j); size++; j = Number(w[j]) - 1; }
    sizes.push(size);
  }
  return sizes.sort((a, b) => b - a).join(",");
}
function basisEngine(identity) {
  const memo = new Map([[identity, new Map([[identity, [1]]])]]);
  const swap = (w, i) => w.slice(0, i) + w[i + 1] + w[i] + w.slice(i + 2);
  function column(w) {
    if (memo.has(w)) return memo.get(w);
    const i = [...w].findIndex((x, j) => x > w[j + 1]);
    const z = swap(w, i);
    const c = new Map();
    function add(u, poly, shift, scale) {
      const v = c.get(u) ?? [];
      for (let j = 0; j < poly.length; j++) {
        const degree = j + shift;
        if (degree < 0) {
          if (poly[j]) throw Error("negative exponent");
        } else {
          v[degree] = (v[degree] ?? 0) + scale * poly[j];
        }
      }
      c.set(u, v);
    }
    for (const [u, poly] of column(z)) {
      add(swap(u, i), poly, 0, 1);
      add(u, poly, u[i] > u[i + 1] ? -1 : 1, 1);
    }
    const corrections = [...c].filter(([u, p]) => u !== w && p[0]);
    for (const [u, p] of corrections) {
      if (u[i] <= u[i + 1] || p[0] <= 0) throw Error("invalid correction");
      const multiplier = p[0];
      for (const [v, q] of column(u)) add(v, q, 0, -multiplier);
    }
    for (const [u, p] of c) {
      const dense = Array.from(p, x => x ?? 0);
      while (dense.length && !dense.at(-1)) dense.pop();
      if (!dense.length) { c.delete(u); continue; }
      if (dense.some(x => x < 0) || dense[0] !== Number(u === w)) {
        throw Error("invalid canonical coefficient");
      }
      c.set(u, dense);
    }
    if (String(c.get(w)) !== "1") throw Error("invalid top coefficient");
    memo.set(w, c);
    return c;
  }
  return column;
}
function addWeight(map, key, value) { map.set(key, (map.get(key) ?? 0n) + value); }
function gcd(a, b) { return b ? gcd(b, a % b) : a; }

const powers = new Map();
function powerInCompleteBasis(k) {
  if (powers.has(k)) return powers.get(k);
  const terms = new Map([[String(k), BigInt(k)]]);
  for (let i = 1; i < k; i++) {
    for (const [part, coefficient] of powerInCompleteBasis(i)) {
      const key = [...part.split(",").map(Number), k - i].sort((a,b) => b - a).join(",");
      addWeight(terms, key, -coefficient);
    }
  }
  powers.set(k, terms);
  return terms;
}
function completeBasis(vector) {
  const out = new Map();
  for (const [type, weight] of vector) {
    let row = new Map([["", weight]]);
    for (const size of type.split(",").map(Number)) {
      const next = new Map();
      for (const [a, x] of row) {
        for (const [b, y] of powerInCompleteBasis(size)) {
          const merged = [a,b].filter(Boolean).join(",").split(",").map(Number);
          addWeight(next, merged.sort((i,j) => j - i).join(","), x * y);
        }
      }
      row = next;
    }
    for (const [key, value] of row) addWeight(out, key, value);
  }
  return out;
}


for (const n of new Set(Object.keys(certificates).map(w => w.length))) {
  const e = "12345678".slice(0, n);
  const all = [...permutations(e)].map(w => [w, cycleType(w)]);
  const column = basisEngine(e), checkedFlags = new Map();
  if (n === 4) {
    const c = column("3412");
    const nontrivial = [...c].filter(([, p]) => p.reduce((a,b) => a+b) !== 1);
    if (JSON.stringify(nontrivial.map(([u]) => u).sort()) !== '["1234","1324"]') {
      throw Error("3412 normalization");
    }
  }
  for (const [w, terms] of Object.entries(certificates)) {
    if (w.length !== n) continue;
    const expected = new Map(), actual = new Map();
    for (const [u, p] of column(w)) {
      addWeight(expected, cycleType(u), BigInt(p.reduce((a,b) => a+b)));
    }
    const denominator = terms.reduce((a, [,, d]) => a * BigInt(d) / gcd(a, BigInt(d)), 1n);
    for (const [flag, p, d] of terms) {
      if (flag.length !== n || BigInt(p) <= 0n || BigInt(d) <= 0n ||
          [...flag].some((x, i) => x < e[i] || x > e.at(-1) || i > 0 && x < flag[i - 1])) {
        throw Error("invalid rook certificate");
      }
      const scale = BigInt(p) * (denominator / BigInt(d));
      if (!checkedFlags.has(flag)) {
        const counts = new Map();
        for (const [u, type] of all) {
          if ([...u].every((x, i) => x <= flag[i])) addWeight(counts, type, 1n);
        }
        if ([...completeBasis(counts).values()].some(x => x < 0n)) {
          throw Error("negative monomial character trace for flag " + flag);
        }
        checkedFlags.set(flag, counts);
      }
      for (const [type, count] of checkedFlags.get(flag)) {
        addWeight(actual, type, count * scale);
      }
    }
    for (const type of new Set([...expected.keys(), ...actual.keys()])) {
      if ((expected.get(type) ?? 0n) * denominator !== (actual.get(type) ?? 0n)) {
        throw Error("coefficient mismatch for " + w + ", cycle type " + type);
      }
    }
    console.log(w + " verified with " + terms.length + " positive terms");
  }
}
