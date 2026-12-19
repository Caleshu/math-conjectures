#!/usr/bin/env node
// Enumerates cyclic lists of rooted trees or exact rooted-state profiles.
function mul(a,b){let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
function add(a,b,d=0){for(let i=0;i<b.length;i++)a[i+d]=(a[i+d]||0)+b[i];return a}
function diff(a,b){return a.map((x,i)=>x-(b[i]||0))}
function poly(rs,N){const c=rs.length,p=Array(N+1).fill(0);
 let full=[1];for(const v of rs)full=mul(full,v.F);add(p,full,c);
 let m=rs.filter(v=>v.type===2).length;
 for(let i=0;i<c;i++){
  let w=-1,v=-1;
  for(let d=0;d<c-2;d++){const type=rs[(i+d)%c].type;
   if(type===2)break;if(type===1){if(w<0)w=d;else if(v<0&&w===d-1)v=d;else break;}
   let j=(i+d+1)%c,k=(i+c-1)%c,L=rs[k],R=rs[j];
   let a=mul(L.A,R.A);
   if(v<0&&(w===-1||w===d))add(a,mul(L.A,R.B));
   if(v<0&&(w===-1||w===0))add(a,mul(L.B,R.A));
   for(let z=(j+1)%c;z!==k;z=(z+1)%c)if(rs[z].n>1)a=mul(a,rs[z].F);
   add(p,a,c-d-1);
  }
 }
 return p;
}
function bad(p){let d=false;for(let i=1;i<p.length;i++){if(p[i]<p[i-1])d=true;else if(d&&p[i]>p[i-1])return true}return false}
const compact=process.argv.includes('--compact');
const by=[[],[]],all=[],seen=new Set();
function put(n,subs){
 let A=[1],B=[0],path=subs.length===0||subs.length===1&&subs[0].type<=1;
 for(const v of subs)A=mul(A,[0,...v.F]);
 for(let i=0;i<subs.length;i++)if(subs[i].type<=1){let a=[1];for(let j=0;j<subs.length;j++)if(j!==i)a=mul(a,[0,...subs[j].F]);add(B,a);}
 let F=add([...A],B),type=n===1?0:path?1:2;const key=n+';'+type+';'+A+';'+F;if(compact&&seen.has(key))return;if(compact)seen.add(key);
 let v={id:all.length,n,subs:[...subs],type,A,B,F};all.push(v);by[n].push(v);
}
function fill(M){put(1,[]);for(let n=2;n<=M;n++){by[n]=[];const N=all.length,L=[];
 const gen=(rem,lo)=>{if(!rem){put(n,L);return;}for(let j=lo;j<N&&all[j].n<=rem;j++){L.push(all[j]);gen(rem-all[j].n,j);L.pop();}};
 gen(n-1,0);
}}
function repr(v){return "("+v.subs.map(repr).join("")+")"}
function run(M){
 fill(M-2);
 for(let N=compact?16:3;N<=M;N++){let count=0,L=[];
 function check(){const c=L.length,id=i=>L[i%c].id;
  for(let j=0;j<c;j++)if(id(j)===id(0)){for(let i=0;i<c;i++){const d=id(j+i)-id(i);if(d<0)return;if(d>0)break;}
  for(let i=0;i<c;i++){const d=id(j+c-i)-id(i);if(d<0)return;if(d>0)break;}}
  const p=poly(L,N);
  if(bad(p))throw Error(JSON.stringify({N,L:L.map(repr),p}));
  count++;
 }
 for(let c=3;c<=N;c++){
  function cyclic(n,k){if(k===0){if(!n)check();return;}
  let amin=L.length?L[0].n:1,amax=n-(k-1)*amin;
  for(let z=amin;z<=amax;z++)for(let v of by[z]){if(L.length&&v.id<L[0].id)continue;L.push(v);cyclic(n-z,k-1);L.pop();}
  }
  cyclic(N,c);
 }
 console.log(N,count);
 }
}

run(compact?18:17);
