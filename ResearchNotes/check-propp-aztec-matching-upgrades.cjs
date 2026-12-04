'use strict';

function replayUniformShortestRule() {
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
  function initialMass(neighbors) {
    const n=neighbors.length, matching=Array(n).fill(-1),mass=new Map();
    function visit(remaining, occupied, weight) {
      if (!remaining) {
        const key=matching.join(",");
        mass.set(key,(mass.get(key)??0n)+weight);
        return;
      }
      for(let i=0;i<n;i++)if(remaining & (1<<i)){
        const available=neighbors[i].filter(j=>(occupied&(1<<j))===0);
        const next=remaining^(1<<i);
        if(available.length===0)visit(next,occupied,weight*12n);
        else {
          const w=weight*BigInt(12/available.length);
          for(const j of available){
            matching[i]=j;
            visit(next,occupied|(1<<j),w);
          }
          matching[i]=-1;
        }
      }
    }
    visit((1<<n)-1,0,1n);
    let denominator=1n;
    for(let i=1;i<=n;i++)denominator*=12n*BigInt(i);
    if([...mass.values()].reduce((a,b)=>a+b,0n)!==denominator)throw Error("mass is not one");
    return {mass,denominator};
  }
  function shortestUpgrades(neighbors,m, allLengths = false) {
    const all = [];
    const targetToSource=Array(m.length).fill(-1);
    for(let i=0;i<m.length;i++)if(m[i]>=0)targetToSource[m[i]]=i;
    let layer=m.flatMap((j,i)=>j===-1?[[[i],[]]]:[]);
    while(layer.length){
      const winners=[],next=[];
      for(const [black,white] of layer){
        const i=black.at(-1);
        for(const j of neighbors[i]){
          if(m[i]===j)continue;
          const k=targetToSource[j];
          if(k<0){
            const result=m.slice();
            const targets=[...white,j];
            for(let index=0;index<black.length;index++)result[black[index]]=targets[index];
            winners.push(result);
          } else if(!black.includes(k)){
            next.push([[...black,k],[...white,j]]);
          }
        }
      }
      if(winners.length && !allLengths)return winners;
      all.push(...winners);
      layer=next;
    }
    if(m.includes(-1) && !all.length)throw Error("no augmenting path");
    return all;
  }
  function gcd(a,b){return b===0n?a:gcd(b,a%b);}
  function add([a,b],[c,d]){
    const numerator=a*d+b*c, denominator=b*d, g=gcd(numerator,denominator);
    return [numerator/g,denominator/g];
  }
  function upgradeLaw(neighbors,mass,denominator){
    const law=new Map();
    function deliver(m, [a,b]){
      if(!m.includes(-1)){
        const key=m.join(",");
        law.set(key,add(law.get(key)??[0n,1n],[a,b]));
        return;
      }
      const next=shortestUpgrades(neighbors,m);
      for(const p of next)deliver(p,[a,b*BigInt(next.length)]);
    }
    for(const [key,weight] of mass)deliver(key.split(",").map(Number),[weight,denominator]);
    const total=[...law.values()].reduce(add,[0n,1n]);
    if(total[0]!==1n||total[1]!==1n)throw Error("final law is not normalized");
    return law;
  }
  const d=diamond(2);
  const start=initialMass(d.neighbors);
  const law=upgradeLaw(d.neighbors,start.mass,start.denominator);
  const witness=[...start.mass].map(([key,weight])=>({key,weight,m:key.split(",").map(Number)}))
   .find(x=>x.m.filter(j=>j===-1).length===1 && shortestUpgrades(d.neighbors,x.m).length>1);
  const direct = [false, true].map(allLengths => {
    const memo = new Map();
    function finish(m) {
      const key = m.join(",");
      if (!m.includes(-1)) return [key];
      if (!memo.has(key)) memo.set(key, [...new Set(shortestUpgrades(d.neighbors,m,allLengths).flatMap(finish))].sort());
      return memo.get(key);
    }
    return new Map([...start.mass].map(([key,w]) => [key, [String(w), finish(key.split(",").map(Number)).join(";")]]));
  });
  return {direct,d,startCount:start.mass.size,denominator:String(start.denominator),counts:[...law].map(([key,value])=>[key,value.map(String).join("/")]),witness:{...witness,weight:String(witness.weight),outputs:shortestUpgrades(d.neighbors,witness.m)}};
}

function replayReachability(direct) {
  const adjacency=[[0,2],[0,1,2,3],[2,4],[1,3],[2,3,4,5],[3,5]];
  const unset=-2;
  const root=Array(6).fill(unset);
  let masses=new Map([[root.join(","),1n]]);
  for(let stage=0;stage<6;stage++){
    const next=new Map();
    for(const [key,weight] of masses){
      const m=key.split(",").map(Number);
      for(let b=0;b<6;b++)if(m[b]===unset){
        const choices=adjacency[b].filter(w=>!m.includes(w));
        if(choices.length===0)choices.push(-1);
        for(const w of choices){
          m[b]=w;const k=m.join(",");
          next.set(k,(next.get(k)??0n)+weight*BigInt(12/choices.length));
        }
        m[b]=unset;
      }
    }
    masses=next;
  }
  const layers=Array.from({length:7},()=>[]);
  function enumerate(m,n,used){
    if(m.length===6){layers[n].push(m);return;}
    for(const w of [-1,...adjacency[m.length]]){
      if(w>=0&&(used & (1<<w)))continue;
      enumerate([...m,w],n+Number(w>=0),w>=0?used|(1<<w):used);
    }
  }
  enumerate([],0,0);
  function pathLength(m,n){
    const neighbors=Array.from({length:12},()=>[]);
    let length=0;
    function edge(b,w){neighbors[b].push(w+6);neighbors[w+6].push(b);length++;}
    for(let b=0;b<6;b++)if(m[b]!==n[b]){
      if(m[b]>=0)edge(b,m[b]);
      if(n[b]>=0)edge(b,n[b]);
    }
    const start=neighbors.findIndex(N=>N.length===1);
    if(start<0)return Infinity;
    const seen=new Set([start]), queue=[start];
    for(const v of queue)for(const w of neighbors[v])if(!seen.has(w)){seen.add(w);queue.push(w);}
    return seen.size===length+1?length:Infinity;
  }
  const final=layers[6].map(m=>m.join(","));
  function reach(m,useShortest,cache){
    const key=m.join(",");
    if(cache.has(key))return cache.get(key);
    const k=m.filter(w=>w>=0).length;
    if(k===6)return 1<<final.indexOf(key);
    const options=layers[k+1].map(n=>({n,length:pathLength(m,n)})).filter(x=>Number.isFinite(x.length));
    if(!options.length)throw Error("no next path");
    const shortest=Math.min(...options.map(x=>x.length));
    const bits=options.filter(x=>!useShortest||x.length===shortest).reduce((a,x)=>a|reach(x.n,useShortest,cache),0);
    cache.set(key,bits);return bits;
  }
  function hall(useShortest){
    const full=2**final.length-1, cache=new Map();
    const e=[...masses].map(([key,w])=>[reach(key.split(",").map(Number),useShortest,cache),w]);
    const other = direct[useShortest ? 0 : 1];
    if (other.size !== masses.size) throw Error("independent initial counts differ");
    for (const [key,w] of masses) {
      const mask = reach(key.split(",").map(Number),useShortest,cache);
      const actual = final.filter((_,i)=>mask&(1<<i)).sort().join(";");
      const oracle = other.get(key);
      if (!oracle || oracle[0] !== String(w) || oracle[1] !== actual)
        throw Error("independent mass/reachability mismatch at " + key);
    }
    const total=e.reduce((a,[,w])=>a+w,0n);
    let maximum=0n,witness=0;
    for(let s=0;s<=full;s++){
      const count=s.toString(2).replaceAll("0","").length;
      const demand=BigInt(count)*total/BigInt(final.length);
      const forced=e.reduce((a,[f,w])=>a+((f & ~s)===0?w:0n),0n);
      if(forced-demand>maximum){maximum=forced-demand;witness=s;}
    }
    return {maximum:String(maximum),targets:final.filter((_,i)=>witness&(1<<i)),total:String(total),histories:masses.size};
  }
  return {exactShortest:hall(true),allPaths:hall(false),perfectCount:final.length};
}

function replayLocalForcing() {
  function forcingCheck(radius) {
    const norm=([x,y])=>Math.abs(x)+Math.abs(y);
    const key=(v)=>v.join(",");
    const white=[];
    for(let x=-radius;x<=radius;x++)for(let y=-(radius-Math.abs(x));y<=radius-Math.abs(x);y++)
      if((x+y)%2!==0)white.push([x,y]);
    const owner=new Map();
    for(const w of white){
      const [x,y]=w;
      const b=(y===0&&x>0)?[x+1,y]:[x+(x%2===0?1:-1),y];
      if(norm(b)>radius+1||(b[0]+b[1])%2!==0||norm(b)===0||owner.has(key(b)))
        throw Error("invalid forcing matching");
      owner.set(key(b),key(w));
    }
    const bRadius=radius+1;
    const black=[];
    for(let x=-bRadius;x<=bRadius;x++)for(let y=-(bRadius-Math.abs(x));y<=bRadius-Math.abs(x);y++)
      if((x+y)%2===0)black.push([x,y]);
    if(black.length>(radius+2)**2||white.length>(radius+1)**2)throw Error("ball bound");
    black.sort((a,b)=>Number(owner.has(key(b)))-Number(owner.has(key(a))));
    const taken=new Set();
    for(const b of black) {
      const [x,y]=b;
      const available=[[x-1,y],[x+1,y],[x,y-1],[x,y+1]].map(key).filter(k=>!taken.has(k));
      const wanted=owner.get(key(b));
      if(wanted&&!available.includes(wanted))throw Error("forced white already occupied");
      if(norm(b)===0&&available.length!==0)throw Error("origin matched");
      if(wanted||available.length)taken.add(wanted??available[0]);
    }
    for(const w of white)if(!taken.has(key(w)))throw Error("protected site unmatched");
    return white.length;
  }
  let covered=0;
  for(let radius=1;radius<=80;radius++)covered+=forcingCheck(radius);
  return {radii:80,covered};
}

const law = replayUniformShortestRule();
const reachability = replayReachability(law.direct);
delete law.direct;
const forcing = replayLocalForcing();
const probabilities = Object.groupBy(law.counts, ([, probability]) => probability);
if (law.startCount !== 50 || law.denominator !== "2149908480" ||
    probabilities["1081/13824"]?.length !== 2 ||
    probabilities["65/512"]?.length !== 4 ||
    probabilities["2321/13824"]?.length !== 2 ||
    reachability.perfectCount !== 8 ||
    reachability.exactShortest.maximum !== "124830720" ||
    reachability.allPaths.maximum !== "0" ||
    forcing.covered !== 177120) {
  throw Error("The exact law, transport condition, or local construction failed to replay.");
}
console.log(JSON.stringify({ law, reachability, forcing }, null, 2));
