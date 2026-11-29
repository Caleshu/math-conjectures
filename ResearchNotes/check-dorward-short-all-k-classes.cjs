"use strict";

const assert = require("node:assert/strict");

function forEachRgf(n, visit) {
  const word = new Uint8Array(n);
  word[0] = 1;
  function extend(i, max) {
    if (i === n) return visit(word);
    for (let value = 1; value <= max + 1; value++) {
      word[i] = value;
      extend(i + 1, Math.max(max, value));
    }
  }
  extend(1, 1);
}

function histograms(patternLength, wordLength, patterns) {
  const codeToIndex = new Map(patterns.map((pattern, i) => [Number(pattern), i]));
  const indexSets = [];
  function choose(indices, start) {
    if (indices.length === patternLength) {
      indexSets.push(indices);
      return;
    }
    for (let i = start; i <= wordLength - (patternLength - indices.length); i++) {
      choose([...indices, i], i + 1);
    }
  }
  choose([], 0);

  const result = patterns.map(() => new Uint32Array(indexSets.length + 1));
  const counts = new Uint16Array(patterns.length);
  const relative = new Uint8Array(wordLength + 1);
  forEachRgf(wordLength, word => {
    counts.fill(0);
    for (const indices of indexSets) {
      let present = 0;
      for (const i of indices) present |= 1 << word[i];
      let rank = 0;
      for (let bits = present; bits; bits &= bits - 1) {
        relative[31 - Math.clz32(bits & -bits)] = ++rank;
      }
      let code = 0;
      for (const i of indices) code = 10 * code + relative[word[i]];
      const position = codeToIndex.get(code);
      if (position !== undefined) counts[position]++;
    }
    for (let i = 0; i < patterns.length; i++) result[i][counts[i]]++;
  });
  return result;
}

function remainingClasses(length) {
  const patterns = [];
  forEachRgf(length, word => patterns.push(word.join("")));
  let classes = [patterns];
  for (let n = length + 1; n <= 10 && classes.length; n++) {
    const candidates = classes.flat();
    const rows = histograms(length, n, candidates);
    const byPattern = new Map(candidates.map((pattern, i) => [pattern, rows[i].join(",")]));
    classes = classes.flatMap(group => {
      const byHistogram = new Map();
      for (const pattern of group) {
        const row = byPattern.get(pattern);
        if (!byHistogram.has(row)) byHistogram.set(row, []);
        byHistogram.get(row).push(pattern);
      }
      return [...byHistogram.values()].filter(subgroup => subgroup.length > 1);
    });
  }
  return classes;
}

const checks = [
  [2, []],
  [3, []],
  [4, [["1121", "1211"]]],
  [5, [["11121", "12111"]]],
  [6, [["111121", "121111"], ["111211", "112111"]]],
];
for (const [length, expected] of checks) {
  const classes = remainingClasses(length);
  assert.deepEqual(classes, expected);
  console.log(JSON.stringify({length, classes}));
}

for (let sum = 2; sum <= 5; sum++) {
  const patterns = Array.from({length: sum - 1}, (_, i) =>
    "1".repeat(i + 1) + "2" + "1".repeat(sum - i - 1));
  const rows = histograms(sum + 1, sum + 2, patterns);
  for (let i = 0; i < patterns.length; i++) {
    const p = i + 1;
    const q = sum - p;
    const expected = Array(sum + 3).fill(0);
    expected[1] = 2 * sum - 1;
    expected[2] = 2;
    expected[p + 1]++;
    expected[q + 1]++;
    assert.deepEqual(Array.from(rows[i]).slice(1), expected.slice(1));
  }
}

function binom(n, k) {
  if (k < 0 || k > n) return 0;
  let c = 1;
  for (let i = 1; i <= k; i++) c = c * (n - i + 1) / i;
  return c;
}
function product(a, b) {
  const c = Array(a.length + b.length - 1).fill(0);
  for (let i = 0; i < a.length; i++)
    for (let j = 0; j < b.length; j++) c[i+j] += a[i]*b[j];
  return c;
}
function profileFormula(t, p, q) {
  let answer = [1], tail = 0;
  for (let a = t.length - 1; a >= 0; a--) {
    let dp = Array.from({length: tail+1}, (_, i) => i === 0 ? [1] : [0]);
    for (let j = 1; j <= t[a]; j++) {
      const weight = binom(j,p) * binom(t[a]-j,q);
      const next = Array.from({length: tail+1}, () => [0]);
      for (let used = 0; used <= tail; used++)
        for (let g = 0; used+g <= tail; g++)
          for (let e = 0; e < dp[used].length; e++) {
            const k = e + g*weight;
            const row = next[used+g];
            while (row.length <= k) row.push(0);
            row[k] += dp[used][e];
          }
      dp = next;
    }
    answer = product(answer, dp[tail]);
    tail += t[a];
  }
  while (answer.length > 1 && answer.at(-1) === 0) answer.pop();
  return answer;
}
let profileChecks = 0;
for (let n = 1; n <= 8; n++) {
  const profiles = new Map();
  forEachRgf(n, word => {
    const t = Array(Math.max(...word)).fill(0);
    for (const letter of word) t[letter-1]++;
    const key = t.join(",");
    if (!profiles.has(key)) profiles.set(key, {t, rows: Array.from({length:4}, () => [0])});
    const {rows} = profiles.get(key);
    for (let p = 1; p <= 2; p++) for (let q = 1; q <= 2; q++) {
      let hits = 0;
      function rec(start, depth, lo) {
        if (depth === p+q+1) { hits++; return; }
        for (let i = start; i <= n-(p+q+1-depth); i++) {
          const v = word[i];
          if (depth === 0 || (depth === p ? v > lo : v === lo))
            rec(i+1,depth+1,depth === 0 ? v : lo);
        }
      }
      rec(0,0,0);
      const row = rows[2*(p-1)+q-1];
      while (row.length <= hits) row.push(0);
      row[hits]++;
    }
  });
  for (const {t,rows} of profiles.values())
    for (let p = 1; p <= 2; p++) for (let q = 1; q <= 2; q++) {
      assert.deepEqual(profileFormula(t,p,q),rows[2*(p-1)+q-1]);
      profileChecks++;
    }
}
assert.deepEqual(profileChecks, 1020);
console.log(JSON.stringify({profileChecks}));
