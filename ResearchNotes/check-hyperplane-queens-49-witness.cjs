"use strict";

const assert = require("node:assert/strict");

const n = 49;
const points = [[0,1,11],[1,4,27],[2,12,37],[3,28,40],[7,14,29],[8,30,24],[10,6,4],[11,15,47],[12,33,1],[13,21,34],[14,34,12],[16,13,9],[17,41,0],[18,44,31],[19,47,16],[20,35,2],[25,8,45],[26,10,7],[27,22,26],[29,31,36],[31,36,21],[33,2,13],[34,40,39],[35,26,19],[36,23,42],[37,0,3],[38,18,38],[39,32,41],[40,29,10],[43,3,44],[45,7,14],[47,17,8],[48,42,43]];

assert.equal(points.length, 33);
assert.ok(points.every(point => point.length === 3 &&
  point.every(value => Number.isInteger(value) && value >= 0 && value < n)));

const normals = [];
for (const a of [-1, 0, 1]) {
  for (const b of [-1, 0, 1]) {
    for (const c of [-1, 0, 1]) {
      if ([a, b, c].find(value => value !== 0) === 1) normals.push([a, b, c]);
    }
  }
}
assert.equal(normals.length, 13);
const records = normals.map(v => {
  const images = new Set(points.map(point => {
    const product = v.reduce((sum, value, i) => sum + value * point[i], 0);
    return ((product % n) + n) % n;
  }));
  assert.equal(images.size, points.length, "Repeated projection for " + v.join(","));
  return { normal: v, distinct: images.size };
});
console.log(JSON.stringify(records));
