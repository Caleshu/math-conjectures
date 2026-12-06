const steps = [[1,0],[-1,0],[0,1],[0,-1]];
const key = ([x,y]) => x + "," + y;
const point = label => label.split(",").map(Number);
function neighbors(label) {
  const [x,y] = point(label);
  return steps.map(([a,b]) => key([x+a,y+b]));
}
function whiteBall(center, radius) {
  const [a,b] = point(center), whites = [];
  for (let x=a-radius; x<=a+radius; x++) {
    for (let y=b-radius; y<=b+radius; y++) {
      if (((x+y)&1) && Math.abs(x-a)+Math.abs(y-b)<=radius) whites.push(key([x,y]));
    }
  }
  return whites;
}
function setup(holes, whiteHole) {
  const targets = [...new Set(holes.flatMap(h => whiteBall(h,3)))]
    .filter(w => w !== whiteHole)
    .sort((a,b) => point(a)[0]-point(b)[0] || point(a)[1]-point(b)[1]);
  const neighborsOfTargets = [...new Set(targets.flatMap(neighbors))];
  const black = neighborsOfTargets.filter(b => !holes.includes(b));
  const mandatory = new Set(whiteHole ? neighbors(whiteHole) : []);
  if (holes.some(b => neighbors(b).some(w => !targets.includes(w))) ||
      [...mandatory].some(b => !black.includes(b)) ||
      (whiteHole && holes.some(h => point(h).reduce((s,c,i) => s+Math.abs(c-point(whiteHole)[i]),0)!==3))) {
    throw new Error("Invalid shielding geometry");
  }
  return {targets, black, mandatory, prioritySites:neighborsOfTargets.length};
}
function countByBlack({targets, black, mandatory}) {
  const targetBits = new Map(targets.map((w,i) => [w,1<<i]));
  const size = 1<<targets.length;
  let dp = new Float64Array(size);
  dp[0] = 1;
  for (const b of black) {
    const options = neighbors(b).reduce((m,w) => m|(targetBits.get(w)??0),0);
    const next = mandatory.has(b) ? new Float64Array(size) : dp.slice();
    for (let used=0; used<size; used++) {
      if (!dp[used]) continue;
      for (let free=options&~used; free; free&=free-1) {
        next[used|(free&-free)] += dp[used];
      }
    }
    dp = next;
  }
  return dp[size-1];
}
function countByWhite({targets, black, mandatory}) {
  const blackBits = new Map(black.map((b,i) => [b,1<<i]));
  const required = [...mandatory].reduce((m,b) => m|blackBits.get(b),0);
  const options = targets.map(w => neighbors(w).reduce((m,b) => m|(blackBits.get(b)??0),0));
  const future = Array(options.length+1).fill(0);
  for (let i=options.length-1; i>=0; i--) future[i]=future[i+1]|options[i];
  const memo = options.map(() => new Map());
  function count(i,used) {
    if (i===options.length) return Number((used&required)===required);
    if (((used|future[i])&required)!==required) return 0;
    used &= future[i]|required;
    if (memo[i].has(used)) return memo[i].get(used);
    let total=0;
    for (let free=options[i]&~used; free; free&=free-1) {
      total += count(i+1,used|(free&-free));
    }
    memo[i].set(used,total);
    return total;
  }
  return count(0,0);
}
function choose(n,k) {
  let count=1n;
  for (let i=1; i<=k; i++) count=count*BigInt(n-i+1)/BigInt(i);
  return count;
}
const cases = [
  {holes:["0,0"],whiteHole:null,targetCount:16,siteCount:25,expected:2725553},
  {holes:["0,0","1,1"],whiteHole:"-2,1",targetCount:19,siteCount:30,expected:858954},
];
for (const c of cases) {
  const g=setup(c.holes,c.whiteHole);
  const a=countByBlack(g), b=countByWhite(g);
  if (a!==c.expected || b!==a || g.targets.length!==c.targetCount || g.prioritySites!==c.siteCount) {
    throw new Error("Certificate count mismatch");
  }
  const denominator=4n**BigInt(g.targets.length)*choose(g.prioritySites,g.targets.length);
  console.log({holes:c.holes,whiteHole:c.whiteHole,assignments:a,denominator:String(denominator)});
}
