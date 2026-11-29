"use strict";
const assert = require("node:assert/strict");

// Enumerate each rank-m subspace by its unique reduced row echelon basis.
// On the pivot coordinates, a forbidden vector has coefficients in {−1,0,1}.
function enumerate(m, onGood) {
 const d=2*m, pivots=[], rows=Array.from({length:m},()=>Array(d).fill(0));
 const result={visited:0,good:0,patterns:{},first:{}};
 let signs=[[]];for(let i=0;i<m;i++)signs=signs.flatMap(a=>[-1,0,1].map(s=>[...a,s]));signs=signs.filter(a=>a.some(Boolean));
 function inspect(nonpivots){
  result.visited++;
  for(const s of signs){
   let escapes=false;for(const j of nonpivots){let dot=0;for(let i=0;i<m;i++)dot+=s[i]*rows[i][j];dot=(dot%5+5)%5;if(dot===2||dot===3){escapes=true;break;}}
   if(!escapes)return;
  }
  result.good++; onGood(rows);
  const classes={};for(let j=0;j<d;j++){const col=rows.map(row=>row[j]);const t=col.find(x=>x)||0;const norm=t?[0,1,3,2,4][t]:0;const k=col.map(x=>x*norm%5).join('');const list=classes[k]??=[];list.push(Math.min(t,5-t));}
  const diff=Object.values(classes).map(xs=>xs.slice().sort().join('')).sort().join("|");
  result.patterns[diff]=(result.patterns[diff]??0)+1;result.first[diff]??=rows.map(a=>a.slice());
 }
 function pivotChoice(start){if(pivots.length===m){rows.forEach(a=>a.fill(0));pivots.forEach((p,i)=>rows[i][p]=1);const other=Array.from({length:d},(_,i)=>i).filter(i=>!pivots.includes(i));
  const free=[];for(let i=0;i<m;i++)for(const j of other)if(j>pivots[i])free.push([i,j]);function fill(k){if(k===free.length){inspect(other);return;}const [i,j]=free[k];for(let x=0;x<5;x++){rows[i][j]=x;fill(k+1);}}fill(0);return;}
  for(let j=start;j<=d-(m-pivots.length);j++){pivots.push(j);pivotChoice(j+1);pivots.pop();}
 }
 pivotChoice(0);return result;
}

const mod = x => (x % 5 + 5) % 5;
const inverse = [0, 1, 3, 2, 4];
const key = rows => rows.map(row => row.join("")).join("");

function reduce(rows) {
  let rank = 0;
  for (let j = 0; j < rows[0].length && rank < rows.length; j++) {
    let i = rank;
    while (i < rows.length && rows[i][j] === 0) i++;
    if (i === rows.length) continue;
    [rows[rank], rows[i]] = [rows[i], rows[rank]];
    const multiplier = inverse[rows[rank][j]];
    for (let k = j; k < rows[rank].length; k++) rows[rank][k] = mod(multiplier * rows[rank][k]);
    for (let i = 0; i < rows.length; i++) {
      if (i === rank || rows[i][j] === 0) continue;
      const multiplier = rows[i][j];
      for (let k = j; k < rows[i].length; k++) rows[i][k] = mod(rows[i][k] - multiplier * rows[rank][k]);
    }
    rank++;
  }
  return rows;
}

const paired4 = enumerate(2, () => {});
assert.equal(paired4.visited, 806);
assert.equal(paired4.good, 108);

const m = 3;
const d = 2 * m;
const unseen = new Set();
const summary = enumerate(m, rows => unseen.add(key(rows)));
assert.equal(summary.visited, 2558556);
assert.equal(summary.good, 79800);
assert.equal(unseen.size, summary.good);

const threeCycle = key([[1,0,0,2,0,1],[0,1,0,1,2,0],[0,0,1,0,1,2]]);
const orbits = [];
for (const seed of unseen) {
  const queue = [seed];
  unseen.delete(seed);
  for (let i = 0; i < queue.length; i++) {
    const current = queue[i];
    const rows = Array.from({length: m}, (_, r) =>
      current.slice(r * d, (r + 1) * d).split("").map(Number));
    // A sign change in coordinate 0 and adjacent swaps generate all signed permutations.
    for (let op = -1; op < d - 1; op++) {
      const image = rows.map(row => row.slice());
      for (const row of image) {
        if (op < 0) row[0] = mod(-row[0]);
        else [row[op], row[op + 1]] = [row[op + 1], row[op]];
      }
      const next = key(reduce(image));
      if (unseen.delete(next)) queue.push(next);
    }
  }
  orbits.push({size: queue.length, representative: seed, containsThreeCycle: queue.includes(threeCycle)});
}
orbits.sort((a, b) => a.size - b.size);
assert.deepEqual(orbits.map(orbit => orbit.size), [120, 2880, 5760, 5760, 7680, 11520, 23040, 23040]);
const pairFree = Object.entries(summary.patterns)
  .filter(([pattern]) => pattern.split("|").length === d)
  .reduce((sum, [, count]) => sum + count, 0);
assert.equal(pairFree, 7680);
assert.deepEqual(orbits.filter(orbit => orbit.containsThreeCycle).map(orbit => orbit.size), [7680]);
console.log(JSON.stringify({dimension4: paired4.good, dimension6: summary.good, pairFree, orbits}, null, 2));
