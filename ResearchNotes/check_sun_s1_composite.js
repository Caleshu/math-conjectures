'use strict';
// Run with node ResearchNotes/check_sun_s1_composite.js.
// Every residue-count profile subject to the proven coset caps is examined
// up to multiplication by a unit modulo n. The equations use common lifts.
for(const n of [4,6,8,10]){
const K=n-1,A=Array(K).fill(0),C=Array(K).fill(0),T=[],L=2*n+1;
const gcd=(a,b)=>b?gcd(b,a%b):a,r=(a,q)=>((a%q)+q)%q;
const perm=[...Array(n).keys()].slice(2).filter(i=>gcd(i,n)===1).map(u=>A.map((_,i)=>(i+1)*u%n-1));
const divs=[...Array(n).keys()].slice(2).filter(d=>n%d===0).map(d=>[d,n+2*n/d-2,new Int32Array(d)]);
const fs=({4:[[2,4]],6:[[2,2],[3,3]],8:[[2,8]],10:[[2,2],[5,5]]})[n];
let tot=0,canonical=0,full=0;
function gen(i,l,s,k){
 if(i===K){if(!l&&s%n===0)T.push({c:C.slice(),row:[...C,-s/n],k});return;}
 for(let x=0;x<=Math.min(l,n-1);x++){C[i]=x;gen(i+1,l-x,s+(i+1)*x,k+Number(x>0));}
}
gen(0,n,0,0);T.sort((a,b)=>a.k-b.k);
function checkPrime(p, rows){
 const P=new Array(K);
 for(const row of rows){
 const v=row.map(x=>r(x,p));
 for(let i=0;i<K;i++){const u=v[i];if(!u)continue;
 if(P[i]){for(let j=i;j<=K;j++)v[j]=r(v[j]-u*P[i][j],p);}
 else{let iv=1;while(u*iv%p!==1)iv++;for(let j=i;j<=K;j++)v[j]=v[j]*iv%p;P[i]=v;v[K]=0;break;}}
 if(v[K])return false;
 }
 return true;
}
function solve(p,q,rows){
 if(q===1)return true;
 if(q===p)return checkPrime(p,rows);
 const U=rows.map(d=>d.map(x=>r(x,q)));let j=0;
 for(let i=0;i<K;i++){
 let k=j;while(k<U.length&&U[k][i]%p===0)k++;
 if(k===U.length)continue;
 [U[j],U[k]]=[U[k],U[j]];
 let iv=1;while(U[j][i]*iv%q!==1)iv++;
 for(let l=0;l<=K;l++)U[j][l]=U[j][l]*iv%q;
 for(k=0;k<U.length;k++)if(k!==j&&U[k][i]){let t=U[k][i];for(let l=0;l<=K;l++)U[k][l]=r(U[k][l]-t*U[j][l],q);}
 j++;}
 const R=U.slice(j);if(R.some(row=>row.some(v=>v%p)))return false;
 return solve(p,q/p,R.map(row=>row.map(v=>v/p)));
}
function run(){
 tot++;
 for(const P of perm){for(let j=0;j<K;j++){let x=A[P[j]]-A[j];if(x<0)return;if(x>0)break;}}
 canonical++;
 const rows=[];
 for(const t of T){let ok=true;for(let j=0;j<K;j++)if(t.c[j]>A[j]){ok=false;break;}
 if(ok)rows.push(t.row);
 if(rows.length===24&&fs.some(([p,q])=>!solve(p,p,rows)))return;
 }
 if(fs.some(([p,q])=>!solve(p,p,rows)))return;
 full++;
 if(fs.every(([p,q])=>solve(p,q,rows)))throw Error(JSON.stringify({n,A,rows}));
}
function mult(i,l){
 if(l<0||l>(K-i)*(n-1))return;
 if(i===K){run();return;}
 let lim=Math.min(n-1,l);
 for(const [d,b,D] of divs)lim=Math.min(lim,b-D[(i+1)%d]);
 for(let k=0;k<=lim;k++){
 A[i]=k;
 for(const [d,b,D] of divs)D[(i+1)%d]+=k;
 mult(i+1,l-k);
 for(const [d,b,D] of divs)D[(i+1)%d]-=k;
 }
}
mult(0,L);console.log({n,templates:T.length,tot,canonical,allPrimeFactorsConsistent:full,allPrimePowersConsistent:0});
}
