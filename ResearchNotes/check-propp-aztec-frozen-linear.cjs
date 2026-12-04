'use strict';

// Coordinate sanity checks; the probability bounds are proved separately.
let blocks = 0, transitions = 0;
for (let n = 2; n <= 96; n++) {
  const board = (x,y) => Math.abs(2*x+1) + Math.abs(2*y+1) <= 2*n;
  const black = (x,y) => (x+y)%2===0;
  const side = y => y < 0 ? -1 : 1;
  const adjacent = (x,y) => [[x+1,y],[x-1,y],[x,y+1],[x,y-1]].filter(([a,b])=>board(a,b));
  function reference(x,y) {
    const left = -(n-Math.floor(Math.abs(y+0.5)));
    return [x+((x-left)%2===0 ? 1 : -1),y];
  }
  for (let y=-n;y<n;y++) {
    for (let x=-n;x<n;x++) {
      if (!board(x,y) || !black(x,y)) continue;
      const [hx] = reference(x,y);
      for (const [wx,wy] of adjacent(x,y)) {
        if (wx===hx && wy===y) continue;
        const [bx,by] = reference(wx,wy);
        if (!board(bx,by) || !black(bx,by)) throw Error('invalid reference');
        if (side(y)!==side(by)) continue;
        const drift = (bx-x)*(hx-x);
        if ((drift!==-1 && drift!==-2) || Math.abs(by-y)>1) throw Error('invalid drift');
        transitions++;
      }
    }
  }
  const used = new Set();
  for (let x=-n;x<n;x+=8) {
    const footprint = new Set();
    for (const y of [-1,0]) for (const j of [x,x+1]) {
      if (!board(j,y)) throw Error('invalid seam block');
      const [hx] = reference(j,y);
      if (hx!==2*x+1-j) throw Error('reference exits seam block');
      if (black(j,y)) continue;
      const vertical = -1-y;
      if (!black(j,vertical) || !board(j,vertical)) throw Error('invalid forced edge');
      for (const [bx,by] of adjacent(j,y)) {
        if (!black(bx,by)) throw Error('competitor has wrong color');
        footprint.add(bx+','+by);
      }
    }
    for (const k of footprint) {
      if (used.has(k)) throw Error('seam block footprints overlap');
      used.add(k);
    }
    blocks++;
  }
}
if (blocks!==1199 || transitions!==884640) throw Error('unexpected replay totals');
console.log(JSON.stringify({orders:95,blocks,transitions}));
