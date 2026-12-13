// Independent full-coordinate integer audit of the cograph filtration.
// Enumerate canonical alternating union/join decompositions through order 9.
// Eliminate by increasing defect, stopping on reaching full ambient rank.
const audit=N=>{
function zeros(n){return Array.from({length:(n>>1)+1},(_,j)=>new Array(j+1).fill(0));}
function join1(A,n){
 let a=zeros(n);
 for(let j=0;j<A.length;j++)for(let q=0;q<=j;q++){
   a[j][Math.max(0,q-1)]+=A[j][q];
   if(j+1<a.length)a[j+1][q]+=A[j][q];
 }
 return a;
}
function union(A,B,m,n){
 let a=zeros(m+n);
 for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++)
 for(let k=0;k<=i;k++)if(A[i][k])for(let l=0;l<=j;l++)if(B[j][l]){
   let w=A[i][k]*B[j][l],tmax=Math.min(m-2*i,n-2*j);
   for(let t=0;t<=tmax;t++)a[i+j+t][k+l+t]+=w;
 }
 return a;
}
let trees=[[],[[]]];
for(let n=2;n<=N;n++){
 let v=[];
 function dfs(remaining,m,i,a){
  if(!remaining){if(a.length>=2)v.push(a);return;}
  for(let x=m;x<=Math.min(n-1,remaining);x++)
  for(let y=x==m?i:0;y<trees[x].length;y++)dfs(remaining-x,x,y,a.concat([[x,y]]));
 }
 dfs(n,1,0,[]);trees.push(v);
}
let graphs=0,totalColumns=0,largest=0n;
function direct(n,adj){
 let cols=zeros(n).map(r=>r.map(()=>[]));
 function match(left,edges,q){
  cols[edges.length][q].push(edges);totalColumns++;
  for(let i=0;i<left.length;i++)for(let j=i+1;j<left.length;j++){
   const x=left[i],y=left[j];
   match(left.slice(i+1).filter(z=>z!==y),edges.concat([[x,y]]),q+(adj[x][y]?0:1));
  }
 }
 match(Array.from({length:n},(_,i)=>i),[],0);
 let out=zeros(n);
 for(let j=0;j<cols.length;j++){
  const piv=new Map();let binom=1;for(let x=1;x<=j;x++)binom=binom*(n+1-x)/x;let dmax=binom-binom*j/(n-j+1);
  for(let q=0;q<=j;q++){
   for(const M of cols[j][q]){if(piv.size===dmax)break;
    let w=[[0,1n]];
    for(const [u,v]of M)w=w.flatMap(([i,c])=>[[i|(1<<u),c],[i|(1<<v),-c]]);
    w.sort((a,b)=>a[0]-b[0]);
    while(w.length){
      let r=w[0][0],p=piv.get(r);
      if(!p){piv.set(r,w);out[j][q]++;break;}
      let u=1,v=1,m=p[0][1],d=w[0][1],a=[],g=0n;
      while(u<w.length||v<p.length){
        let x=u<w.length?w[u][0]:1<<30,y=v<p.length?p[v][0]:1<<30;
        let z=Math.min(x,y),c=0n;
        if(z===x)c+=m*w[u++][1];if(z===y)c-=d*p[v++][1];
        if(c!==0n){
          let b=c<0n?-c:c;if(b>largest)largest=b;
          while(g!==1n&&b!==0n)[g,b]=[b,g%b];
          a.push([z,c]);
        }
      }
      if(g>1n)for(let z of a)z[1]/=g;
      w=a;
    }
   }
  }
 }
 return out;
}
let checked=[];
for(let n=1;n<=N;n++){
 let total=0;
 for(let t=0;t<trees[n].length;t++)for(let j=0;j<=(n===1?0:1);j++){
  let E=Array.from({length:n},()=>new Array(n).fill(0));
  function build(m,id,label,offset){
    if(m===1)return [[1]];
    let size=0,R=[[1]];
    for(let [a,b]of trees[m][id]){
      let U=build(a,b,1-label,offset+size);
      if(label){
        for(let x=offset;x<offset+size;x++)for(let y=offset+size;y<offset+size+a;y++)E[x][y]=E[y][x]=1;
        R=U;
        // The children are ordered by size. Keep the last (largest) child.
        if(size+a===m)for(let k=a+1;k<=m;k++)R=join1(R,k);
      }else R=union(R,U,size,a);
      size+=a;
    }
    return R;
  }
  let A=build(n,t,j,0),B=direct(n,E);
  if(JSON.stringify(A)!==JSON.stringify(B))throw Error(JSON.stringify({n,t,j,E,A,B}));
  total++;graphs++;
 }
 checked.push(total);
}
return {checked,graphs,totalColumns,maxEntry:largest.toString()};
};
console.log(audit(9));
