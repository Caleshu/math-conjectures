"use strict";

// Check the largest-label insertion recurrence against the 12323 Catalan formula.
// Run with Node.js. The optional argument gives the largest length to check.
const assert = require("node:assert/strict");
const limit = Number(process.argv[2] ?? 20);
assert(Number.isInteger(limit) && limit >= 5);
const matrix = () => Array.from({ length: limit + 1 }, () => Array(limit + 1).fill(0n));
const avoid = matrix();
const oneGap = matrix();
const oneOccurrence = matrix();
const marked = Array.from({ length: limit + 1 }, matrix);
const binomial = matrix();
for (let n = 0; n <= limit; n++) {
  binomial[n][0] = binomial[n][n] = 1n;
  for (let k = 1; k < n; k++) {
    binomial[n][k] = binomial[n - 1][k - 1] + binomial[n - 1][k];
  }
}
function distribute(copies, gaps) {
  if (gaps === 0) return BigInt(copies === 0);
  return binomial[copies + gaps - 1][copies];
}
for (let length = 1; length <= limit; length++) {
  avoid[length][length] = 1n;
  if (length >= 2) marked[length][length][1] = 1n;
}
for (let n = 1; n < limit; n++) {
  for (let d = 1; d <= n; d++) {
    const avoidCount = avoid[n][d];
    const oneGapCount = oneGap[n][d];
    const oneCount = oneOccurrence[n][d];
    const oldMarks = marked[n][d];
    if (!(avoidCount || oneGapCount || oneCount)) continue;
    oneOccurrence[n + 1][0] += oneGapCount;
    for (let i = 1; i <= d; i++) {
      for (let run = 1; n + run <= limit; run++) {
        const singleLength = n + run;
        const singleGaps = run + d - i;
        avoid[singleLength][singleGaps] += avoidCount;
        oneGap[singleLength][singleGaps] += oneGapCount;
        oneOccurrence[singleLength][singleGaps] += oneCount;
        if (singleLength < limit) oneOccurrence[singleLength + 1][singleGaps] += oneGapCount;
        if (run >= 2) marked[singleLength][singleGaps][1] += avoidCount;
        for (let mark = i; mark < d; mark++) {
          marked[singleLength][singleGaps][run + mark - i] += oldMarks[mark];
        }
        for (let j = i + 1; j <= d; j++) {
          for (let extra = 0; singleLength + 1 + extra <= limit; extra++) {
            const length = singleLength + 1 + extra;
            const gaps = run + j - i;
            const ways = distribute(extra, d - j + 1);
            avoid[length][gaps] += avoidCount * ways;
            oneOccurrence[length][gaps] += oneCount * ways;
            if (length < limit) oneOccurrence[length + 1][gaps] += oneGapCount * ways;
            if (run >= 2) marked[length][gaps][1] += avoidCount * ways;
            for (let mark = i; mark < j; mark++) {
              marked[length][gaps][run + mark - i] += oldMarks[mark] * ways;
            }
            if (run === 1 && j === i + 1 && oldMarks[i]) {
              let weightedWays = 0n;
              for (let skipped = 0; skipped <= d - j; skipped++) {
                weightedWays += distribute(extra, d - j + 1 - skipped);
              }
              oneGap[length][gaps] += oldMarks[i] * weightedWays;
            }
          }
        }
      }
    }
  }
}
const catalan = Array(limit + 1).fill(0n);
catalan[0] = 1n;
for (let n = 1; n <= limit; n++) {
  for (let i = 0; i < n; i++) catalan[n] += catalan[i] * catalan[n - 1 - i];
}
let catalanFifth = Array(limit + 1).fill(0n);
catalanFifth[0] = 1n;
for (let power = 0; power < 5; power++) {
  const next = Array(limit + 1).fill(0n);
  for (let i = 0; i <= limit; i++) {
    for (let j = 0; i + j <= limit; j++) next[i + j] += catalanFifth[i] * catalan[j];
  }
  catalanFifth = next;
}
for (let n = 5; n <= limit; n++) {
  let expected = 0n;
  for (let highLength = 4; highLength < n; highLength++) {
    expected += catalanFifth[highLength - 4] * binomial[n - 2][highLength - 1];
  }
  const actual = oneOccurrence[n].reduce((sum, count) => sum + count, 0n);
  assert.equal(actual, expected, "Catalan formula failed at length " + n);
  console.log(n, actual.toString());
}
