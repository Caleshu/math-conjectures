function branching(n,xi,xj){
 const M=10000000, pts=[[0,M]].concat(Array.from({length:n-1},(_,i)=>[2*i+1,-M-(2*i+1)**2]).reverse());
 const seg=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)seg.push([i,j]);
 const N=seg.length,x=seg.findIndex(([i,j])=>i===xi&&j===xj);
 const orient=(a,b,c)=>{const [x,y]=pts[a],[u,v]=pts[b],[r,s]=pts[c];return Math.sign((u-x)*(s-y)-(v-y)*(r-x));};
 const adj=seg.map(([i,j])=>seg.map(([k,l])=>i!==k&&i!==l&&j!==k&&j!==l&&!(orient(i,j,k)*orient(i,j,l)<0&&orient(k,l,i)*orient(k,l,j)<0)));
 const constraints=[];
 for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(!adj[a][b]&&a!==x&&b!==x&&!(adj[a][x]&&adj[b][x])){
  const C=[];for(let h=0;h<N;h++)if(h!==x&&(h===a||h===b||adj[a][h]&&adj[b][h]))C.push(h);constraints.push(C);
 }
 constraints.sort((a,b)=>a.length-b.length);
 const bit=i=>1n<<BigInt(i),cover=Array(N).fill(0n);constraints.forEach((C,i)=>C.forEach(h=>cover[h]|=bit(i)));
 const all=bit(constraints.length)-1n,seen=new Set();let calls=0;
 function dfs(m,ch){calls++;if(m===all)return ch;if(ch.length===4)return null;const key=ch.reduce((m,h)=>m|bit(h),0n);if(seen.has(key))return null;seen.add(key);
  let i=0;while(m&bit(i))i++;for(let h of constraints[i]){const a=dfs(m|cover[h],ch.concat(h));if(a)return a;}return null;}
 let sol=dfs(0n,[]);return {n,x:seg[x],calls,witness:sol?sol.map(i=>seg[i]):null};
}
function exhaustive(n,xi,xj){
 const M=10000000, pts=[[0,M]].concat(Array.from({length:n-1},(_,i)=>[2*i+1,-M-(2*i+1)**2]).reverse());
 const seg=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)seg.push([i,j]);
 const N=seg.length,x=seg.findIndex(([i,j])=>i===xi&&j===xj);
 const orient=(a,b,c)=>{const [x,y]=pts[a],[u,v]=pts[b],[r,s]=pts[c];return Math.sign((u-x)*(s-y)-(v-y)*(r-x));};
 const adj=seg.map(([i,j])=>seg.map(([k,l])=>i!==k&&i!==l&&j!==k&&j!==l&&!(orient(i,j,k)*orient(i,j,l)<0&&orient(k,l,i)*orient(k,l,j)<0)));
 const constraints=[];
 for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(!adj[a][b]&&a!==x&&b!==x&&!(adj[a][x]&&adj[b][x])){
  const C=[];for(let h=0;h<N;h++)if(h!==x&&(h===a||h===b||adj[a][h]&&adj[b][h]))C.push(h);constraints.push(C);
 }
 constraints.sort((a,b)=>a.length-b.length);
 const bit=i=>1n<<BigInt(i),cover=Array(N).fill(0n);constraints.forEach((C,i)=>C.forEach(h=>cover[h]|=bit(i)));
 const all=bit(constraints.length)-1n;const ids=seg.map((_,i)=>i).filter(i=>i!==x);let tested=0;
 for(let a=0;a<ids.length-3;a++)for(let b=a+1;b<ids.length-2;b++){const m=cover[ids[a]]|cover[ids[b]];for(let c=b+1;c<ids.length-1;c++){const w=m|cover[ids[c]];for(let d=c+1;d<ids.length;d++){tested++;if((w|cover[ids[d]])===all)throw Error("admissible supplement");}}}
 return {n,x:seg[x],tested};
}
for(let n=11;n<=13;n++){const i=2,j=2+Math.floor(n/2);const b=branching(n,i,j);if(b.witness)throw Error("witness");console.log(JSON.stringify(b));console.log(JSON.stringify(exhaustive(n,i,j)));}
