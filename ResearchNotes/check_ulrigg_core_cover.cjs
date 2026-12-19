
function decode(s){let n=s.charCodeAt(0)-63,E=[],k=0;for(let j=1;j<n;j++)for(let i=0;i<j;i++,k++)if(((s.charCodeAt(1+(k/6|0))-63)>>(5-k%6))&1)E.push([i,j]);return [n,E]}
function core(n,E,ei,mode){
 let [a,b]=E[ei],z=n-2,map=[],p=0,G=Array.from({length:n-1},()=>[]),eidx=G.map(()=>Array(n-1).fill(-1)),A=[],B=[],k=0;
 for(let u=0;u<n;u++)map[u]=u===a||u===b?z:p++;
 for(let j=0;j<E.length;j++)if(j!==ei){let [u,v]=E[j],x=map[u],y=map[v];if(x===y||eidx[x][y]>=0)return null;G[x].push(y);G[y].push(x);eidx[x][y]=eidx[y][x]=k++;if(u===a)A.push(y);if(v===a)A.push(x);if(u===b)B.push(y);if(v===b)B.push(x);}
 let [i,l]=A,[j,m]=B;
 return [G,eidx,mode===0?[i,j,l,m]:mode===1?[i,l,j,m]:[i,l,m,j],z,k];
}
function solve(C){
 if(!C)return {solutions:0,cycles:0,nodes:0};
 let [G,eidx,R,z,m]=C,n=G.length,F=m-n,angles=G.map(()=>new Map()),cyc=[],by=[],selected=[],nodes=0,solutions=0,witness;
 const bit=i=>1n<<BigInt(i),key=(u,v)=>Math.min(u,v)*n+Math.max(u,v);
 function angle(u,v,w){angles[u].set(key(v,w),by.length);by.push([]);}
 for(let u=0;u<n;u++)if(u===z){for(let i=0;i<4;i++)angle(u,R[i],R[(i+1)%4]);}else for(let i=0;i<G[u].length;i++)for(let j=i+1;j<G[u].length;j++)angle(u,G[u][i],G[u][j]);
 for(let s=0;s<n;s++){
  let P=[s];
  function extend(u,S){
   for(let v of G[u]){
    if(v<=s||(S&(1<<v)))continue;
    let chord=false;
    for(let w of G[v])if(w!==s&&w!==u&&(S&(1<<w))){chord=true;break;}
    if(chord)continue;
    if(P.length>1&&!angles[u].has(key(P.at(-2),v)))continue;
    if(P.length>1&&eidx[v][s]>=0){
     if(P[1]>v||!angles[s].has(key(P[1],v))||!angles[v].has(key(u,s)))continue;
     let L=[...P,v],ang=0n,edges=0n,dirs=0n,ids=[];
     for(let q=0;q<L.length;q++){let x=L[q],y=L[(q+1)%L.length],w=L[(q+L.length-1)%L.length],id=angles[x].get(key(w,y)), e=bit(eidx[x][y]);ids.push(id);ang|=bit(id);edges|=e;if(x<y)dirs|=e;}
     let t=cyc.length;cyc.push({L,ang,edges,dirs});for(let id of ids)by[id].push(t);
    }else{
     P.push(v);extend(v,S|(1<<v));P.pop();
    }
   }
  }
  extend(s,1<<s);
 }
 function compatible(X,Y){let b=X.edges&Y.edges;if((b&(b-1n))!==0n)return false;const common=X.L.filter(v=>Y.L.includes(v)).length;return common<2||(common===2&&b!==0n);}
 function oriented(){
  let signs=Array(F).fill(-1);
  for(let j=0;j<F;j++)if(signs[j]<0){let Q=[j];signs[j]=0;for(let v of Q)for(let w=0;w<F;w++)if(v!==w){let a=cyc[selected[v]],b=cyc[selected[w]],e=a.edges&b.edges;if(!e)continue;
   let s=signs[v]^(((a.dirs^b.dirs)&e)?0:1);if(signs[w]===-1){signs[w]=s;Q.push(w);}else if(signs[w]!==s)return false;
  }}
  witness??=selected.map((i,j)=>signs[j]?[...cyc[i].L].reverse():cyc[i].L);return true;
 }
 const all=bit(by.length)-1n;
 function dfs(X,lists){
  nodes++;
  if(X===all){if(selected.length===F&&oriented())solutions++;return;}
  if(selected.length>=F)return;
  let best=null;
  for(let i=0;i<by.length;i++)if(!(X&bit(i))){let l=lists[i];if(l.length===0)return;if(best===null||l.length<best.length){best=l;if(l.length===1)break;}}
  for(let v of best){let c=cyc[v],U=X|c.ang;selected.push(v);dfs(U,lists.map((l,i)=>(U&bit(i))?null:l.filter(w=>!(U&cyc[w].ang)&&compatible(c,cyc[w]))));selected.pop();}
 }
 dfs(0n,by);
 return {solutions,cycles:cyc.length,nodes,witness};
}

function adj(n,E){let G=Array.from({length:n},()=>[]);for(let [u,v] of E){G[u].push(v);G[v].push(u);}return G;}
function iso(G,H){
 let n=G.length,map=Array(n).fill(-1),R=Array(n).fill(false);
 function rec(left){if(!left)return true;let u=-1,max=-1;for(let i=0;i<n;i++)if(map[i]<0){let s=G[i].filter(v=>map[v]>=0).length;if(s>max){max=s;u=i;}}
 let elig=G[u].find(w=>map[w]>=0),pool=elig===undefined?Array.from({length:n},(_,i)=>i):H[map[elig]];
 for(let v of pool)if(!R[v]){let good=true;for(let i=0;i<n;i++)if(map[i]>=0&&G[u].includes(i)!==H[v].includes(map[i])){good=false;break;}if(good){map[u]=v;R[v]=true;if(rec(left-1))return true;R[v]=false;map[u]=-1;}}return false;
 }return rec(n);
}
function bucket(G){
 let sizes=[],tris=0;for(let u=0;u<G.length;u++){let S=[u],d=Array(G.length).fill(-1),ct=[1];d[u]=0;for(let v of S)for(let w of G[v])if(d[w]<0){d[w]=d[v]+1;ct[d[w]]=(ct[d[w]]||0)+1;S.push(w);}sizes.push(ct.join('.'));}return sizes.sort().join('|');
}
const P=Array.from({length:5},(_,i)=>Array.from({length:4-i},(_,j)=>[i,i+j+1])).flat(),PE=[];
for(let i=0;i<10;i++)for(let j=0;j<i;j++)if(!P[i].some(v=>P[j].includes(v)))PE.push([i,j]);
function products(ns,S,ny,Y,which,rows){
 let ng=ns+ny-2,count=0,G=adj(ny,Y);
 for(let ei of which){let [u,v]=Y[ei],A=G[u].filter(w=>w!==v),B=G[v].filter(w=>w!==u),map=[],x=ns;
 for(let z=0;z<ny;z++)if(z!==u&&z!==v)map[z]=x++;
 let rem=Y.filter(e=>!e.includes(u)&&!e.includes(v)).map(e=>e.map(z=>map[z]));
 for(let i=0;i<S.length;i++)for(let j=0;j<i;j++)if(!S[i].some(v=>S[j].includes(v)))for(let s=0;s<8;s++){
 let a=S[(s&1)?j:i].slice(),b=S[(s&1)?i:j].slice();if(s&2)a.reverse();if(s&4)b.reverse();
 let W=[...S.filter((e,k)=>k!==i&&k!==j),...rem];
 for(let k=0;k<2;k++){W.push([a[k],map[A[k]]]);W.push([b[k],map[B[k]]]);}
 count++;let J=adj(ng,W),key=bucket(J),L=rows.get(key)||[];if(!L.some(x=>iso(J,x[1]))){L.push([W,J]);rows.set(key,L);}
 }}return count;
}
function census(n,E){let out=[0,0,0],nodes=0,wits=[];for(let e=0;e<E.length;e++)for(let m=0;m<3;m++){let s=solve(core(n,E,e,m));out[m]+=s.solutions;nodes+=s.nodes;if(s.solutions)wits.push([E[e],m,s.witness]);}return {out,nodes,wits};}
let B18=new Map();let p18=products(10,PE,10,PE,[0],B18),BL=[...B18.values()].flat();

if(process.argv[2]==="--test"){
  console.log({p18,classes:BL.length,petersen:census(10,PE),blanusa:BL.map(([E])=>census(18,E))});
}else{
 const fs=require("node:fs");
 let graphs=0,nodes=0,cycles=0,hits=[0,0,0];
 const only=process.argv[2]===undefined?null:Number(process.argv[2]);
 for(let line of fs.readFileSync(0,"utf8").split(/\r?\n/)){
  line=line.replace(/^>>graph6<</,"").trim();
  if(!line)continue;
  let [n,E]=decode(line);
  if(n<6||n>32||2*E.length!==3*n||adj(n,E).some(L=>L.length!==3))throw Error("Expected an ordinary cubic graph6 record of order 6–32");
  graphs++;
  for(let i=0;i<E.length;i++)for(let mode=0;mode<3;mode++){
   if(only!==null&&mode!==only)continue;let r=solve(core(n,E,i,mode));nodes+=r.nodes;cycles+=r.cycles;
   if(r.solutions){hits[mode]+=r.solutions;console.log(JSON.stringify({line,edge:E[i],mode,...r}));}
  }
 }
 console.log(JSON.stringify({graphs,nodes,cycles,hits}));
}
