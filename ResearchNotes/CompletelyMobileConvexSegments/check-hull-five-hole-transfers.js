// Exact connectivity of five side-hole matchings avoiding reserved sides on C_17 and C_18.
function audit(n){
 const bits=Array.from({length:n},(_,i)=>1<<i);
 const blocked=bits.map((b,i)=>b|bits[(i+1)%n]|bits[(i+n-1)%n]);
 const masks=[];
 function go(i,k,m,deny){
  if(k===0){masks.push(m);return}
  for(;i<=n-k;i++)if(!(deny&bits[i]))go(i+1,k-1,m|bits[i],deny|blocked[i]);
 }
 go(0,5,0,0);
 const cases=[];
 for(const d of [0,n]){
  const avoid=d?bits[0]:0; // Zero reserved sides, or one (all sides equivalent by rotation).
  const A=masks.filter(m=>(m&avoid)===0), seen=new Set([A[0]]), Q=[A[0]];
  for(const m of Q){
   let deny=avoid;for(let i=0;i<n;i++)if(m&bits[i])deny|=blocked[i];
   for(let b=0;b<n;b++)if(!(deny&bits[b]))for(let h=0;h<n;h++)if(m&bits[h]){
     const w=m^bits[h]^bits[b];if(!seen.has(w)){seen.add(w);Q.push(w)}
   }
  }
  if(seen.size!==A.length)throw Error("disconnected "+n+" "+d);
  cases.push([d,A.length]);
 }
 return {n,cases};
}
for(const n of [17,18]) console.log(JSON.stringify(audit(n)));