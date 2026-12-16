// Endpoint replay for exactly six even entries. See SunZeroSumSixEven.md.

let patterns=0, tested=0;
for(let m=12;m<26;m++)for(let j=0;j<=5;j++)for(let r=1;r<=6+j;r++){
 const s=7+j-r,W=Array.from({length:24},(_,i)=>i-12).filter(w=>(w>=2&&w<s)||(w<0&&w>=2-r));
 function visit(k,w){
  if(w.length<j){for(let i=k;i<W.length;i++)visit(i,[...w,W[i]]);return;}
  patterns++;
  function multiplicities(L){
   const Q=new Set;
   for(let mask=0;mask<1<<j;mask++){let h=0,u=0;
    for(let i=0;i<j;i++)if(mask>>i&1){h++;u+=w[i];}
    for(let v=Math.max(0,L-h-2*m+r);v<=Math.min(2*m-s,L-h);v++)Q.add(v+u);
   }
   const freq=Array(m).fill(0);
   for(const v of Q)freq[(v%m+m)%m]++;
   return freq;
  }
  const available=[multiplicities(2*m),multiplicities(2*m-2),multiplicities(2*m-4),multiplicities(2*m-6)];
  if(available[0][0]>1)return;
  const vals=Array.from({length:m-1},(_,i)=>i+1).filter(i=>available[0][i]<2);
  if(!vals.length)return;tested++;
  function search(k,z){
   if(z.length===6)throw Error(JSON.stringify({m,j,r,s,w,z}));
   for(let i=k;i<vals.length;i++){
    let fail=false;
    for(let mask=1;mask<1<<z.length;mask++){
     let u=vals[i],l=1;
     for(let v=0;v<z.length;v++)if(mask>>v&1){u+=z[v];l++;}
     const p=l>>1,q=((u-p)%m+m)%m;
     if(available[p][q]>1){fail=true;break;}
    }
    if(!fail)search(i,[...z,vals[i]]);
   }
  }
  search(0,[]);
 }
 visit(0,[]);
}
console.log({patterns,tested});