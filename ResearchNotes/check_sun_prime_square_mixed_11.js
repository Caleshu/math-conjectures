'use strict';
// Replay with node. Each support count occupies five bits, including one sentinel bit.
const p=11,K=p,a=Array(K).fill(0),b=Array(K).fill(0),rows=[];
const inv=Array(p).fill(0);for(let i=1;i<p;i++)for(let j=1;j<p;j++)if(i*j%p===1)inv[i]=j;
const ps=Array.from({length:6},(_,j)=>1<<(5*j)),H=16*ps.reduce((x,y)=>x+y,0),J=16*ps.slice(0,K-6).reduce((x,y)=>x+y,0);
const perm=Array.from({length:p-2},(_,i)=>i+2).map(u=>a.map((_,i)=>u*i%p));
function make(i,left,sum,x,y,c){
 if(i===K){if(!left&&sum%p===0){const e=[...b,-sum/p],f=e.map(x=>(x%p+p)%p);rows.push({x,y,c,e,f});}return;}
 for(let z=0;z<=Math.min(p-1,left);z++){b[i]=z;make(i+1,left-z,sum+i*z,x+(i<6?ps[i]*z:0),y+(i>=6?ps[i-6]*z:0),c+Number(z>0));}
}
make(0,p,0,0,0,0);rows.sort((a,b)=>a.c-b.c);
const mod=(x,q)=>((x%q)+q)%q;
function possible(rows,q){
 if(q===1)return true;
 const A=rows.map(v=>v.map(x=>mod(x,q)));let k=0;
 for(let j=0;j<K;j++){let i=k;while(i<A.length&&A[i][j]%p===0)i++;if(i===A.length)continue;
 [A[k],A[i]]=[A[i],A[k]];let u=1;while(A[k][j]*u%q!==1)u++;for(let l=0;l<=K;l++)A[k][l]=A[k][l]*u%q;
 for(i=0;i<A.length;i++)if(i!==k&&A[i][j]){const t=A[i][j];for(let l=0;l<=K;l++)A[i][l]=mod(A[i][l]-t*A[k][l],q);}
 k++;}
 const un=A.slice(k);return !un.some(row=>row.some(x=>x%p!==0))&&possible(un.map(v=>v.map(x=>x/p)),q/p);
}
let examined=0,profile=0,base=0;
const Q=Array.from({length:K},()=>new Uint8Array(K+1)),q=new Uint8Array(K+1),present=new Uint8Array(K);
function check(x,y){
 examined++;
 for(const h of perm){for(let i=0;i<K;i++){const z=a[h[i]]-a[i];if(z<0)return;if(z>0)break;}}
 profile++;
 present.fill(0); const avail=[];
 for(const row of rows){if(((x-row.x)&H)!==H||((y-row.y)&J)!==J)continue;
 avail.push(row.e);q.set(row.f);let set=false;
 for(let j=0;j<K;j++){let u=q[j];if(!u)continue;
 if(!present[j]){present[j]=1;let w=inv[u];for(let k=j;k<=K;k++)Q[j][k]=q[k]*w%p;set=true;break;}
 for(let k=j;k<=K;k++)q[k]=(q[k]+p*p-u*Q[j][k])%p;
 }
 if(!set&&q[K])return;
 }
 if(!possible(avail,p*p))return;
 base++;
 for(let y=1;y<p;y++){const eq=Array(K+1).fill(0);eq[0]=p;eq[K]=p*y;if(possible([...avail,eq],p*p))throw Error(JSON.stringify({p,a,y}));}
}
function mult(i,l,x,y){
 if(l<0||l>(K-i)*(p-1))return;
 if(i===K){check(x|H,y|J);return;}
 for(let z=0;z<=Math.min(l,p-1);z++){a[i]=z;mult(i+1,l-z,x+(i<6?ps[i]*z:0),y+(i>=6?ps[i-6]*z:0));}
}
for(let z=1;z<p;z++){a[0]=z;examined=profile=base=0;mult(1,2*p+1-z,z,0);console.log({p,z,examined,profile,base,fail:0});}

