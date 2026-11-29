// Run with Node.js. Enumerate labeled complements on eight vertices.
const order = 8;
const windowSize = 6;
const target = 13;
const cliqueSize = 5;
const fullMask = (1 << order) - 1;
const chooseTwo = value => value * (value - 1) / 2;
const popCount = new Uint8Array(fullMask + 1);
for (let mask = 1; mask <= fullMask; mask++) {
  popCount[mask] = popCount[mask >> 1] + (mask & 1);
}

const windowsByLastVertex = Array.from({ length: order }, (_, vertex) => {
  const windows = [];
  for (let mask = 0; mask < (1 << vertex); mask++) {
    if (popCount[mask] === windowSize - 1) windows.push(mask | (1 << vertex));
  }
  return windows;
});
const neighbors = new Uint8Array(order);
let accepted = 0;
let maximumEdges = 0;
let peelingFailures = 0;

function containsForbiddenWindow(vertex) {
  for (const window of windowsByLastVertex[vertex]) {
    if (popCount[window & neighbors[vertex]] < 2) continue;
    let other = 0;
    for (; other < vertex; other++) {
      if ((window & (1 << other)) && popCount[neighbors[other] & window] < 2) break;
    }
    if (other === vertex) return true;
  }
  return false;
}

function peelsToClique() {
  let remaining = fullMask;
  while (popCount[remaining] > cliqueSize) {
    let leaf = 0;
    for (; leaf < order; leaf++) {
      if ((remaining & (1 << leaf)) && popCount[neighbors[leaf] & remaining] === 1) break;
    }
    if (leaf === order) return false;
    remaining ^= 1 << leaf;
  }
  for (let vertex = 0; vertex < order; vertex++) {
    if ((remaining & (1 << vertex)) &&
        popCount[neighbors[vertex] & remaining] !== cliqueSize - 1) return false;
  }
  return true;
}

function enumerate(vertex, edges) {
  if (vertex === order) {
    accepted++;
    maximumEdges = Math.max(maximumEdges, edges);
    if (!peelsToClique()) peelingFailures++;
    return;
  }
  const remainingEdgeSlots = chooseTwo(order) - chooseTwo(vertex + 1);
  for (let newNeighbors = 0; newNeighbors < (1 << vertex); newNeighbors++) {
    const nextEdges = edges + popCount[newNeighbors];
    if (nextEdges + remainingEdgeSlots < target) continue;
    neighbors[vertex] = newNeighbors;
    for (let other = 0; other < vertex; other++) {
      if (newNeighbors & (1 << other)) neighbors[other] |= 1 << vertex;
    }
    if (!containsForbiddenWindow(vertex)) enumerate(vertex + 1, nextEdges);
    for (let other = 0; other < vertex; other++) neighbors[other] &= ~(1 << vertex);
    neighbors[vertex] = 0;
  }
}

enumerate(0, 0);
if (accepted !== 17920 || maximumEdges !== 13 || peelingFailures !== 0) {
  throw new Error(JSON.stringify({ accepted, maximumEdges, peelingFailures }));
}
console.log(JSON.stringify({ order, windowSize, maximumEdges, accepted, peelingFailures }));
