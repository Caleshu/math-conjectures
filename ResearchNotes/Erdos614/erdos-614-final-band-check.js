// Run with Node.js. Exact integer endpoint checks for the ERSS band.
const choose2 = x => x * (x - 1) / 2;
const divCeil = (x, y) => Math.floor((x + y - 1) / y);

function samplingDegree(k, n) {
  const slots = n - k - 2;
  let numerator = 1n;
  let denominator = 1n;
  for (let d = 2; d < n; d++) {
    numerator *= BigInt(Math.max(0, slots - d + 2));
    denominator *= BigInt(n - d + 1);
    const nextNumerator = BigInt(Math.max(0, slots - d + 1));
    const nextDenominator = BigInt(n - d);
    const bad = numerator * (BigInt(d) * nextDenominator - BigInt(d - 1) * nextNumerator);
    if (BigInt(k + 2) * bad < denominator * nextDenominator) return Math.max(3, d);
  }
  throw Error("No sampling degree found");
}

const cache = new Map();
function girthBound(v, g) {
  if (v < g) return Math.max(0, v - 1);
  if (g <= 3) return choose2(v);
  const key = v + "," + g;
  if (cache.has(key)) return cache.get(key);
  const V = BigInt(v);
  const r = Math.floor(g / 2);
  const vr = V ** BigInt(r);
  const powers = Array.from({ length: r }, (_, i) => V ** BigInt(r - 1 - i));
  function allowed(e) {
    const y = BigInt(2 * e - v);
    let sum = 0n, current = 1n;
    for (const power of powers) {
      sum += current * power;
      current *= y;
    }
    return g % 2 ? vr + BigInt(2 * e) * sum <= vr * V : 2n * sum <= vr;
  }
  let low = v, high = choose2(v);
  while (low < high) {
    const mid = Math.floor((low + high + 1) / 2);
    if (allowed(mid)) low = mid;
    else high = mid - 1;
  }
  cache.set(key, low);
  return low;
}

function contractedBound(k, a, l, shortestSupportedEnd) {
  let bound = girthBound(l, shortestSupportedEnd + 1);
  for (let c = 3; c <= Math.min(a, l); c++) {
    bound = Math.max(bound, girthBound(l - c + 1, shortestSupportedEnd + 1 - c));
  }
  return bound;
}

function padding(k, d, m, missing) {
  // Some edge has at least ceil(4e/m - m) common neighbors.
  const seed = 2 + divCeil(4 * (choose2(m) - missing) - m * m, m);
  if (seed < 3) return false;
  if (seed > m - d) return true;
  return missing < Math.min((m - seed) * (seed - 1), d * (m - d - 1));
}

function smallPair(k, n, d) {
  const M = k + 1, l0 = n - M, T = choose2(M) + l0;
  for (let a = 0; a <= M; a++) {
    const m = M - a, l = l0 + a;
    const slack = a * (2 * k + 3 - 2 * d - a) / 2;
    let missing = l0 * (d - 2) - slack;
    if (missing < 0 || (m > 0 && m <= d)) continue;
    if (m === 0) {
      const q = d - 1, deficit = q * n - choose2(d) - T;
      if (deficit < 0 || (deficit < choose2(q) && n - (q - 2) >= k + 2)) continue;
      return false;
    }
    missing = Math.min(missing, contractedBound(k, a, l, a + d - 1) - slack);
    if (missing < 0) continue;
    if (!padding(k, d, m, missing)) return false;
    if (a === 1 && k + 1 - d - l + divCeil(l - 1, 2) <= 0) return false;
    if (a >= 2) {
      const u = Math.min(l, k - 1);
      const proved = contractedBound(k, a, l, k - 1) < slack
        || a * l * (l - 1) < 2 * u * slack;
      if (!proved) return false;
    }
  }
  return true;
}

function largerRow(k) {
  const d = samplingDegree(k, 2 * k);
  for (let a = 0; a <= k + 1; a++) {
    const m = k + 1 - a, l = k - 1 + a;
    const slack = a * (2 * k + 3 - 2 * d - a) / 2;
    const missing = (k - 1) * (d - 2) - slack;
    if (missing < 0) continue;
    const r = m - 1 - Math.floor(2 * missing / m);
    if (m <= d || r <= 0 || r - Math.floor(2 * missing / r) < d ||
        missing >= d * (m - d - 1)) return false;
    if (a === 1 && k + 1 - d - l + divCeil(l - 1, 2) <= 0) return false;
    if (a >= 2 && a * l * (l - 1) >= 2 * (k - 1) * slack) return false;
  }
  return true;
}


const rows=[[10,5],[11,6],[12,6],[13,7],[14,7],[16,8],[17,9],[18,9],[20,10],[22,11],[24,12],[26,13]];
const expected=[[[5,5,1],[6,4,3]],[],[[7,5,3]],[],[[6,8,10],[7,7,5],[8,6,8]],[[7,9,10],[9,7,8]],[],[[10,8,7]],[],[[10,12,16],[11,11,10],[12,10,14]],[[11,13,14],[13,11,12]],[]];

function emptyCases(n,k,q,target){
  const r=k+2, cap=v=>v<=q?choose2(v):q*v-choose2(q+1);
  const cases=[];
  for(let c=0;c<r;c++){
    if(c===1||c===2)continue;
    const l=n-c, vertices=l+(c?1:0);
    const contraction=cap(c)+girthBound(vertices,r+1-c);
    let split=cap(c)+cap(l)+(c?l:0);
    if(c===r-2){
      split=0;
      for(let h=0;h<=l;h++){
        split=Math.max(split,cap(c)+Math.min(cap(l),cap(l-h)+(l-h)*h)+h);
      }
    }
    if(Math.min(contraction,split)<target)continue;
    const deficit=split-target;
    if(c>=q+1&&l>=q+1&&deficit<choose2(q)&&2*(q+1)<=r&&n-2*(q-2)>=r)continue;
    cases.push([c,l,deficit]);
  }
  return cases;
}

const edgeCaps=[], ties=[], extra=[];
for(const [idx,[n,k]] of rows.entries()){
  const d=samplingDegree(k,n), M=k+1, target=choose2(M)+n-M;
  const q=d-1, delta=q*n-choose2(d)-target;
  const empty=delta<0||(delta<choose2(q)&&n-(q-2)>=k+2)?[]:emptyCases(n,k,q,target);
  if(JSON.stringify(empty)!==JSON.stringify(expected[idx])) {
    throw Error("Unexpected empty-core row "+[n,k]);
  }
  for(let a=0;a<=M;a++){
    const m=M-a,l=n-m,S=a*(2*k+3-2*d-a)/2;
    let p=(n-M)*(d-2)-S;
    if(p<0||m<=d)continue;
    p=Math.min(p,contractedBound(k,a,l,a+d-1)-S);
    if(p<0)continue;
    if(!padding(k,d,m,p))throw Error("Padding "+[n,k,a]);
    if(a===0)continue;
    if(a===1){
      const forest=k+2-d-l+Math.ceil((l-1)/2);
      const cycle=l===k?k+1-d-l+Math.ceil(2*(l-1)/3):Infinity;
      if(Math.min(forest,cycle)<0)throw Error("Deficit one "+[n,k]);
      if(Math.min(forest,cycle)===0)ties.push([n,k,forest,cycle]);
      continue;
    }
    const u=Math.min(l,k-1);
    if(contractedBound(k,a,l,k-1)<S||a*l*(l-1)<2*u*S)continue;
    if(a===2){
      let forest=-Infinity;
      for(let z=0;z<=l;z++){
        forest=Math.max(forest,Math.min(l-1-z,Math.floor((l-z)/2)+Math.max(0,z-1)));
      }
      if(forest>=S||d>k-2||l>k+1)throw Error("Deficit two "+[n,k,p,forest,S]);
      edgeCaps.push([n,k,forest,S]);
    }else extra.push([n,k,a,m,l,S,p]);
  }
}
if(JSON.stringify(ties)!=="[[10,5,0,0],[14,7,0,0]]"||JSON.stringify(extra)!=="[[13,7,3,5,8,9,0],[16,8,3,6,10,9,1]]"){
  throw Error("Unexpected nonempty rows "+JSON.stringify({ties,extra}));
}
for(const [v,g,bound] of [[5,5,5],[7,5,8],[7,6,7],[8,6,9]]) {
  if(girthBound(v,g)>bound)throw Error("Unexpected short-cycle bound");
}
console.log(JSON.stringify({rows:rows.map(([n,k])=>[n,k,(n-k-1)*(n+k-2)/2]),empty:expected,edgeCaps,ties,extra}));
