'use strict';
function squareTilings(k) {
  const full=(1n<<BigInt(k*k))-1n, memo=new Map();
  const bit=i=>1n<<BigInt(i);
  function count(used) {
    if(used===full)return 1n;
    if(memo.has(used))return memo.get(used);
    let i=0;
    while(used&bit(i))i++;
    let total=0n;
    for(const j of [i%k===k-1?-1:i+1,i+k<k*k?i+k:-1])
      if(j>=0 && !(used&bit(j)))total+=count(used|bit(i)|bit(j));
    memo.set(used,total);
    return total;
  }
  return String(count(0n));
}
const counts=[2,4,6,8].map(squareTilings);
if(counts.join()!=="2,36,6728,12988816")throw Error("wrong square tilings");
let targets=0, blocks=0;
const norm=(x,y)=>Math.abs(x)+Math.abs(y);
const key=(x,y)=>x+","+y;
for(let L=4;L<=90;L++){
  const targetsToOwner=new Map(), owners=new Set();
  for(let x=-L;x<=L;x++) for(let y=-(L-Math.abs(x));y<=L-Math.abs(x);y++){
    if((x+y)%2===0)continue;
    const z=(y===0&&x>0)?x+1:x+(x%2===0?1:-1);
    if(norm(z,y)>L+1 || norm(z,y)===0 || (z+y)%2!==0 || owners.has(key(z,y)))throw Error("invalid target ownership");
    targetsToOwner.set(key(x,y),z);
    owners.add(key(z,y));
    targets++;
  }
  for(let x=4*Math.floor(-L/4);x<=L;x+=4)for(let y=4*Math.floor(-L/4);y<=L;y+=4){
    if(y<=0 && y+3>=0)continue;
    if([x,x+3].some(a=>[y,y+3].some(b=>norm(a,b)>L)))continue;
    for(let u=x;u<x+4;u++)for(let v=y;v<y+4;v++){
      if((u+v)%2===0)continue;
      const z=targetsToOwner.get(key(u,v));
      if(z===undefined || z<x || z>=x+4)throw Error("owner outside replacement block");
    }
    blocks++;
  }
}
if(targets!==251136 || blocks!==26488)throw Error("unexpected geometry totals");
console.log(JSON.stringify({counts,targets,blocks}));
