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


function stirling(n, k) {
  let row = [1];
  for (let i = 1; i <= n; i++) {
    const next = Array(i + 1).fill(0);
    for (let j = 1; j <= i; j++) next[j] = (row[j - 1] ?? 0) + j * (row[j] ?? 0);
    row = next;
  }
  return row[k] ?? 0;
}

const patterns4 = [];
forEachRgf(4, word => patterns4.push(word.join("")));
let classes = [patterns4];
for (let n = 5; n <= 8; n++) {
  const candidates = classes.flat();
  const rows = histograms(4, n, candidates);
  const count = new Map(candidates.map((pattern, i) => [pattern, rows[i][1]]));
  classes = classes.flatMap(group => {
    const byCount = new Map();
    for (const pattern of group) {
      const k = count.get(pattern);
      if (!byCount.has(k)) byCount.set(k, []);
      byCount.get(k).push(pattern);
    }
    return [...byCount.values()].filter(set => set.length > 1);
  });
}
assert.deepEqual(classes, [["1121", "1211"], ["1223", "1234"]]);
console.log(JSON.stringify({classes}));

let checks = 0;
for (let a = 2; a <= 6; a++) {
  const first = Array.from({length: a}, (_, i) => i + 1).join("");
  const strings = [first + a + (a + 1), first + (a + 1) + (a + 2)];
  for (let n = a + 2; n <= 9; n++) {
    const expectedZero = Array.from({length: a + 2}, (_, k) => stirling(n, k))
      .reduce((sum, value) => sum + value, 0);
    const expectedOne = stirling(n - 1, a + 1);
    for (const row of histograms(a + 2, n, strings)) {
      assert.equal(row[0], expectedZero);
      assert.equal(row[1], expectedOne);
      checks++;
    }
  }
}
const rows = histograms(4, 7, ["1223", "1234"]);
assert.deepEqual(rows.map(row => row[2]), [122, 123]);
console.log(JSON.stringify({checks, exactlyTwoAtLength7: rows.map(row => row[2])}));

const patterns5 = [];
forEachRgf(5, word => patterns5.push(word.join("")));
let five = [patterns5];
function expectedFive(n) {
  let v = [1, ...Array(n-5).fill(0)];
  for (const m of [1, 2, 2, 4])
    for (let j=1;j<v.length;j++) v[j] += m*v[j-1];
  return v.at(-1);
}
for (let n=6;n<=10;n++) {
  const ps=five.flat();
  const rows=histograms(5,n,ps);
  const count=new Map(ps.map((p,i)=>[p,rows[i][1]]));
  for (const p of ["12342","12343"]) assert.equal(count.get(p),expectedFive(n));
  five=five.flatMap(group=>{
    const by=new Map();
    for (const p of group) {
      const k=count.get(p);
      if (!by.has(k)) by.set(k,[]);
      by.get(k).push(p);
    }
    return [...by.values()].filter(group=>group.length>1);
  });
}
assert.deepEqual(five,[
  ["12232","12322"],
  ["11121","11211","12111"],
  ["12334","12345"],
  ["12123","12323"],
  ["12342","12343"]
]);
console.log(JSON.stringify({lengthFiveCandidates:five}));

const witnesses = ["12232","12322","11121","12123","12342","12334"];
assert.deepEqual(histograms(5,7,witnesses).map(row=>row[1]),[45,45,43,55,53,65]);
