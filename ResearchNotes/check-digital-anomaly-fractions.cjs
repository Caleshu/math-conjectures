"use strict";

function scan(k, maxBase) {
  const spf = new Uint32Array(maxBase + 1);
  for (let p = 2; p <= maxBase; p++) {
    if (spf[p]) continue;
    for (let m = p; m <= maxBase; m += p) if (!spf[m]) spf[m] = p;
  }
  const results = [];
  const candidates = [];
  for (let B = 2; B <= maxBase; B++) {
    const N = B ** k;
    if (!Number.isSafeInteger(N)) throw new Error("Unsafe integer bound");
    const lower = N - Math.ceil(Math.sqrt(N)) - 1;
    const upper = N - 1;
    const powers = [];
    let b = B;
    while (b > 1) {
      const p = spf[b];
      let exponent = 0;
      while (b % p === 0) { b /= p; exponent++; }
      const values = [];
      let power = 1;
      for (let j = 0; j <= 3 * k * exponent && power <= upper; j++) {
        values.push(power);
        power *= p;
      }
      powers.push(values);
    }
    powers.sort((a, b) => b.length - a.length);
    const groups = [[1], [1]];
    for (const values of powers) {
      const i = groups[0].length <= groups[1].length ? 0 : 1;
      const next = [];
      for (const x of groups[i]) for (const y of values) if (x * y <= upper) next.push(x * y);
      groups[i] = next;
    }
    const small = groups[0].length <= groups[1].length ? groups[0] : groups[1];
    const large = (small === groups[0] ? groups[1] : groups[0]).sort((a,b)=>a-b);
    for (const a of small) {
      let left = 0;
      let right = large.length;
      while (left < right) {
        const mid = (left + right) >>> 1;
        if (a * large[mid] < lower) left = mid + 1;
        else right = mid;
      }
      for (let j = left; j < large.length && a * large[j] <= upper; j++) {

        const d = BigInt(a * large[j]);
        const n = BigInt(N);
        const y = n - d;
        const numerator = n * y * y;
        if (numerator % d !== 0n) throw new Error("Bad divisor");
        const x = numerator / d;
        candidates.push({B, x:String(x), y:String(y)});
        if (x >= n / BigInt(B) && x < n) results.push({B,k,x:String(x),y:String(y)});
      }
    }
  }
  return { k, maxBase, candidates, results };
}

function direct(maxBase) {
  const rows=[];
  for (let B=2; B<=maxBase; B++) {
    const b=BigInt(B), n=b*b;
    for (let y=1n;y<b;y++) {
      const d=n-y;
      const numerator=n*y*y;
      if (numerator%d!==0n) continue;
      const x=numerator/d;
      if (x>=b && x<n) rows.push({B,k:2,x:String(x),y:String(y)});
    }
  }
  return rows;
}
function pell(count) {
  const D=46n, P=24335n, Q=3588n;
  const pp=P*P+D*Q*Q, qq=2n*P*Q;
  const rows=[];
  let s=P,t=Q;
  for(let j=0;j<count;j++) {
    const y=(s-1n)/23n, n=t*t, x=2n*n/23n;
    if(s*s-D*t*t!==1n || (s-1n)%23n!==0n || t%23n!==0n || y%3n!==2n || x<t || x>=n || x*(n-y)!==n*y*y) throw Error("Invalid Pell row");
    if(j<2) rows.push({B:String(t),x:String(x),y:String(y)});
    [s,t]=[pp*s+D*qq*t,qq*s+pp*t];
  }
  return rows;
}

function gcdInt(a, b) {
  while (b) [a, b] = [b, a % b];
  return a;
}

function fundamentalPell(D) {
  const a0 = BigInt(Math.floor(Math.sqrt(Number(D))));
  let m = 0n;
  let d = 1n;
  let a = a0;
  let p0 = 0n;
  let p1 = 1n;
  let q0 = 1n;
  let q1 = 0n;
  for (;;) {
    const p = a * p1 + p0;
    const q = a * q1 + q0;
    if (p * p - D * q * q === 1n) return [p, q];
    [p0, p1] = [p1, p];
    [q0, q1] = [q1, q];
    m = d * a - m;
    d = (D - m * m) / d;
    a = (a0 + m) / d;
  }
}

function checkFractions(maxDenominator) {
  let checked = 0;
  let excludedSquares = 0;
  for (let b = 2n; b <= BigInt(maxDenominator); b++) {
    for (let a = 1n; a < b; a++) {
      if (gcdInt(a, b) !== 1n) continue;
      const D = a * b;
      const root = BigInt(Math.floor(Math.sqrt(Number(D))));
      if (root * root === D) { excludedSquares++; continue; }
      const [r, s] = fundamentalPell(D);
      const modulus = 2n * b;
      let u = r;
      let v = s;
      for (;;) {
        if (u % modulus === 1n && v % modulus === 0n && a * a * v >= 2n * b) break;
        [u, v] = [r * u + D * s * v, s * u + r * v];
      }
      const B = a * v / 2n;
      const y = a * (u - 1n) / (2n * b);
      const N = B * B;
      const x = a * N / b;
      if (a * N % b || b * x !== a * N || x < B || x >= N || x * (N - y) !== N * y * y) {
        throw Error("Invalid rational fractional part " + a + "/" + b);
      }
      checked++;
    }
  }
  return {checked, excludedSquares};
}

const assert=require("node:assert/strict");
const data=[[2,5000],[3,200000],[4,9700],[5,1500],[6,450]].map(([k,n])=>scan(k,n));
assert.deepEqual(data[0].results,direct(5000));
assert.deepEqual(data[0].results.map(({B})=>B),[6,42,204,390,2310,3150,3588]);
assert.ok(data.slice(1).every(row=>row.results.length===0));
assert.deepEqual(checkFractions(20),{checked:122,excludedSquares:5});
console.log(JSON.stringify({data,fractions:checkFractions(20),pell:pell(100)}));
