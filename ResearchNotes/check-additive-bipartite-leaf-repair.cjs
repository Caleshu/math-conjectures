"use strict";

function neighborSums(rows, labels) {
  return rows.map(row => row.reduce((sum, j) => sum + labels[j], 0));
}
function transpose(rows, rightSize) {
  return Array.from({length: rightSize}, (_, j) =>
    rows.flatMap((row, i) => row.includes(j) ? [i] : []));
}
function lucky(rows, reverse, left, right) {
  const leftSums = neighborSums(rows, right);
  const rightSums = neighborSums(reverse, left);
  return rows.every((row, i) => row.every(j => leftSums[i] !== rightSums[j]));
}

let covered = 0;
for (let mask = 0; mask < (1 << 16); mask++) {
  const rows = Array.from({length: 4}, (_, i) =>
    Array.from({length: 4}, (_, j) => j).filter(j => (mask >>> (4 * i + j)) & 1));
  const reverse = transpose(rows, 4);
  const left = Array(4).fill(1);
  const right = Array(4).fill(2);
  const bad = reverse.filter(row => row.some(i => row.length === 2 * rows[i].length));
  if (bad.some(row => !row.some(i => rows[i].length === 1))) continue;
  for (const row of bad) left[row.find(i => rows[i].length === 1)] = 2;
  if (!lucky(rows, reverse, left, right)) throw Error("repair failed");
  covered++;
}

const rows = [[6,7],[1,6,7],[6,8],[5,6,8,13],[4,7,8],[3,5,7,8],[0,1,2,3],[0,1,4,5],[2,3,4,5],[11,12],[12,13],[9,13],[9,10,13],[3,10,11,12]];
const reverse = transpose(rows, 14);
if (JSON.stringify(rows) !== JSON.stringify(reverse)) throw Error("asymmetric graph");
if (Math.max(...rows.map(row => row.length)) !== 4) throw Error("wrong maximum degree");

const seen = new Set([0]);
const queue = [0];
for (const v of queue) {
  for (const i of rows[v % 14]) {
    const w = i + (v < 14 ? 14 : 0);
    if (!seen.has(w)) {
      seen.add(w);
      queue.push(w);
    }
  }
}
if (seen.size !== 28) throw Error("graph is disconnected");

const left = [1,1,1,1,1,1,1,1,1,2,1,1,1,1];
const right = [1,2,1,1,2,1,1,2,1,1,2,1,1,2];
if (!lucky(rows, reverse, left, right)) throw Error("invalid labeling");
if (lucky(rows, reverse, Array(14).fill(1), Array(14).fill(1))) throw Error("one label works");

for (const fixed of [1, 2]) {
  const constantSide = Array(14).fill(fixed);
  for (let mask = 0; mask < (1 << 14); mask++) {
    const variableSide = Array.from({length: 14}, (_, j) => 1 + ((mask >>> j) & 1));
    if (lucky(rows, reverse, constantSide, variableSide)) throw Error("constant side works");
  }
}
console.log("Leaf repair verified on " + covered + " of 65,536 four-by-four masks that meet the hypothesis.");
console.log("28-vertex witness is lucky, and all 32,768 fixed-side assignments fail.");
