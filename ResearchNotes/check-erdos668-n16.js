const G6="O@iib@\x60cC_iOAsAi_ioHZ";
const dec=s=>{let n=s.charCodeAt(0)-63,A=Array.from({length:n},()=>Array(n).fill(false)),p=0;for(let j=1;j<n;j++)for(let i=0;i<j;i++,p++)A[i][j]=A[j][i]=!!(((s.charCodeAt(1+(p/6|0))-63)>>(5-p%6))&1);return A}
const graph=dec(G6); const diamond=(a,b)=>a!==b&&!(a>=2&&b>=2);
const grid=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>((i>>2)===(j>>2)&&diamond(i%4,j%4))||((i%4)===(j%4)&&diamond(i>>2,j>>2))||(Math.min(i,j)===10&&Math.max(i,j)===15)));
const deg=A=>A.map(row=>row.filter(x=>x).length),dg=deg(graph),dd=deg(grid),f=Array(16).fill(-1),used=new Set();
function iso(k){if(k===16)return true;
const options=i=>[...dg.keys()].filter(j=>!used.has(j)&&dg[j]===dd[i]&&f.every((v,u)=>v<0||grid[i][u]===graph[j][v]));
let i=f.findIndex(v=>v<0),op=options(i);
for(let h=i+1;h<16;h++)if(f[h]<0){let o=options(h);if(o.length<op.length){i=h;op=o}}
for(let j of op){f[i]=j;used.add(j);if(iso(k+1))return true;f[i]=-1;used.delete(j)}
return false
}
if(!iso(0))throw Error("not isomorphic");
if(f.some((v,i)=>f.some((u,j)=>grid[i][j]!==graph[v][u])))throw Error("wrong isomorphism");
const A=[[0,0],[2,0],[1,1],[1,-1]],pts=f.map((_,k)=>{let [a,b]=A[k>>2],[c,d]=A[k%4];return [6*a-5*c,6*b-5*d,c,-d]});
let pairs=0,units=0;
for(let j=1;j<16;j++)for(let i=0;i<j;i++){
 let [p,q,r,s]=pts[i].map((a,k)=>a-pts[j][k]);
 const X=p*p+3*q*q+11*r*r+33*s*s,Y=2*(p*s+q*r);
 if(X===0&&Y===0)throw Error("collision");
 const unit=X===144&&Y===0;
 if(unit!==grid[i][j])throw Error("edge mismatch "+i+" "+j);
 pairs++;units+=unit
}
console.log({rowMajorToTable:f,pairs,units});
