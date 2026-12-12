const assert = require("node:assert/strict");
const oldBound = 1122462048n;
assert((183n**6n + 1n)**2n <= oldBound**3n);
assert((184n**6n + 1n)**2n > oldBound**3n);
const cap = 31;
const limit = 2 * cap**3;
const prime = new Uint8Array(limit);
prime.fill(1, 2);
for (let p = 2; p*p < limit; p++) if (prime[p])
  for (let q = p*p; q < limit; q += p) prime[q] = 0;
const powers = [];
for (let p = 2; p < limit; p++) if (prime[p])
  for (let P=p,e=1; P<limit; P*=p,e++) powers.push({P,p,e});
powers.sort((a,b) => a.P-b.P);
let bases=0, denominators=0;
for (const {P,p,e} of powers) {
  if (P>cap) break;
  const threshold = (BigInt(P)**6n+1n)**2n;
  for (const {P:Q,p:q,e:f} of powers) {
    const B=BigInt(P*Q), N=B**3n;
    if (N>=threshold) break;
    if (Q<=P || p===q) continue;
    bases++;
    let a=1n;
    for (let i=0;i<=9*e;i++,a*=BigInt(p)) {
      let d=a;
      for (let j=0;j<=9*f;j++,d*=BigInt(q)) {
        if (d>=N) break;
        const y=N-d;
        if (y*y>=d) continue;
        denominators++;
        const z=N*y*y;
        if (z%d===0n) assert(z/d<B*B || z/d>=N, `Counterexample: B=${B}, x=${z/d}, y=${y}`);
      }
    }
  }
}
console.log({bases, denominators, counterexamples:0});
