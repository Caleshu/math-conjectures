function* parts(n,d,lo=2){if(!d){if(!n)yield [];return;}for(let x=lo;x*d<=n;x++)for(const a of parts(n-x,d-1,x))yield [x,...a];}
function scan(B,N){
 const d=B.length,m=[1];for(let k=1;k<d;k++)m.push(m[k-1]*B[k-1]);const size=m.at(-1)*B.at(-1);
 const P=Array.from({length:size},(_,v)=>B.map((b,i)=>Math.floor(v/m[i])%b)),pr=P.map((p,v)=>p.flatMap((x,i)=>x?[v-m[i]]:[]));
 const D=new Uint8Array(size),S=[0,...m];S.forEach(v=>D[v]=1);let total=0,pre=0,pass=0,ex=null;
 function test(){
  total++;const E=Array(d).fill(0),T=E.slice(),Q=[];
  const lines=Array.from({length:d},()=>new Map());
  for(const v of S)for(let i=0;i<d;i++){const x=P[v][i];E[i]+=Math.min(x,3);const o=v-x*m[i];lines[i].set(o,1+(lines[i].get(o)??0));}
  if(E.reduce((a,b)=>a+b,0)<2*N||E.some(e=>e<3))return;
  const R=E.map(()=>0);
  for(let i=0;i<d;i++){
    // Proper subset of triangles in the 2-sphere link has at most 2k-5 faces.
    for(const k of lines[i].values())T[i]+=Math.max(0,2*k-5);
    for(let j=i+1;j<d;j++){let u=0;for(const v of S)u+=P[v][i]*P[v][j];if(u)Q.push([i,j,u]);R[i]+=u;R[j]+=u;}
  }
  if(R.some(r=>r<3))return;pre++;R.fill(0);
  const suffix=Array.from({length:Q.length+1},()=>Array(d).fill(0)),rr=Q.map(()=>0);
  for(let k=Q.length-1;k>=0;k--){suffix[k]=suffix[k+1].slice();const [i,j,u]=Q[k];suffix[k][i]+=u;suffix[k][j]+=u;}
  function goal(k,t){
   if(R.some((r,i)=>r>E[i]||r+suffix[k][i]<3))return false;
   if(k===Q.length){
    const comp=new Set([0]);for(let j=0;j<d;j++)Q.forEach(([a,b],i)=>{if(rr[i]&&(comp.has(a)||comp.has(b))){comp.add(a);comp.add(b);}});if(comp.size!==d)return false;
    const forbidden=E.map(()=>false);Q.forEach(([a,b],i)=>{if(rr[i]===1)forbidden[a]=forbidden[b]=true;});
    let sums=new Set([0]); Q.forEach(([a,b],i)=>{if(rr[i]%2){if(B[a]===2)forbidden[b]=true;if(B[b]===2)forbidden[a]=true;}});
    for(let i=0;i<d;i++){
      const a=[];
      for(let s=0;s<=Math.min(Math.floor(T[i]/2),Math.floor((E[i]-R[i])/3));s++){
       if(!s&&forbidden[i])continue;
       if(R[i]+3*s<3*(B[i]-1) && s<=1)continue;
       if(R[i]+3*s<3*(B[i]-1)-6*s && s>=2)continue;
       a.push(s);
      }
      sums=new Set([...sums].flatMap(x=>a.map(y=>x+y)));
      if(!sums.size)return false;
    }
    for(const s of sums)if(t+s>=N&&!((s+t-N)%2)){ex??={E,T,Q,rr:[...rr],s,S:S.map(v=>P[v])};return true;}
    return false;
   }
   const [i,j,u]=Q[k];for(let y=0;y<=Math.min(u,E[i]-R[i],E[j]-R[j]);y++){rr[k]=y;R[i]+=y;R[j]+=y;if(goal(k+1,t+y))return true;R[i]-=y;R[j]-=y;}return false;
  }
  if(goal(0,0))pass++;
 }
 function f(i){if(S.length===N){test();return;}for(let v=i;v<size;v++)if(!D[v]&&pr[v].every(k=>D[k])){D[v]=1;S.push(v);f(v+1);S.pop();D[v]=0;}}
 f(0);return {B,total,pre,pass,ex};
}


const rows=[];
for(let n=8;n<=15;n++)for(const B of parts(n,4,2)){
 const {total,pre,pass}=scan(B,15);
 rows.push([B.join(""),total,pre,pass]); console.log(rows.at(-1).join(" "));
}
const sum=rows.reduce((a,x)=>[a[0]+x[1],a[1]+x[2],a[2]+x[3]],[0,0,0]);
if(rows.length!==38 || JSON.stringify(sum)!=="[256476,4963,0]")throw Error(JSON.stringify(sum));
