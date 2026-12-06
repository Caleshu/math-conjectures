const B=5, cells=9;
const counts=new Map(),orders=new Map(),clocks=new Map();
function permute(a,remaining) {
  if(a.length===B){
    const sorted=a.slice().sort((x,y)=>x-y);
    const clock=sorted.join(",");
    const rank=a.map(x=>sorted.indexOf(x)).join(",");
    const joint=clock+"|"+rank;
    counts.set(joint,(counts.get(joint)??0)+1);
    orders.set(rank,(orders.get(rank)??0)+1);
    clocks.set(clock,(clocks.get(clock)??0)+1);
    return;
  }
  for(const i of remaining)permute([...a,i],remaining.filter(j=>i!==j));
}
permute([],Array.from({length:cells},(_,i)=>i));
const n=[...counts.values()].reduce((a,b)=>a+b,0);
for(const [pair,joint] of counts){
  const [clock,order]=pair.split("|");
  if(joint*n!==clocks.get(clock)*orders.get(order))throw Error("ranks and clock not independent");
}
if(n!==15120||clocks.size!==126||orders.size!==120)throw Error("incorrect enumeration size");
if(counts.size!==clocks.size*orders.size)throw Error("missing joint pairs");
const dirs=[[1,0],[0,1],[-1,0],[0,-1]];
function ordersOf(a) {
  if(!a.length)return [[]];
  return a.flatMap((x,i)=>ordersOf(a.filter((_,j)=>j!==i)).map(o=>[x,...o]));
}
const projected=new Map();
for(const preference of ordersOf(dirs)) {
  // In the published shield, force A before B. A's west and east are the
  // two available choices. B can use only its west choice afterward.
  const first=preference.find(([x])=>x!==0);
  const pattern=first[0]===-1?"two west":"one east";
  projected.set(pattern,(projected.get(pattern)??0)+1);
}
if(projected.get("two west")!==12||projected.get("one east")!==12)throw Error("fixed-order shield");
console.log({assignments:n,clocks:clocks.size,orders:orders.size,fixedOrderShield:[...projected]});
