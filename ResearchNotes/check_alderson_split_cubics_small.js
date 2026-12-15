// Run: node check_alderson_split_cubics_small.js
// Verifies an entire projective line of secant slopes for every normalized input.
'use strict';
function check(p) {
  const mod = n => (n % p + p) % p;
  const dirs = [...Array.from({length:p},(_,m)=>[1,m]),[0,1]];
  const pts = Array.from({length:p*p},(_,i)=>[Math.floor(i/p),i%p]);
  const steps = dirs.map(([dx,dy])=>Array.from({length:p-1},(_,t)=>pts.map(([x,y])=>mod(x+(t+1)*dx)*p+mod(y+(t+1)*dy))));
  const inv = Array.from({length:p},(_,i)=>i?Array.from({length:p},(_,j)=>j).find(j=>mod(i*j)===1):0);
  const scale = inv.map(z=>Array.from({length:p},(_,i)=>mod(z*i)));
  const q = p*p;
  const F=pts.map(()=>new Int16Array(2));
  const zero=ts=>ts.some(ids=>ids.some((j,i)=>F[i][0]===F[j][0] && F[i][1]===F[j][1]));
  const slopes=ts=>{
    const s=new Uint8Array(q);
    ts.forEach((ids,k)=>{
      const R=scale[k+1];
      ids.forEach((j,i)=>{s[p*R[mod(F[j][0]-F[i][0])]+R[mod(F[j][1]-F[i][1])]]=1;});
    });
    return s;
  };
  let total=0, nonzero=0;
  for(let c=0;c<p;c++)for(let d=0;d<p;d++)for(let e=0;e<p;e++)for(let f=0;f<p;f++){
    pts.forEach(([x,y],i)=>{F[i][0]=mod(x*x*y+c*x*y+d*y*y);F[i][1]=mod(x*y*y+e*x*x+f*x*y);});
    total++;if(steps.every(zero))continue;nonzero++;
    const S=steps.map(slopes);
    let good=false;
    pairs: for(let i=0;i<q;i++)if(S[0][i])pairsInner: for(let j=0;j<q;j++)if(S[p][j]){
      const [a,b]=pts[i], [g,h]=pts[j];
      for(let m=1;m<p;m++)if(!S[m][mod(a+m*g)*p+mod(b+m*h)])continue pairsInner;
      good=true;break pairs;
    }
    if(!good)throw new Error('No linear map: '+[p,c,d,e,f]);
  }
  console.log({p,total,nonzero});
}
for(const p of [5,7,11,13])check(p);
