"use strict";

const assert = require("node:assert/strict");

function offsets(digits, parity) {
  return digits.filter(d => d % 2 === parity).map(d => (d - parity) / 2);
}

function passesCoordinateRule(even, odd) {
  return even.every((x, i) => x >= odd[i] && odd[i] >= x - 1);
}

function firstDrop(digits, cutoff) {
  const counts = Array(cutoff + 1).fill(0n);
  counts[0] = 1n;
  for (let n = 1; n <= cutoff; n++) {
    for (const digit of digits) {
      const remainder = n - digit;
      if (remainder >= 0 && remainder % 2 === 0) counts[n] += counts[remainder / 2];
    }
    if (counts[n] < counts[n - 1]) return n;
  }
  return null;
}

function firstDropByProduct(digits, cutoff) {
  let counts = Array(cutoff + 1).fill(0n);
  counts[0] = 1n;
  for (let power = 1; power <= cutoff; power *= 2) {
    const next = Array(cutoff + 1).fill(0n);
    for (const digit of digits) {
      const shift = digit * power;
      for (let n = shift; n <= cutoff; n++) next[n] += counts[n - shift];
    }
    counts = next;
  }
  for (let n = 1; n <= cutoff; n++) {
    if (counts[n] < counts[n - 1]) return n;
  }
  return null;
}

let unbalanced = 0;
let passesRule = 0;
let drops = 0;
let latest = 0;
let example = null;
for (let mask = 1; mask < 2 ** 9; mask++) {
  const digits = [0];
  for (let digit = 1; digit <= 9; digit++) {
    if (mask & (1 << (digit - 1))) digits.push(digit);
  }
  const even = offsets(digits, 0);
  const odd = offsets(digits, 1);
  if (even.length !== odd.length) {
    unbalanced++;
  } else if (passesCoordinateRule(even, odd)) {
    passesRule++;
  } else {
    const drop = firstDrop(digits, 448);
    assert.notEqual(drop, null, "every remaining digit set has a drop");
    assert.equal(firstDropByProduct(digits, 448), drop);
    drops++;
    if (drop > latest) {
      latest = drop;
      example = digits;
    }
  }
}

assert.deepEqual({unbalanced, passesRule, drops, latest, example}, {
  unbalanced: 385,
  passesRule: 34,
  drops: 92,
  latest: 448,
  example: [0, 1, 2, 3, 5, 8],
});
const witness = [0, 1, 2, 3, 4, 5, 7, 10];
assert(!passesCoordinateRule(offsets(witness, 0), offsets(witness, 1)));
console.log(JSON.stringify({unbalanced, passesRule, drops, latest, example}, null, 2));
// The accompanying proof establishes that the witness is globally nondecreasing.
