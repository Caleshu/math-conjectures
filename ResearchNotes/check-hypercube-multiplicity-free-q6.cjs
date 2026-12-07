function popcount(mask) {
  let count = 0;
  while (mask) {
    mask &= mask - 1n;
    count++;
  }
  return count;
}

function cube(dimension) {
  const size = 2 ** dimension;
  const vertices = Array.from({ length: size }, (_, vertex) => vertex);
  const bit = vertices.map(vertex => 1n << BigInt(vertex));
  const neighbors = vertices.map(vertex =>
    Array.from({ length: dimension }, (_, axis) => vertex ^ (1 << axis))
  );
  const faceBoundary = (vertex, axes) => {
    let boundary = 0n;
    for (const member of vertices) {
      if (((member ^ vertex) & ~axes) !== 0) continue;
      for (let axis = 0; axis < dimension; axis++) {
        if ((axes & (1 << axis)) === 0) {
          boundary |= bit[member ^ (1 << axis)];
        }
      }
    }
    return boundary;
  };
  return { vertices, bit, neighbors, faceBoundary };
}

function crossCheckWithDhar() {
  const dimension = 4;
  const { vertices, bit, neighbors, faceBoundary } = cube(dimension);
  const all = (1n << BigInt(vertices.length)) - 1n;
  const boundaries = vertices.map(q =>
    vertices.slice(0, -1).map(axes => faceBoundary(q, axes))
  );
  let checks = 0;
  for (let chips = 0n; chips <= all; chips++) {
    for (const q of vertices) {
      if ((chips & bit[q]) !== 0n) continue;
      let burned = bit[q];
      while (true) {
        const before = burned;
        for (const vertex of vertices) {
          if ((burned & bit[vertex]) !== 0n) continue;
          const count = neighbors[vertex].filter(v => (burned & bit[v]) !== 0n).length;
          const capacity = (chips & bit[vertex]) === 0n ? 0 : 1;
          if (count > capacity) burned |= bit[vertex];
        }
        if (before === burned) break;
      }
      const faceExists = boundaries[q].some(boundary => (boundary & chips) === boundary);
      if (faceExists !== (burned !== all)) throw Error("Dhar disagreement");
      checks++;
    }
  }
  console.log("Independent Q4 Dhar checks", checks);
}

function excludeDegree31() {
  const limit = 31;
  const { vertices, bit, neighbors, faceBoundary } = cube(6);
  const all = (1n << BigInt(vertices.length)) - 1n;
  const properAxes = vertices.slice(0, -1);
  const boundaries = vertices.map(q =>
    properAxes.map(axes => faceBoundary(q, axes))
      .filter(boundary => popcount(boundary) <= limit)
  );
  const anchor = bit[0] | bit[1];
  const fullSolution = chips =>
    vertices.every(q => (chips & bit[q]) !== 0n ||
      boundaries[q].some(boundary => (boundary & chips) === boundary)
    );
  let nodes = 0;
  function exists(chips, empty, budget) {
    nodes++;
    if (budget === 0) return fullSolution(chips);
    let best = null;
    for (const q of vertices) {
      if ((empty & bit[q]) === 0n) continue;
      const choices = [];
      let satisfied = false;
      for (const boundary of boundaries[q]) {
        if ((boundary & empty) !== 0n) continue;
        const missing = boundary & ~chips;
        if (missing === 0n) {
          satisfied = true;
          break;
        }
        const cost = popcount(missing);
        if (cost <= budget) choices.push({ missing, cost });
      }
      if (satisfied) continue;
      if (choices.length === 0) return false;
      if (best === null || choices.length < best.length) best = choices;
    }
    if (best !== null) {
      return best.some(({ missing, cost }) => exists(chips | missing, empty, budget - cost));
    }

    const undecided = all & ~(chips | empty);
    if (undecided === 0n) return true;
    let selected = -1;
    let score = -1;
    for (const q of vertices) {
      if ((undecided & bit[q]) === 0n) continue;
      let candidate = 0;
      for (const neighbor of neighbors[q]) {
        if ((empty & bit[neighbor]) !== 0n) candidate += 3;
        if ((chips & bit[neighbor]) !== 0n) candidate++;
      }
      if (candidate > score) {
        score = candidate;
        selected = q;
      }
    }
    const vertex = bit[selected];
    return exists(chips, empty | vertex, budget) ||
      exists(chips | vertex, empty, budget - 1);
  }

  for (let dimension = 1; dimension <= 3; dimension++) {
    nodes = 0;
    const boundary = faceBoundary(0, (1 << dimension) - 1);
    if (exists(boundary, anchor, limit - popcount(boundary))) {
      throw Error("Found a squarefree divisor with positive rank at degree at most 31");
    }
    console.log("Anchor face dimension", dimension, "nodes", nodes);
  }
}

excludeDegree31();
crossCheckWithDhar();
