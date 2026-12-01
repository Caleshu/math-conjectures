"use strict";

const assert = require("node:assert/strict");

function mod(x, m) {
  return ((x % m) + m) % m;
}

function gcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b) [a, b] = [b, a % b];
  return a;
}

function bezout(a, b) {
  let x0 = 1n, x1 = 0n;
  let y0 = 0n, y1 = 1n;
  while (b) {
    const q = a / b;
    [a, b] = [b, a - q * b];
    [x0, x1] = [x1, x0 - q * x1];
    [y0, y1] = [y1, y0 - q * y1];
  }
  assert.equal(a * a, 1n);
  return [a * x0, a * y0];
}

function pyramidal(d, x) {
  return d * (x * x * x - x) / 6n + x * (x + 1n) / 2n;
}

// The small test moduli use a direct search. The proof handles arbitrary moduli.
function slopes(m, multiplier, parityModulus, bResidue) {
  for (let a = 1n; a <= 2n * m; a += 2n) {
    for (let b0 = 0n; b0 < m * parityModulus; b0++) {
      if (mod(b0 - bResidue, parityModulus) ||
          (a * a + b0 * b0 + 1n) % m) continue;
      const stride = m * parityModulus;
      let b = b0 || stride;
      while (gcd(a * multiplier, b) !== 1n) b += stride;
      return [a, b, 1n];
    }
  }
  throw new Error("No slope residues");
}

function pairRules(d, a, sums, shifts) {
  const widths = sums.map((s, i) => [s + shifts[i], -shifts[i]]);
  const weights = sums.map(s => 2n + d * s);
  assert.equal(a.reduce((total, x, i) => total + x * x * weights[i], 0n), 0n);
  const twiceSlope = a.reduce((total, x, i) =>
    total + x * weights[i] * (widths[i][0] - widths[i][1]), 0n);
  assert.equal(twiceSlope % 2n, 0n);
  return {
    slope: twiceSlope / 2n,
    constant: widths.flat().reduce((u, x) => u + pyramidal(d, x), 0n),
    indices(n) {return a.flatMap((x, i) => [x * n + widths[i][0], -x * n + widths[i][1]]);}
  };
}

function construct(d) {
  if (d % 2n || d % 8n === 4n) {
    const odd = d % 2n === 1n;
    const h = odd ? 1n : 2n;
    const modulus = odd ? d : d / 4n;
    const a = slopes(modulus, (d + 2n) / h, odd ? 1n : 2n, 0n);
    const q = a.reduce((total, x) => total + x * x, 0n);
    const sums = [1n, 0n, -2n * q / d - a[0] * a[0]];
    assert.equal(2n * q % d, 0n);
    const start = pairRules(d, a, sums, [0n, 0n, 0n]);
    const [u, v] = bezout(a[0] * (d + 2n) / h, 2n * a[1] / h);
    assert.equal((1n - start.slope) % h, 0n);
    const k = (1n - start.slope) / h;
    return [pairRules(d, a, sums, [k * u, k * v, 0n])];
  }

  assert.equal(d % 4n, 2n);
  const e = d / 2n;
  const s1 = e % 4n === 1n ? 1n : -1n;
  const C1 = 1n + e * s1;
  const rules = [];
  for (const bResidue of [0n, 2n]) {
    const a = slopes(e, C1 / 2n, 4n, bResidue);
    const q = a.reduce((total, x) => total + x * x, 0n);
    const s3 = -q / e - s1 * a[0] * a[0];
    assert.equal(q % e, 0n);
    const sums = [s1, 0n, s3];
    const [u, v] = bezout(a[0] * C1 / 2n, (1n + e * s3) / 2n);
    for (const t2 of [0n, 1n]) {
      const start = pairRules(d, a, sums, [0n, t2, 0n]);
      assert.equal(start.slope % 4n, 0n);
      const k = (4n - start.slope) / 4n;
      rules.push(pairRules(d, a, sums, [k * u, t2, k * v]));
    }
  }
  return rules;
}

let parameters = 0;
let cases = 0;
for (let d = 1n; d <= 160n; d++) {
  if (d % 8n === 0n) continue;
  const rules = construct(d);
  for (let target = -40n; target <= 40n; target++) {
    const rule = rules.find(row => (target - row.constant) % row.slope === 0n);
    assert.ok(rule);
    const n = (target - rule.constant) / rule.slope;
    assert.equal(rule.indices(n).reduce((z,x) => z + pyramidal(d,x), 0n), target);
    cases++;
  }
  parameters++;
}
console.log(JSON.stringify({parameters, cases}));

const extraIdentities = [[10,[-3,-2,5,-4,-3,1],[0,0,0,0,-1,1],1,1],[18,[-3,-2,5,-4,-3,1],[0,-1,0,0,0,0],-1,0],[26,[-13,7,7,8,10,-1],[8,0,-4,-3,-10,18],-1,21237],[34,[-3,-2,5,-4,-3,1],[12,7,-4,-1,-5,23],1,75150],[42,[-22,1,-7,12,21,1],[4,3,8,2,-6,-1],-1,2630],[50,[-29,-2,-1,4,23,23],[0,-5,12,-2,2,-2],-1,12813],[58,[0,5,6,-7,1,1],[0,0,0,0,-1,-1],1,0],[66,[-22,-20,1,5,21,21],[-8,-1,9,-7,6,4],-1,1725],[74,[-43,-4,1,1,22,41],[-3,-2,-3,-1,1,3],-1,-346],[82,[-27,-4,-3,1,13,26],[8,3,2,-3,-3,-8],-1,-161],[90,[-17,-6,-1,3,12,15],[0,0,1,-1,0,0],-1,1],[98,[-19,-7,4,13,13,14],[-6,8,0,0,0,9],1,16320],[106,[-17,-9,-4,10,11,15],[-2,-7,-4,-2,6,3],-1,-2960],[114,[-29,-12,-9,11,18,27],[2,7,-4,-7,2,-3],-1,-1280]];
for (const [r, A, B, slope, constant] of extraIdentities) {
  const d=BigInt(r-2);
  const c=[0n,0n,0n,0n];
  for(let i=0;i<A.length;i++){
    const a=BigInt(A[i]),b=BigInt(B[i]);
    c[0]+=d*a**3n;
    c[1]+=3n*a*a*(d*b+1n);
    c[2]+=a*(d*(3n*b*b-1n)+6n*b+3n);
    c[3]+=d*(b**3n-b)+3n*b*(b+1n);
  }
  assert.equal(c[0],0n); assert.equal(c[1],0n);
  assert.equal(c[2],6n*BigInt(slope)); assert.equal(c[3],6n*BigInt(constant));
}
assert.equal(extraIdentities.length,14);
assert.ok(extraIdentities.every(([r],i)=>r===10+8*i));
console.log(JSON.stringify({additionalSideCounts:extraIdentities.map(([r])=>r)}));
