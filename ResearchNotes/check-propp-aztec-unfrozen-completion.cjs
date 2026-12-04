'use strict';

function runChecks() {
  function diamond(n) {
    const coordinates = [];
    const index = new Map();
    for (let y = -n; y < n; y++) {
      for (let x = -n; x < n; x++) {
        if (Math.abs(2*x+1) + Math.abs(2*y+1) > 2*n) continue;
        index.set(x+","+y,coordinates.length);
        coordinates.push([x,y]);
      }
    }
    const black = [];
    const adjacent = Array.from({length:coordinates.length},()=>[]);
    const reference = new Int32Array(coordinates.length);
    const kind = new Uint8Array(coordinates.length);
    for (let i = 0; i < coordinates.length; i++) {
      const [x,y] = coordinates[i];
      if ((x+y)%2 === 0) black.push(i);
      for (const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]) {
        const next = index.get((x+dx)+","+(y+dy));
        if(next!==undefined)adjacent[i].push(next);
      }
      const level = (Math.abs(2*x+1) + Math.abs(2*y+1)) / 2;
      const rim = Math.floor((n-level)/2);
      const order = n-2*rim;
      kind[i] = rim%2;
      if (kind[i]===0) {
        const half = order-Math.floor(Math.abs(y+0.5));
        const dx = (x+half)%2===0 ? 1 : -1;
        reference[i] = index.get((x+dx)+","+y) ?? -1;
      } else {
        const half = order-Math.floor(Math.abs(x+0.5));
        const dy = (y+half)%2===0 ? 1 : -1;
        reference[i] = index.get(x+","+(y+dy)) ?? -1;
      }
    }
    for(let i=0;i<coordinates.length;i++){
      const j=reference[i];
      if(!adjacent[i].includes(j)||reference[j]!==i||kind[i]!==kind[j])
        throw Error("bad reference pair");
    }
    return {coordinates,black,adjacent,reference,kind};
  }

  function complete(initial, data) {
    const {black,reference,adjacent,coordinates}=data;
    const output=initial.slice();
    let paths=0;
    for (const root of black) {
      if (initial[root]!==-1) continue;
      let source=root;
      let steps=0;
      while (source!==-1) {
        const target=reference[source];
        const next=initial[target];
        output[source]=target;
        output[target]=source;
        source=next;
        if(++steps>black.length)throw Error("augmenting path did not terminate");
      }
      paths++;
    }
    let uncovered=0;
    for (let i=0;i<coordinates.length;i++) {
      if(!adjacent[i].includes(output[i])||output[output[i]]!==i)throw Error("not perfect");
      if (initial[i]===-1 || initial[reference[i]]===-1 || initial[i]===reference[i]) {
        if(output[i]!==reference[i])throw Error("forced edge not retained");
      }
    }
    for(const i of black)uncovered+=Number(initial[i]===-1);
    if(paths!==uncovered)throw Error("incorrect number of augmentations");
    return output;
  }

  function enumerateMaximal(n) {
    const d=diamond(n);
    const m=new Int32Array(d.coordinates.length).fill(-1);
    let count=0;
    function visit(position) {
      if (position===d.black.length) {
        if(d.black.some(b=>m[b]===-1&&d.adjacent[b].some(w=>m[w]===-1)))return;
        complete(m,d);
        count++;
        return;
      }
      const b=d.black[position];
      visit(position+1);
      for(const w of d.adjacent[b]){
        if(m[w]!==-1)continue;
        m[b]=w;m[w]=b;
        visit(position+1);
        m[b]=-1;m[w]=-1;
      }
    }
    visit(0);
    return count;
  }
  function verifyRowBalance(data) {
    const rows = new Map();
    for (const i of data.black) {
      const [x,y]=data.coordinates[i];
      const key=y+","+(x<0);
      if(!rows.has(key))rows.set(key,[]);
      rows.get(key).push(i);
    }
    for(const row of rows.values())
      for(let j=1;j<row.length;j++)
        if(data.kind[row[j]]===data.kind[row[j-1]])throw Error("row is not alternating");
  }
  const exact = [1,2,3].map(enumerateMaximal);
  let references=0, randomCases=0;
  let seed=0xb3ab6a99;
  function draw(bound) {
    seed=(Math.imul(seed,1664525)+1013904223)>>>0;
    return Math.floor(seed*bound/2**32);
  }
  for(let n=1;n<=64;n++){
    const data=diamond(n);
    verifyRowBalance(data);
    references+=data.black.length;
    for(let trial=0;trial<16;trial++){
      const pending=data.black.slice();
      const m=new Int32Array(data.coordinates.length).fill(-1);
      for(let k=pending.length-1;k>=0;k--){
        const chosen=draw(k+1), b=pending[chosen];
        pending[chosen]=pending[k];
        const options=data.adjacent[b].filter(w=>m[w]===-1);
        if(options.length){
          const w=options[draw(options.length)];m[b]=w;m[w]=b;
        }
      }
      complete(m,data);
      randomCases++;
    }
  }
  return {exact,references,randomCases};
}

const result = runChecks();
if (result.exact.join(",") !== "2,50,8214" || result.references !== 91520 || result.randomCases !== 1024) {
  throw Error("unexpected exhaustive or reproducible check count");
}
console.log(JSON.stringify(result));
