// Exact verification for the AG(3,5) direction threshold. Run with Node.js.
// Bits 0..30 encode normalized projective directions; graph bits use BigInt.
// Enumerate minimal transversals, reduce by projective orbits,
// and solve the resulting allowed-difference graphs by exact clique search.

const P=[0,1,2,3,4], F=P.flatMap(x=>P.flatMap(y=>P.map(z=>[x,y,z]))), z=x=>(x%5+5)%5, inv=[0,1,3,2,4];
const dirs=F.filter(v=>v.find(Boolean)===1), key=([a,b,c])=>a*25+b*5+c, ix=new Map(dirs.map((v,i)=>[key(v),i]));
const did=v=>{let d=inv[v.find(Boolean)];return ix.get(key(v.map(x=>z(x*d))))}, bit=i=>1<<i, all=(2**31)-1;
const li=dirs.map(w=>dirs.reduce((bits,v,j)=>v.reduce((s,a,k)=>s+a*w[k],0)%5===0?bits|bit(j):bits,0)), through=li;
const gen=dirs.map(([x,y,z])=>[[y,x,z],[y,z,x],[(2*x)%5,y,z],[(x+y)%5,y,z]].map(did));
let visited=new Set(), reps=[], leaves=0,nodes=0;
function one(B){leaves++;if(visited.has(B))return;
 const queue=[B];visited.add(B);
 for(let k=0;k<queue.length;k++){const b=queue[k];const g=[0,0,0,0]; for(let s=b;s;s&=s-1){let i=31-Math.clz32(s&-s);for(let t=0;t<4;t++)g[t]|=bit(gen[i][t]);}
 for(const c of g)if(!visited.has(c)){visited.add(c);queue.push(c);}}
 reps.push({mask:B, size:B.toString(2).replaceAll("0","").length,orbit:queue.length});
}
function dfs(B,U,forbid){
 nodes++;
 // A redundant selected point can never become nonredundant.
 let unique=0;for(const L of li){let s=L&B;if(s&&!(s&(s-1)))unique|=s;}
 if(unique!==B)return;
 if(!U){one(B);return}
 let best=0,size=7;
 for(let w=U;w;w&=w-1){let L=li[31-Math.clz32(w&-w)]&~forbid;let n=0;for(let r=L;r;r&=r-1)n++;if(n<size){size=n;best=L;if(!n)return}}
 for(let s=best;s;s&=s-1){let b=s&-s,i=31-Math.clz32(b);dfs(B|b,U&~through[i],forbid);forbid|=b;}
}
dfs(0,all,0);
if(leaves!==visited.size)throw Error('orbital coverage mismatch');

const pp=F.map((_,i)=>1n<<BigInt(i)), pi=new Map(pp.map((q,i)=>[q,i]));let maximum=0;
function solve(B){
 let G=F.map((u,i)=>F.reduce((s,v,j)=> i!==j&&!(B&bit(did(u.map((x,k)=>z(x-v[k]))))) ? s|pp[j] : s,0n));
 let chosen=[0],best=[0],visited=0;
 function color(ps){
   let order=[],bounds=[],c=0;
   while(ps){let avail=ps;c++;while(avail){let b=avail&-avail, j=pi.get(b); order.push(j);bounds.push(c);ps^=b;avail&=~b&~G[j];}}
   return [order,bounds];
 }
 function expand(ps){
   visited++;
   if(chosen.length>best.length) best=[...chosen];
   if(!ps)return;
   const [order,bounds]=color(ps);
   for(let k=order.length-1;k>=0;k--){if(chosen.length+bounds[k]<=best.length)return;
   let j=order[k];chosen.push(j);expand(ps&G[j]);chosen.pop();ps^=pp[j];}
 }
 expand(G[0]);
 for(let i=0;i<best.length;i++)for(let j=0;j<i;j++)if(!(G[best[i]]&pp[best[j]]))throw Error('bad witness');
 const determined=best.reduce((d,i)=>best.reduce((d,j)=>i===j?d:d|bit(did(F[i].map((x,k)=>z(x-F[j][k])))),d),0);
 if(li.some(L=>(determined&L)===L))throw Error('determined line');
 maximum=Math.max(maximum,best.length);
 return {opt:best.length,nodes:visited,witness:best.map(i=>F[i].join(''))};
}
const results=reps.map(r=>({...r,...solve(r.mask)}));

if(leaves!==506106||reps.length!==9||maximum!==11)throw Error('Unexpected total');
console.log(JSON.stringify({maximum,leaves,nodes,results},null,2));
