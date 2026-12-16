'use strict';
// Replay with node. The exact moduli of the lift systems are 4 and 3.
for(const n of [12]){
const K=n-1, a=Array(K).fill(0), b=Array(K).fill(0), L=2*n+1, rows=[];
const gcd=(a,b)=>b?gcd(b,a%b):a, mod=(x,q)=>((x%q)+q)%q;
const powers=(n===10?[[2,2],[5,5]]:[[2,4],[3,3]]);
const ps=Array.from({length:6},(_,j)=>1<<(5*j)),H=16*ps.reduce((x,y)=>x+y,0),J=16*ps.slice(0,K-6).reduce((x,y)=>x+y,0);
const orbits=[...Array(n).keys()].filter(i=>i>1&&gcd(i,n)===1).map(i=>a.map((_,j)=>(j+1)*i%n-1));
const cosets=[...Array(n).keys()].filter(d=>d>1&&n%d===0).map(d=>[d,n+2*n/d-2,new Int32Array(d)]);
let profiles=0,representatives=0,passed2=0,passedPrimes=0;
function make(i,left,sum,x,y,c){
 if(i===K){if(!left&&sum%n===0){let f=0, s=-sum/n;for(let j=0;j<K;j++)f|=(b[j]&1)<<j;f|=(s&1)<<K;rows.push({x,y,c,f,row:[...b,s]});}return;}
 for(let z=0;z<=Math.min(n-1,left);z++){
 b[i]=z;make(i+1,left-z,sum+(i+1)*z,x+(i<6?ps[i]*z:0),y+(i>=6?ps[i-6]*z:0),c+Number(z>0));
 }
}
make(0,n,0,0,0,0);rows.sort((a,b)=>a.c-b.c);
const piv=new Int32Array(K);
function compatible(input,p,q){
 if(q===1)return true;
 const A=input.map(v=>v.map(x=>mod(x,q)));let k=0;
 for(let j=0;j<K;j++){let i=k;while(i<A.length&&A[i][j]%p===0)i++;if(i===A.length)continue;
 [A[k],A[i]]=[A[i],A[k]];let u=1;while(A[k][j]*u%q!==1)u++;for(let l=0;l<=K;l++)A[k][l]=A[k][l]*u%q;
 for(i=0;i<A.length;i++)if(i!==k&&A[i][j]){const t=A[i][j];for(let l=0;l<=K;l++)A[i][l]=mod(A[i][l]-t*A[k][l],q);}
 k++;}
 const un=A.slice(k);return !un.some(row=>row.some(x=>x%p!==0))&&compatible(un.map(v=>v.map(x=>x/p)),p,q/p);
}
function check(x,y){
 profiles++;
 for(const p of orbits){for(let i=0;i<K;i++){const d=a[p[i]]-a[i];if(d<0)return;if(d>0)break;}}
 representatives++;
 piv.fill(0);const available=[];
 for(const row of rows){if(((x-row.x)&H)!==H||((y-row.y)&J)!==J)continue;
 available.push(row.row);let f=row.f;
 for(let j=0;j<K&&f;j++)if((f>>j)&1){if(piv[j])f^=piv[j];else{piv[j]=f;f=0;}}
 if(f)return;
 }
 passed2++;
 if(powers.some(([p,q])=>p!==2&&!compatible(available,p,p)))return;
 passedPrimes++;
 if(powers.every(([p,q])=>compatible(available,p,q)))throw Error(JSON.stringify({n,a}));
}
function mult(i,l,x,y){
 if(l<0||l>(K-i)*(n-1))return;
 if(i===K){check(x|H,y|J);return;}
 let cap=Math.min(n-1,l);
 for(const [d,m,v] of cosets)cap=Math.min(cap,m-v[(i+1)%d]);
 for(let k=0;k<=cap;k++){a[i]=k;
 for(const [d,m,v] of cosets)v[(i+1)%d]+=k;
 mult(i+1,l-k,x+(i<6?ps[i]*k:0),y+(i>=6?ps[i-6]*k:0));
 for(const [d,m,v] of cosets)v[(i+1)%d]-=k;
 }
}
mult(0,L,0,0);
console.log({n,templates:rows.length,profiles,representatives,passed2,passedPrimes,modulusConsistent:0});
}
