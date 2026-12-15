// Sun Conjecture 1.1(i), n=6. Run with Node.js.
// Modulo 36, write each entry as r+6q, with r in 1..5.
// A bad lift solves sum(q)=-sum(r)/6 modulo 6 for each eligible subset.
// CRT reduces consistency to an independent system over F2 and F3.
const n=6, m=11, pairs=[2,3], indices=[];
for(let mask=0;mask<(1<<m);mask++){
  const a=[]; for(let j=0;j<m;j++)if(mask&(1<<j))a.push(j);
  if(a.length===6||a.length===7)indices.push(a);
}
function rejects(rows,p){
  const sys=rows.map(row=>row.map(v=>(v%p+p)%p));
  let pivot=0;
  for(let j=0;j<m&&pivot<sys.length;j++){
    const i=sys.findIndex((a,i)=>i>=pivot&&a[j]);
    if(i<0) continue;
    [sys[i],sys[pivot]]=[sys[pivot],sys[i]];
    let b=sys[pivot];
    for(let k=pivot+1;k<sys.length;k++){
      let a=sys[k]; if(!a[j])continue;
      const t=(a[j]*b[j])%p; // every nonzero element is self-inverse for p=2,3.
      for(let c=j;c<=m;c++)a[c]=(a[c]-t*b[c]+2*p)%p;
    }
    pivot++;
  }
  return sys.slice(pivot).some(a=>a[m]!==0);
}
let total=0,failed=[0,0],profile=[];
function scan(){
  if(profile.length<m){
    for(let r=profile.at(-1)||1;r<n;r++){profile.push(r);scan();profile.pop();}
    return;
  }
  const rows=[];
  for(const a of indices){
    let s=0;for(const j of a)s+=profile[j];
    if(s%6)continue;
    const row=Array(m+1).fill(0);for(const j of a)row[j]=1;
    row[m]=-s/6;rows.push(row);
  }
  total++;
  const i=pairs.findIndex(p=>rejects(rows,p));
  if(i<0)throw Error('Unexcluded profile: '+profile);
  failed[i]++;
}
scan();
if(total!==1365||failed[0]!==1152||failed[1]!==213)throw Error('Unexpected counts: '+[total,...failed]);
console.log('Certified '+total+' profiles; '+failed[0]+' rejected modulo 2, '+failed[1]+' only modulo 3.');
