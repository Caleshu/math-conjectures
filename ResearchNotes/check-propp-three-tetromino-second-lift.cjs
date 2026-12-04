const words={
  6:["001010011011","001011100011"],
  7:["001001001001","000010110100"],
  8:["001101100101","001100011101"],
 18:["001010011011","000001111000"],
 19:["001001001001","001011111101"],
 20:["001101100101","001100011101"]
};
const prefix=(a,n)=>{
 const b=new Uint8Array(n+1);
 for(let i=1;i<=n;i++)b[i]=b[i-1]^Number(a[(i-1)%12]);
 return b;
};
function fromPrefix(P,n){
 return Array.from({length:n},(_,j)=>{
  const r=j+1;
  return Int32Array.from({length:r},(_,i)=>P[r]^P[i]^P[r-1-i]);
 });
}
function signedAction(rows,n){
 const sums=rows.map(row=>new Int32Array(row.length));
 function step(r,i,s,j,sign){
  sums[r][i]+=sign*rows[s][j];
  sums[s][j]-=sign*rows[r][i];
 }
 for(let r=0;r<2*n;r++){
  const size=rows[r].length,forward=r%2===0?1:-1;
  for(let i=0;i<size;i++){
   if(i+1<size)step(r,i,r,i+1,forward);
   if(r<n-1){
    step(r,i,r+1,i,-1);step(r,i,r+1,i+1,forward);
   }else if(r===n-1){
    step(r,i,r+1,i,1);
   }else if(r+1<2*n){
    if(i>0)step(r,i,r+1,i-1,-1);
    if(i+1<size)step(r,i,r+1,i,forward);
   }
  }
 }
 return sums;
}
function particular(T){
 const n=T.length, rows=[new Uint8Array(1)];
 for(let r=1;r<n;r++){
  const next=new Uint8Array(r+1),curr=rows[r-1],prev=rows[r-2];
  let g=0;
  for(let i=0;i<=r;i++){
   next[i]=g^(curr[i]??0)^(curr[i-1]??0)^(prev?.[i-1]??0);
   if(i<r)g^=T[r-1][i];
  }
  rows.push(next);
 }
 const u=rows[n-1],before=rows[n-2];
 const f=u.map((_,i)=>(u[i-1]??0)^(u[i+1]??0)^(before?.[i-1]??0)^(before?.[i]??0));
 return {rows,u,f};
}
function lift(T,n){
 const top=T.slice(0,n),bottom=T.slice(n).reverse();
 const a=particular(top),b=particular(bottom);
 function residual(side,other,forcing){
  return side.u.map((_,i)=>forcing[n-1][i]^side.f[i]^other.u[i]);
 }
 function adjust(other,g){
  if(g.some((v,i)=>v!==g[n-1-i]))throw Error('boundary compatibility n='+n);
  const G=new Uint8Array(n+1);
  for(let i=1;i<=n;i++)G[i]=G[i-1]^g[i-1];
  for(let r=1;r<=n;r++){
   const row=other.rows[r-1];
   for(let i=0;i<r;i++)row[i]^=G[r]^G[i]^G[r-1-i];
  }
 }
 const topResidual=residual(a,b,top),bottomResidual=residual(b,a,bottom);
 adjust(b,topResidual);adjust(a,bottomResidual);
 return a.rows.concat(b.rows.reverse());
}
function evaluate(n, verify=false){
 const [vw,ww]=words[n%24],v=fromPrefix(prefix(vw,n),n),w=fromPrefix(prefix(ww,n),n);
 const x=v.concat(v.slice().reverse());
 const y=w.concat(w.map((r,i)=>r.map((z,j)=>z^v[i][j])).reverse());
 const Ax=signedAction(x,n),Ay=signedAction(y,n);
 if(Ax.some(r=>r.some(v=>v%2))||Ay.some(r=>r.some(v=>v%2)))throw Error('binary kernel n='+n);
 let q=0;
 for(let r=0;r<2*n;r++)for(let i=0;i<x[r].length;i++)q=(q+x[r][i]*Ay[r][i])&7;
 if(q%4)throw Error('radical n='+n);
 const Rx=Ax.map(r=>r.map(z=>(z/2)&1)),Ry=Ay.map(r=>r.map(z=>(z/2)&1));
 const b=lift(Rx,n);
 if(verify){
  const Kb=signedAction(b,n);
  if(Kb.some((r,i)=>r.some((u,j)=>(u&1)!==Rx[i][j])))throw Error('lift n='+n);
 }
 let p=0;
 for(let r=0;r<2*n;r++)for(let i=0;i<b[r].length;i++)p^=b[r][i]&Ry[r][i];
 return (q>>2)^p;
}

let count=0;
for(let n=0;n<684;n++){
 if(![6,7,8].includes(n%12))continue;
 const expected=n%12===6?0:1;
 if(evaluate(n,true)!==expected)throw Error('second divided form n='+n);
 count++;
}
console.log({representativeOrders:count,from:0,through:683});
