function check(n) {
 const seg=[],idx=new Map();for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){idx.set(i+','+j,seg.length);seg.push([i,j]);}
 const N=seg.length, bit=i=>1n<<BigInt(i), x=idx.get('0,'+Math.floor(n/2));
 const disjoint=(i,j)=>{const [a,b]=seg[i],[c,d]=seg[j];return a!==c&&a!==d&&b!==c&&b!==d&&((a<c&&c<b)===(a<d&&d<b));};
 const adj=seg.map((_,i)=>seg.map((__,j)=>disjoint(i,j))), constraints=[];
 for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(!adj[a][b]&&a!==x&&b!==x&&!(adj[a][x]&&adj[b][x])){
  const C=[];for(let h=0;h<N;h++)if(h!==x&&(h===a||h===b||adj[a][h]&&adj[b][h]))C.push(h);
  constraints.push(C);
 }
 constraints.sort((a,b)=>a.length-b.length);
 const covering=seg.map((_,h)=>constraints.reduce((m,C,i)=>C.includes(h)?m|bit(i):m,0n));
 const possible=bit(constraints.length)-1n, seen=new Set();let calls=0;
 function dfs(mask,chosen){
  calls++;if(mask===possible)return chosen;
  if(chosen.length===4)return null;
  let key=chosen.reduce((m,i)=>m|bit(i),0n);if(seen.has(key))return null;seen.add(key);
  let i=0;while(mask&bit(i))i++;
  for(const h of constraints[i]){const ans=dfs(mask|covering[h],[...chosen,h]);if(ans)return ans;}
  return null;
 }
 const sol=dfs(0n,[]);
 return {n,central:seg[x],constraints:constraints.length,calls,witness:sol?[seg[x],...sol.map(i=>seg[i])]:null};
}
for(const n of [12,13,14,15,16,17,18])console.log(JSON.stringify(check(n)));
