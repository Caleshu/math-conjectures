// Exact integer certificate for Mukherjee–Ray maximal frontiers.
// Run with Node.js, no dependencies.
function parts(n,min=1){if(!n)return [[]];let a=[];for(let i=min;i<=n;i++)for(let q of parts(n-i,i))a.push([i,...q]);return a;}
function mul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;}
function F(l){let a=l.map(s=>Array(s).fill(1n));let z=[0n,...a.reduce(mul,[1n])];a.forEach((_,i)=>a.filter((_,j)=>i!==j).reduce(mul,[1n]).forEach((x,j)=>z[j]+=x));return z;}
function shapes(p,n){let A=[];for(let g of parts(p).filter(g=>g.length===1||g.filter(x=>x>=2).length>=2)){let t=Math.floor((n-g.length)/p),r=(n-g.length)%p;if(t<1)continue;
function rec(i,left,l){if(i===g.length){if(!left)A.push({g,l,key:g.join("")+":"+l.join(""),f:g.reduce((v,s,j)=>mul(v,F(Array.from({length:s},(_,k)=>t+(k<l[j]?1:0)))),[1n])});return;}
for(let x=i&&g[i]===g[i-1]?l[i-1]:0;x<=Math.min(g[i],left);x++)rec(i+1,left-x,[...l,x]);}
rec(0,r,[]);}return A;}
function gt(a,b){return a.every((x,i)=>x>=b[i])&&a.some((x,i)=>x>b[i]);}
function front(p,n){let A=shapes(p,n);return A.filter(a=>!A.some(b=>gt(b.f,a.f))).map(x=>x.key);}
function add(A,B,s=1n){for(const [k,v] of B)A.set(k,(A.get(k)??0n)+s*v);return A;}
function mult(A,B){let R=new Map();for(const [k,v] of A)if(v)for(const [l,w] of B)if(w)R.set(k+l,(R.get(k+l)??0n)+v*w);return R;}
function num(p,r,g,l){let k=g.length,t=Math.floor((r-k)/p);let R=new Map([[0,1n]]);
for(let i=0;i<g.length;i++){const Z=Array.from({length:g[i]},(_,j)=>new Map([[0,1n],[100+t+(j<l[i]?1:0),-1n]]));
let W=mult(new Map([[1,1n]]),Z.reduce(mult,new Map([[0,1n]])));
for(let j=0;j<g[i];j++)add(W,mult(new Map([[0,1n],[1,-1n]]),Z.filter((_,k)=>k!==j).reduce(mult,new Map([[0,1n]]))));
R=mult(R,W);}
return [...R].filter(q=>q[1]).map(([k,v])=>{let a=Math.round(k/100);return [a,k-100*a,v]});}
function choose(n,k){if(n<k)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;}
function value(Q,p,t,j){return Q.reduce((s,[a,b,v])=>s+v*choose(j-a*t-b+p-1,p-1),0n);}
function delta(a){let z=[];while(a.length){z.push(a[0]);a=a.slice(1).map((x,i)=>x-a[i]);}return z;}
function cert(Q,p,B,r){const T=2*B,D=p-1;
for(let k=0;k<p;k++){
 for(let q=0;q<B;q++)for(let side=0;side<2;side++){
 const arr=Array.from({length:p},(_,i)=>{const t=T+i;return value(Q,p,t,k*t+(side?t-1-q:q));});
 if(delta(arr).some(x=>x<0n))return false;}
 let a=Array.from({length:p},(_,i)=>delta(Array.from({length:p},(_,j)=>value(Q,p,T+i+j,k*(T+i+j)+B+i))));
 for(let j=0;j<p;j++)if(delta(a.map(v=>v[j])).some(x=>x<0n))return false;
}
for(let j=0;j<=r-p;j++)if(delta(Array.from({length:p},(_,i)=>value(Q,p,T+i,p*(T+i)+j))).some(x=>x<0n))return false;
return true;}
function diff(A,B){let M=new Map(A.map(([a,b,v])=>[100*a+b,v]));for(let [a,b,v] of B){let k=100*a+b;M.set(k,(M.get(k)??0n)-v);}return [...M].filter(a=>a[1]).map(([k,v])=>{let a=Math.round(k/100);return [a,k-100*a,v]});}
function witness(Q,p,B,r){for(let k=0;k<=p;k++)for(let q=-B;q<=B;q++){if(k*2*B+q<0||k*2*B+q>p*2*B+r-p)continue;if(delta(Array.from({length:p},(_,i)=>value(Q,p,2*B+i,k*(2*B+i)+q))).every((x,i)=>i?x>=0n:x>0n))return true;}return false;}
function run(p){let out=[];for(let r=0;r<p;r++){
const A=shapes(p,p*4+r), R=front(p,p*4+r);for(const a of A)a.N=num(p,r,a.g,a.l);
let B=p+4, count=0, failures=[];for(const a of A)if(!R.includes(a.key)){
const F=A.filter(b=>R.includes(b.key)&&gt(b.f,a.f));const ok=F.some(b=>(cert(diff(b.N,a.N),p,B,r)&&witness(diff(b.N,a.N),p,B,r)));
if(!ok)failures.push([a.key,F.map(x=>x.key)]);else count++;}
let pairs=[],w=[];
for(const a of A.filter(x=>R.includes(x.key)))for(const b of A.filter(x=>R.includes(x.key)&&a.key!==x.key)){
const Q=diff(a.N,b.N);let found;
outer:for(let k=0;k<=p;k++)for(let q=-B;q<=B;q++){
if(k*2*B+q<0||k*2*B+q>p*2*B+r-p)continue;
if(delta(Array.from({length:p},(_,i)=>value(Q,p,2*B+i,k*(2*B+i)+q))).every((x,i)=>i?x>=0n:x>0n)){found=[k,q];break outer;}}
if(!found)pairs.push([a.key,b.key]);else w.push([a.key,b.key,found]);}
out.push({r,B,R,count,failures,pairs,w});}return out;}
for(const p of [6,7,8]){const C=run(p);
if(C.some(r=>r.failures.length||r.pairs.length))throw Error("certificate failed");
let last=0;for(let n=p+1;n<p*2*(p+4);n++)
if(front(p,n).join()!=C[n%p].R.join())last=n;
console.log(p,last,C.map(x=>[x.R,x.count]));}
