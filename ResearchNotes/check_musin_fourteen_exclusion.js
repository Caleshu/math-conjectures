function parts(s,d,l=2){if(!d)return s===0?[[]]:[];const a=[];for(let j=l;j*d<=s;j++)for(const r of parts(s-j,d-1,j))a.push([j,...r]);return a}
function scan(B,N){
 const d=B.length,m=[1];for(let k=1;k<d;k++)m.push(m[k-1]*B[k-1]);const size=m.at(-1)*B.at(-1);
 const P=Array.from({length:size},(_,v)=>B.map((b,i)=>Math.floor(v/m[i])%b));const pr=P.map((p,v)=>p.map((x,i)=>x?v-m[i]:-1).filter(j=>j>=0));
 const D=new Uint8Array(size),S=[0,...m];S.forEach(v=>D[v]=1);let total=0,pre=0,pass=0,ex=null;
 function test(){
  total++;const E=Array(d).fill(0),T=E.slice(),Q=[];let sum=0;
  for(const v of S)for(let i=0;i<d;i++){const x=P[v][i];E[i]+=Math.min(x,3);T[i]+=x*(x-1)/2;}
  sum=E.reduce((a,b)=>a+b,0);if(sum<2*N||E.some(e=>e<3))return;
  const R=E.map(()=>0);
  for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){let u=0;for(const v of S)u+=P[v][i]*P[v][j];if(u)Q.push([i,j,u]);R[i]+=u;R[j]+=u;}
  if(R.some(r=>r<3))return;pre++;R.fill(0);
  const suffix=Array.from({length:Q.length+1},()=>Array(d).fill(0));
  for(let k=Q.length-1;k>=0;k--){suffix[k]=suffix[k+1].slice();const [i,j,u]=Q[k];suffix[k][i]+=u;suffix[k][j]+=u;}
  const goal=(k,t)=>{
   if(R.some((r,i)=>r>E[i]||r+suffix[k][i]<3))return false;
   if(k===Q.length){
    const cap=T.reduce((a,x,i)=>a+Math.min(Math.floor(x/2),Math.floor((E[i]-R[i])/3)),0);
    const low=Math.max(0,N-t)+((Math.max(0,N-t)+t-N)%2+2)%2;
    return low<=cap;
   }
   const [i,j,u]=Q[k];for(let y=0;y<=Math.min(u,E[i]-R[i],E[j]-R[j]);y++){
    R[i]+=y;R[j]+=y;if(goal(k+1,t+y))return true;R[i]-=y;R[j]-=y;
   }return false;
  };
  if(goal(0,0)){pass++;ex??=S.map(v=>P[v]);}
 }
 function f(i){if(S.length===N){test();return;}for(let v=i;v<size;v++)if(!D[v]&&pr[v].every(k=>D[k])){D[v]=1;S.push(v);f(v+1);S.pop();D[v]=0;}}
 f(0);return {B,total,pre,pass,ex};
}
const run=(N)=>Array.from({length:Math.floor(N/2)-3},(_,i)=>i+4).flatMap(d=>parts(N,d)).map(B=>scan(B,N));
const expected=[[652,3,0],[1787,5,0],[2654,12,0],[2954,14,0],[4346,7,0],[5871,14,0],[7129,21,0],[9392,9,0],[11318,10,0],[5404,0,0],[11562,0,0],[13815,0,0],[21522,0,0],[33046,0,0],[29063,0,0],[43433,0,0],[59619,0,0]];
const rows=run(14);
if(JSON.stringify(rows.map(v=>[v.total,v.pre,v.pass]))!==JSON.stringify(expected))throw Error('unexpected count');
for(const {B,total,pre,pass} of rows)console.log(B.join(','),total,pre,pass);
