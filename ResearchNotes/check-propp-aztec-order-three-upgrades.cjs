'use strict';

const dirs = [[1,0],[-1,0],[0,1],[0,-1]];
  function diamond(n) {
    const black=[],white=[];
    for(let y=-n;y<n;y++)for(let x=-n;x<n;x++){
      if(Math.abs(2*x+1)+Math.abs(2*y+1)>2*n)continue;
      ((x+y)%2===0?black:white).push([x,y]);
    }
    const neighbors=black.map(([x,y])=>dirs.map(([dx,dy])=>white.findIndex(([u,v])=>u===x+dx&&v===y+dy)).filter(j=>j>=0));
    return {black,white,neighbors};
  }

function enumerateMaximal(order) {
  const g=diamond(order);
  const sizeOfSide=g.black.length;
  const total=Array(sizeOfSide+1).fill(0), maximal=Array(sizeOfSide+1).fill(0), states=[];
  const pairs=Array(sizeOfSide).fill(-1);
  const masks=g.neighbors.map(ns=>ns.reduce((a,w)=>a|(1<<w),0));
  function visit(b,used,size){
   if(b===sizeOfSide){total[size]++;if(pairs.every((w,i)=>w>=0||!(masks[i]&~used))){maximal[size]++;states.push(pairs.slice());}return;}
   visit(b+1,used,size);
   for(const w of g.neighbors[b])if(!(used&(1<<w))){pairs[b]=w;visit(b+1,used|(1<<w),size+1);pairs[b]=-1;}
  }
  visit(0,0,0);return {g,total,maximal,states};
}

function exactGreedyMass(neighbors, states) {
  const n=neighbors.length, span=1<<n, full=span-1, BASE=2**32;
  const pop=new Uint8Array(span);
  for(let i=1;i<span;i++)pop[i]=pop[i>>1]+(i&1);
  const lo = new Uint32Array(span), hi = new Float64Array(span);
  const count=new Int32Array(n), owners=new Int32Array(n), assigned=new Int32Array(n);
  const weight=[];
  for(const m of states){
    assigned.fill(-1);
    for(let b=0;b<n;b++)if(m[b]>=0)assigned[m[b]]=b;
    for(let b=0;b<n;b++){
      count[b]=neighbors[b].length;
      let mask=0;
      for(const w of neighbors[b])if(assigned[w]>=0)mask|=1<<assigned[w];
      owners[b]=mask;
    }
    lo.fill(0);hi.fill(0);lo[0]=1;
    for(let s=0;s<full;s++){
      if(lo[s]===0 && hi[s]===0)continue;
      let remaining=full^s;
      while(remaining){
        const bit=remaining&-remaining;
        remaining^=bit;
        const b=31-Math.clz32(bit);
        const degree=count[b]-pop[owners[b]&s];
        if(m[b]<0&&degree>0)continue;
        const factor=degree===0?12:12/degree;
        const target=s|bit;
        const sum=lo[target]+factor*lo[s];
        lo[target]=sum>>>0;
        hi[target]+=factor*hi[s]+Math.floor(sum/BASE);
        if(!Number.isSafeInteger(hi[target]))throw Error("integer precision");
      }
    }
    const value=(BigInt(hi[full])<<32n)+BigInt(lo[full]);
    if(value===0n)throw Error("unreachable maximal state");
    weight.push(value.toString());
  }
  const total=weight.reduce((a,b)=>a+BigInt(b),0n);
  let denominator=1n;
  for(let i=1;i<=n;i++)denominator*=12n*BigInt(i);
  if(denominator!==total)throw Error("wrong total");
  return {weight,denominator:String(denominator)};
}

function completionMasks(neighbors, initial, shortest) {
  const n=neighbors.length, memo=new Map(), perfect=initial.filter(m=>m.every(w=>w>=0));
  const id=new Map(perfect.map((p,i)=>[p.join(","),1n<<BigInt(i)]));
  function reach(m){
    const key=m.join(",");
    const previous=memo.get(key);
    if(previous!==undefined)return previous;
    if(id.has(key))return id.get(key);
    const matchOf=Array(n).fill(-1);
    for(let b=0;b<n;b++)if(m[b]>=0)matchOf[m[b]]=b;
    const chainB=[],chainW=[];
    let destinations=0n, length=n+1, goals=[];
    function dfs(b, maskB){
      chainB.push(b);
      const dep=chainB.length;
      for(const w of neighbors[b]){
        if(m[b]===w)continue;
        const next=matchOf[w];
        if(next<0){
          if(dep>length&&shortest)continue;
          if(dep<length&&shortest){length=dep;goals=[];}
          const upgraded=m.slice();
          for(let j=0;j<dep-1;j++)upgraded[chainB[j]]=chainW[j];
          upgraded[b]=w;
          if(shortest)goals.push(upgraded);
          else destinations|=reach(upgraded);
        }else if(!(maskB&(1<<next))&&(!shortest||dep<length)){
          chainW.push(w);dfs(next,maskB|(1<<next));chainW.pop();
        }
      }
      chainB.pop();
    }
    for(let b=0;b<n;b++)if(m[b]<0)dfs(b,1<<b);
    if(shortest)for(const upgraded of goals)destinations|=reach(upgraded);
    if(!destinations)throw Error("no completion");
    memo.set(key,destinations);
    return destinations;
  }
  const mask=initial.map(m=>String(reach(m)));
  return {mask, perfect, intermediate:memo.size};
}

function minimumDistance(masks,weight,denominator,perfectCount) {
  const D=BigInt(denominator);
  const supplies=new Map();
  for(let i=0;i<masks.length;i++){
    const mask=BigInt(masks[i]);
    supplies.set(mask,(supplies.get(mask)??0n)+BigInt(weight[i]));
  }
  const s=0, firstFinal=supplies.size+1, t=firstFinal+perfectCount;
  const graph=Array.from({length:t+1},()=>[]);
  function add(u,v,capacity){
    const f={to:v,capacity,back:graph[v].length};
    const r={to:u,capacity:0n,back:graph[u].length};
    graph[u].push(f);graph[v].push(r);
  }
  let left=1;
  for(const [mask,amount] of supplies){
    add(s,left,amount);
    for(let i=0;i<perfectCount;i++)if(mask&(1n<<BigInt(i)))add(left,firstFinal+i,D);
    left++;
  }
  if(D%BigInt(perfectCount)!==0n)throw Error("noninteger demand");
  const each=D/BigInt(perfectCount);
  for(let i=0;i<perfectCount;i++)add(firstFinal+i,t,each);
  const levels=new Int32Array(graph.length);
  function levelGraph(){
    levels.fill(-1);levels[s]=0;
    const queue=[s];
    for(const u of queue)
      for(const e of graph[u])
        if(e.capacity>0n&&levels[e.to]===-1){levels[e.to]=levels[u]+1;queue.push(e.to);}
    return levels[t]!==-1;
  }
  const edgeIndex=new Int32Array(graph.length);
  function send(u,limit){
    if(u===t)return limit;
    for(;edgeIndex[u]<graph[u].length;edgeIndex[u]++){
      const e=graph[u][edgeIndex[u]];
      if(e.capacity===0n||levels[e.to]!==levels[u]+1)continue;
      const sent=send(e.to,e.capacity<limit?e.capacity:limit);
      if(sent>0n){e.capacity-=sent;graph[e.to][e.back].capacity+=sent;return sent;}
    }
    return 0n;
  }
  let flow=0n;
  while(levelGraph()){
    edgeIndex.fill(0);
    for(let sent=send(s,D);sent>0n;sent=send(s,D))flow+=sent;
  }
  let cutMask=0n,cutCount=0;
  for(let i=0;i<perfectCount;i++)if(levels[firstFinal+i]>=0){
    cutMask|=1n<<BigInt(i);cutCount++;
  }
  let forced=0n,forcedStates=0;
  for(let i=0;i<masks.length;i++)if((BigInt(masks[i])&~cutMask)===0n){
    forced+=BigInt(weight[i]);forcedStates++;
  }
  const gap=D-flow;
  if(forced-BigInt(cutCount)*each!==gap)throw Error("cut certificate disagrees");
  function gcd(a,b){while(b!==0n){const next=a%b;a=b;b=next;}return a;}
  const d=gcd(gap,D);
  return {cutCount,cutMask:String(cutMask),forcedStates,forced:String(forced),gap:String(gap),fraction:String(gap/d)+"/"+String(D/d),decimal:Number(gap)/Number(D),flow:String(flow)};
}

function verifyBigIntWeights(neighbors, states, weights) {
  const n=neighbors.length, span=1<<n;
  const samples=new Set([0, states.length-1]);
  for(let i=0;i<states.length;i+=71)samples.add(i);
  for(let i=0;i<states.length;i++)if(states[i].every(w=>w>=0))samples.add(i);
  for(const i of samples){
    const m=states[i], dp=Array(span).fill(0n);
    dp[0]=1n;
    for(let s=0;s<span-1;s++)if(dp[s]!==0n){
      let occupied=0;
      for(let b=0;b<n;b++)if((s&(1<<b))&&m[b]>=0)occupied|=1<<m[b];
      for(let b=0;b<n;b++)if(!(s&(1<<b))){
        const neighborsFree=neighbors[b].filter(w=>!(occupied&(1<<w)));
        if(m[b]<0?neighborsFree.length===0:neighborsFree.includes(m[b])){
          const factor=neighborsFree.length ? 12/neighborsFree.length : 12;
          dp[s|(1<<b)]+=dp[s]*BigInt(factor);
        }
      }
    }
    if(dp[span-1]!==BigInt(weights[i]))throw Error("independent BigInt weight mismatch");
  }
  return samples.size;
}

function symmetricDifferenceMasks(states, perfect) {
  const n=states[0].length;
  const layers=Array.from({length:n+1},()=>[]);
  for(let i=0;i<states.length;i++)layers[states[i].filter(w=>w>=0).length].push(i);
  const nearest=Array(states.length).fill(0n),any=Array(states.length).fill(0n);
  let nextPairs=0;
  for(const i of layers[n]){
    const key=states[i].join(",");
    const j=perfect.findIndex(m=>m.join(",")===key);
    if(j<0)throw Error("missing perfect state");
    nearest[i]=any[i]=1n<<BigInt(j);
  }
  const inverse=new Int8Array(n);
  for(let size=n-1;size>=0;size--){
    for(const i of layers[size]){
      const m=states[i];
      inverse.fill(-1);
      for(let b=0;b<n;b++)if(m[b]>=0)inverse[m[b]]=b;
      let shortest=2*n+1;
      for(const j of layers[size+1]){
        const p=states[j];nextPairs++;
        let root=-1,length=0,legal=true;
        for(let b=0;b<n;b++){
          if(p[b]===m[b])continue;
          if(p[b]<0){legal=false;break;}
          if(m[b]<0){
            if(root!==-1){legal=false;break;}
            root=b;length++;
          }else length+=2;
        }
        if(!legal||root<0)continue;
        let b=root, traversed=0;
        while(traversed<length){
          b=inverse[p[b]];
          traversed++;
          if(b<0)break;
          traversed++;
        }
        if(b>=0||traversed!==length)continue;
        any[i]|=any[j];
        if(length<shortest){shortest=length;nearest[i]=0n;}
        if(length===shortest)nearest[i]|=nearest[j];
      }
      if(!nearest[i]||!any[i])throw Error("missing augmentation");
    }
  }
  return {nearest:nearest.map(String),any:any.map(String),nextPairs};
}

for (const order of [2,3]) {
  const { g, maximal, states } = enumerateMaximal(order);
  const probabilities = exactGreedyMass(g.neighbors,states);
  const checkedWeights = verifyBigIntWeights(g.neighbors,states,probabilities.weight);
  const nearest = completionMasks(g.neighbors,states,true);
  const any = completionMasks(g.neighbors,states,false);
  const independent = symmetricDifferenceMasks(states,nearest.perfect);
  if (independent.nearest.some((m,i) => m !== nearest.mask[i]) ||
      independent.any.some((m,i) => m !== any.mask[i])) {
    throw Error("independent reachability disagreement");
  }
  const perfectionCount = nearest.perfect.length;
  const minDistance = minimumDistance(nearest.mask,probabilities.weight,probabilities.denominator,perfectionCount);
  const unrestricted = minimumDistance(any.mask,probabilities.weight,probabilities.denominator,perfectionCount);
  const expected = order === 2 ? "301/5184" : "80777108330407/953527409049600";
  if (minDistance.fraction !== expected || unrestricted.fraction !== "0/1" ||
      (order === 2 ? states.length !== 50 || perfectionCount !== 8 :
                     states.length !== 8214 || perfectionCount !== 64 || independent.nextPairs !== 16345008)) {
    throw Error("unexpected exact transport result");
  }
  console.log(JSON.stringify({
    order, maximal, stateCount: states.length, perfectionCount,
    denominator: probabilities.denominator, checkedWeights, testedSuccessorPairs: independent.nextPairs,
    shortest: minDistance, unrestricted
  }));
}
