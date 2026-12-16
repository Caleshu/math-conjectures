// No dependencies. Enumerate extensions of the fixed edge 0000000--0000011.
const pop = x => { let k = 0; for (; x; x &= x - 1) k++; return k; };
const V = [...Array(128).keys()].filter(x =>
  pop(x) % 2 === 0 && pop(x) >= 4 && pop(x ^ 3) >= 4);
if (V.length !== 32) throw Error("wrong candidate count");
const A = V.map(x => V.map(y => pop(x ^ y) === 2));
const selected = [], degree = new Uint8Array(V.length);
let nodes = 0;
function extend(next) {
  nodes++;
  if (selected.length === 7) return true;
  for (let v = next; v <= V.length - (7 - selected.length); v++) {
    const hits = selected.filter(u => A[u][v]);
    if (hits.length > 1 || hits.some(u => degree[u] === 1)) continue;
    selected.push(v);
    degree[v] = hits.length;
    for (const u of hits) degree[u]++;
    if (extend(v + 1)) return true;
    for (const u of hits) degree[u]--;
    selected.pop();
  }
  return false;
}
if (extend(0)) throw Error("found seven additional vertices");
console.log({candidates: V.length, nodes, extendsFixedEdgeToNine: false});
