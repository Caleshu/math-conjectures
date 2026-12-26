
function graph(n,a,b,c,d){
 const E=[],N=Array(3*n).fill(0);
 function add(x,y){if(x===y||N[x]>>y&1)return;E.push([x,y]);N[x]|=1<<y;N[y]|=1<<x}
 for(let i=0;i<n;i++){
  add(i,(i+a)%n);add(2*n+i,2*n+(i+d)%n);
  add(i,n+i);add(n+i,2*n+i);add(n+i,(i+b)%n);add(n+i,2*n+(i+c)%n);
 }
 return {E,N};
}
function qualifying({E,N}){
 const reach=N.map((m,i)=>N.reduce((z,a,j)=>m>>j&1?z|a:z,m|(1<<i)));
 return E.every(([a,b])=>{let s=reach[a]|reach[b];return E.every(([x,y])=>(s>>x&1)||(s>>y&1));});
}
function run(n){
 let out=[], c=0;
 for(let a=1;a<n;a++)for(let b=1;b<n;b++)for(let j=1;j<n;j++)for(let d=1;d<n;d++){
  let g=graph(n,a,b,j,d);if(g.E.length!==6*n)continue;
  c++;if(qualifying(g))out.push([a,b,j,d]);
 }
 return {c,out};
}
function proper(E,reps,cutoff){
 const n=E.length,B=E.map((_,i)=>1n<<BigInt(i)), A=E.map(([a,b])=>E.map(([c,d])=>a===c||a===d||b===c||b===d));
 const R=E.map((_,i)=>E.map((_,j)=>j).filter(j=>A[i][j]&&i!==j));
 let con=[];
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(!A[i][j]){
  let W=new Set;
  for(let p of R[i]){if(A[p][j])W.add(B[p]);else for(let q of R[j])if(A[p][q]&&!A[i][q])W.add(B[p]|B[q])}
  con.push([B[i],B[j],B[i]|B[j],[...W]]);
 }
 const out=[];
 for(let r of reps){
  let memo=new Set,ct=0;
  function f(rem,c){
   if(memo.has(rem))return false;memo.add(rem);ct++;
   const bad=con.find(([i,j,ij,W])=>!(rem&ij)&&W.every(w=>w&rem));
   if(!bad)return true;
   if(c===cutoff)return false;
   return f(rem|bad[0],c+1)||f(rem|bad[1],c+1);
  }
  out.push({e:E[r],found:f(B[r],1),states:ct});
 }
 return out;
}
function kg(){
 let X=Array.from({length:128},(_,i)=>i).filter(i=>i.toString(2).replaceAll("0","").length===3),E=[];
 for(let i=0;i<X.length;i++)for(let j=i+1;j<X.length;j++)if(!(X[i]&X[j]))E.push([i,j]);
 return E;
}
const G60=graph(10,1,4,3,2);
console.log(qualifying(G60),proper(G60.E,[0,1,2,3,4,5],20));
console.log(proper(kg(),[0],23));