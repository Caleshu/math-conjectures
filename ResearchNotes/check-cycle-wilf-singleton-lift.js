'use strict';
function* perms(s){if(!s.length){yield [];return;}for(let i=0;i<s.length;i++)for(const t of perms(s.filter((_,j)=>i!==j)))yield [s[i],...t]}
function* sets(n,k,b=0,s=[]){if(k===0){yield s;return;}for(let j=b;j<=n-k;j++)yield* sets(n,k-1,j+1,[...s,j]);}
function* parts(n,i=0,s=[]){if(i===n){yield s;return;}for(let j=0;j<s.length;j++)yield* parts(n,i+1,s.map((b,k)=>j===k?[...b,i]:b));yield* parts(n,i+1,[...s,[i]]);}
function fac(n){let t=1n;for(let j=2;j<=n;j++)t*=BigInt(j);return t}
function rest(p,S){return S.map(x=>{let y=p[x];while(!S.includes(y))y=p[y];return S.indexOf(y)})}
const eq=(a,b)=>a.every((v,i)=>v===b[i]);
function permFromCycle(ord){let p=Array(ord.length);ord.forEach((v,i)=>p[v]=ord[(i+1)%ord.length]);return p;}
function cyclic(c,t){if(t<c.length)return fac(Math.max(0,t-1));const S=[...sets(t,c.length)];let z=0n;for(const a of perms(Array.from({length:t-1},(_,i)=>i+1)))if(!S.some(s=>eq(rest(permFromCycle([0,...a]),s),c)))z++;return z;}
function viaParts(c,r,n){const av=Array.from({length:Math.max(0,n-r)+1},(_,t)=>cyclic(c,t));let z=0n;for(const P of parts(n)){let w=1n;for(const B of P){const ms=P.filter(X=>X!==B).map(X=>X[0]).sort((a,b)=>a-b), a=ms[r-1]??Infinity,t=B.filter(v=>v>a).length;w*=fac(B.length-1)/fac(Math.max(0,t-1))*av[t];} z+=w;}return z;}
function brute(c,r,n){const pat=[...Array.from({length:r},(_,i)=>i),...c.map(v=>v+r)];const S=[...sets(n,pat.length)];let z=0n;for(const p of perms([...Array(n).keys()]))if(!S.some(s=>eq(rest(p,s),pat)))z++;return z;}
for(const c of [permFromCycle([0,1,2,4,3]),permFromCycle([0,1,4,3,2]),permFromCycle([0,1,2,3])])for(let r=1;r<=3;r++){let row=[];for(let n=r+c.length;n<=8;n++){const a=viaParts(c,r,n),b=brute(c,r,n);if(a!==b)throw Error("mismatch");row.push([n,a.toString()]);} console.log(c,r,row);}

const cs=[...perms([1,2,3,4])].map(x=>permFromCycle([0,...x]));let found=false; for(let i=0;i<cs.length&&!found;i++)for(let j=i+1;j<cs.length&&!found;j++){for(let d=5;d<=6;d++){const gap=cyclic(cs[i],d)-cyclic(cs[j],d);if(gap){for(let r=1;r<=2;r++){for(let n=d;n<d+r;n++) if(brute(cs[i],r,n)!==brute(cs[j],r,n))throw Error("early separation"); if(brute(cs[i],r,d+r)-brute(cs[j],r,d+r)!==gap) throw Error("wrong shifted gap");} console.log("first difference",cs[i],cs[j],d,gap.toString());found=true;break}}} if(!found)throw Error("no inequivalent sample");
