"use strict";

function nonattackingDifference(vector, n) {
  const seen = new Uint8Array(n);
  seen[0] = 1;
  let sums = [0];
  for (const value of vector) {
    const added = [];
    for (const sum of sums) {
      const next = (sum + value) % n;
      if (seen[next]) return false;
      seen[next] = 1;
      added.push(next);
    }
    sums = sums.concat(added);
  }
  return true;
}

function allowedDifferences(n, d) {
  const values = [];
  const vector = Array(d).fill(0);
  function build(i) {
    if (i === d) {
      if (nonattackingDifference(vector,n)) values.push([...vector]);
      return;
    }
    for (let j=1;j<n;j++) { vector[i] = j; build(i+1); }
  }
  build(0);
  return values;
}

function maximumCliqueFromOrigin(n, d) {
  const vectors = allowedDifferences(n, d);
  const differenceAllowed = new Set(vectors.map(x => x.join(",")));
  const near = vectors.map((x, i) => {
    const set = new Uint8Array(vectors.length);
    for (let j = 0; j < i; j++) {
      const y = vectors[j];
      set[j] = Number(differenceAllowed.has(x.map((v, k) => (v - y[k] + n) % n).join(",")));
    }
    return set;
  });

  function joined(x, y) {
    return x > y ? near[x][y] : near[y][x];
  }

  let best = [];
  let nodes = 0;
  const picked = [];
  function expand(uncolored) {
    nodes++;
    const order = [];
    const bound = [];
    let color = 0;
    while (uncolored.length) {
      const rest = [];
      const same = [];
      color++;
      for (const v of uncolored) {
        if (same.some(w => joined(v, w))) rest.push(v);
        else {
          same.push(v);
          order.push(v);
          bound.push(color);
        }
      }
      uncolored = rest;
    }
    for (let i = order.length - 1; i >= 0; i--) {
      if (picked.length + bound[i] <= best.length) return;
      const v = order[i];
      picked.push(v);
      if (picked.length > best.length) best = [...picked];
      const children = order.slice(0, i).filter(w => joined(v, w));
      if (children.length) expand(children);
      picked.pop();
    }
  }

  expand(vectors.map((_, i) => i));
  return { n, d, maximum: 1 + best.length, nodes, witness: [Array(d).fill(0), ...best.map(i => vectors[i])] };
}

function signedNormals(d) {
  let normals = [[]];
  for (let i=0;i<d;i++) normals=normals.flatMap(row=>[-1,0,1].map(x=>[...row,x]));
  return normals.filter(row=>row.find(x=>x!==0)===1);
}

function verifyWitness(witness,n) {
  const normals=signedNormals(witness[0].length);
  for (const v of normals) {
    const values=witness.map(row=>row.reduce((sum,x,i)=>sum+x*v[i],0));
    const projected=new Set(values.map(value=>(value%n+n)%n));
    if (projected.size!==witness.length) throw new Error("Projection repeats");
  }
}

function leastPrime(n) {
  for (let p=2n;p*p<=n;p++) if (n%p===0n) return p;
  return n;
}

function valuation2(n) {
  let count=0;
  while (n%2===0) { n/=2; count++; }
  return count;
}

const assert=require("node:assert/strict");
const small=[];
for (const [n,maximum] of [[7,1],[8,2],[9,3],[10,4],[11,11],[12,6],[13,13],[14,8],[15,9]]) {
  const out=maximumCliqueFromOrigin(n,3);
  assert.equal(out.maximum,maximum);
  verifyWitness(out.witness,n);
  small.push(out);
}

const powerOfTwoCounts=[];
for (let d=2;d<=4;d++) {
  const list=allowedDifferences(2**d,d);
  const expected=Array.from({length:d},(_,i)=>i);
  for (const row of list) assert.deepEqual(row.map(valuation2).sort((a,b)=>a-b),expected);
  const factorial=expected.reduce((acc,i)=>acc*(i+1),1);
  assert.equal(list.length,factorial * 2**(d*(d-1)/2));
  powerOfTwoCounts.push([d,list.length]);
}

for (const [n,d,divisor] of [[9,3,3],[21,4,7]]) {
  assert.ok(allowedDifferences(n,d).every(row=>row.every(x=>x%divisor!==0)));
}

assert.equal(leastPrime(529n), 23n);
const witness529=Array.from({length:23},(_,t)=>Array.from({length:9},(_,i)=>t*2**i%529));
verifyWitness(witness529,529);

const fermat=2n**32n+1n;
assert.equal(fermat,641n*6700417n);
assert.equal(leastPrime(641n),641n);
assert.equal(leastPrime(6700417n),6700417n);
console.log(JSON.stringify({small,powerOfTwoCounts,witness529Size:witness529.length,fermatMaximum:641}));
