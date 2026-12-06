function experiment(side, seed) {
  const indexMask=side-1, strideBits=Math.log2(side), sites=side*side, blackCount=sites/2;
  let state=seed|0;
  function randomIndex(n) {
    state ^= state<<13;
    state ^= state>>>17;
    state ^= state<<5;
    return Math.floor((state>>>0)*2**-32*n);
  }
  const black=[], white=[];
  for(let y=0;y<side;y++) for(let x=0;x<side;x++) ((x+y)&1?white:black).push(y*side+x);
  const occupied=new Uint8Array(sites), matched=new Uint8Array(sites);
  const mates=new Int32Array(sites).fill(-1);
  const distance=new Int16Array(sites).fill(-1), queue=new Int32Array(sites);
  const nearest=new Int32Array(4), choices=new Int32Array(4);
  function adjacent(v) {
    const x=v&indexMask, y=v>>strideBits;
    nearest[0]=y*side+((x+1)&indexMask);
    nearest[1]=y*side+((x-1)&indexMask);
    nearest[2]=((y+1)&indexMask)*side+x;
    nearest[3]=((y-1)&indexMask)*side+x;
  }
  for(let i=black.length-1;i>=0;i--) {
    const j=randomIndex(i+1), b=black[j];
    black[j]=black[i];
    black[i]=b;
    adjacent(b);
    let count=0;
    for(const w of nearest) if(!occupied[w]) choices[count++]=w;
    if(count) {
      const w=choices[randomIndex(count)];
      occupied[w]=1;
      matched[b]=1;
      mates[b]=w;
      mates[w]=b;
    }
  }
  let head=0, tail=0;
  for(const w of white) if(!occupied[w]) {
    distance[w]=0;
    queue[tail++]=w;
  }
  while(head<tail) {
    const v=queue[head++];
    adjacent(v);
    for(const w of nearest) if(distance[w]<0) {
      distance[w]=distance[v]+1;
      queue[tail++]=w;
    }
  }
  const holes=black.filter(b=>!matched[b]);
  let sum=0, far=0, collisions=0;
  const claimed=new Uint16Array(sites), distanceRings=[];
  function ring(d) {
    if(distanceRings[d]) return distanceRings[d];
    const offsets=[];
    for(let dx=-d;dx<=d;dx++) {
      const dy=d-Math.abs(dx);
      offsets.push([dx,dy]);
      if(dy) offsets.push([dx,-dy]);
    }
    return distanceRings[d]=offsets;
  }
  const adjacency=holes.map(b=>{
    sum+=distance[b];
    if(distance[b]>=5) far++;
    const x=b&indexMask, y=b>>strideBits, rings=[];
    for(let d=distance[b];d<=distance[b]+4;d+=2) {
      const row=[];
      if(d>=side/2) throw new Error('Wrapped ring exceeds this checker configuration');
      for(const [dx,dy] of ring(d)) {
        const w=((y+dy)&indexMask)*side+((x+dx)&indexMask);
        if(!occupied[w]) row.push(w);
      }
      rings.push(row);
    }
    if(rings[0].length===1 && claimed[rings[0][0]]++) collisions++;
    return rings;
  });
  function deficit(tier, graph=adjacency) {
    const partner=new Int32Array(sites).fill(-1), visited=new Int32Array(sites);
    let stamp=0, cardinality=0;
    function augment(b) {
      for(let k=0;k<=tier;k++) for(const w of graph[b][k]) {
        if(visited[w]===stamp) continue;
        visited[w]=stamp;
        if(partner[w]===-1 || augment(partner[w])) {
          partner[w]=b;
          return true;
        }
      }
      return false;
    }
    for(let i=0;i<holes.length;i++) {
      stamp++;
      cardinality+=Number(augment(i));
    }
    return (holes.length-cardinality)/blackCount;
  }
  // For the alternating graph, a white site has one outgoing edge to its owner.
  // Black sites use only edges outside the greedy matching.
  const altVisited=new Int32Array(sites), holeVisited=new Int32Array(sites);
  const altDistance=new Int32Array(sites);
  let altStamp=0, altSum=0;
  const alternating=holes.map(root=>{
    altStamp++;
    let head=0, tail=1, shortest=-1;
    queue[0]=root;
    altVisited[root]=altStamp;
    altDistance[root]=0;
    const rings=[[],[],[]];
    while(head<tail) {
      const b=queue[head++], length=altDistance[b]+1;
      if(shortest>=0 && length>shortest+4) break;
      adjacent(b);
      for(const w of nearest) {
        if(mates[b]===w) continue;
        const owner=mates[w];
        if(owner<0) {
          if(holeVisited[w]===altStamp) continue;
          holeVisited[w]=altStamp;
          if(shortest<0) shortest=length;
          rings[(length-shortest)/2].push(w);
        } else if(altVisited[owner]!==altStamp) {
          altVisited[owner]=altStamp;
          altDistance[owner]=length+1;
          queue[tail++]=owner;
        }
      }
    }
    if (shortest<0) throw new Error('A black hole has no alternating path');
    altSum+=shortest;
    return rings;
  });
  return [1-holes.length/blackCount,sum/blackCount,far/blackCount,collisions/blackCount,
    ...[0,1,2].map(tier=>deficit(tier)),altSum/blackCount,
    ...[0,1,2].map(tier=>deficit(tier,alternating))];
}
const trials=48, means=Array(11).fill(0);
for(let i=0;i<trials;i++) {
  const result=experiment(256,(i+1)*0x6d2b79f5);
  for(let j=0;j<means.length;j++) means[j]+=result[j]/trials;
}
console.log({coverage:means[0],nearestSum:means[1],distanceFive:means[2],
  uniqueCollisions:means[3],deficits:means.slice(4,7),
  threeTierCost:means[1]+2*(means[4]+means[5]+means[6]),
  alternatingSum:means[7],alternatingDeficits:means.slice(8),
  alternatingThreeTierCost:means[7]+2*(means[8]+means[9]+means[10])});
