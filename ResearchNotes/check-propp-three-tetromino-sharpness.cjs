'use strict';
function step(state,h,a){
 const [xm,x,p,r,w,z,L]=state;
 const t=(h+a)&1;
 const g=(Math.floor(h/2)+h+Math.ceil(a/2))&1;
 return [x,xm^(t&p)^w^r^(t&x)^(g&z),p^x,r^(t&x),w,z,L^(g&x)];
}
function end(h,u){
 let s=[0,u[0],0,0,u[1],u[2],0];
 for(let a=1;a<h;a++)s=step(s,h,a);
 const [xm,x,p,r,w,z,L]=s;
 return [x^z,r^w,xm^L^z];
}

function half(n,seeds){
 const v=[];
 for(let r=1;r<=n;r++)for(let i=1;i<=r;i++){
  let x=0;
  for(const s of seeds)if(r>=s)x^=+(i<=s)^+(i<=r-s);
  v.push(x);
 }
 return v;
}
function join(top,bottom,n){
 const offsets=Array.from({length:n},(_,i)=>i*(i+1)/2);
 return top.concat(...offsets.reverse().map((d,i)=>bottom.slice(d,d+n-i)));
}
function edges(n){
 const rowLengths=Array.from({length:2*n},(_,r)=>Math.min(r+1,2*n-r));
 let start=0;
 const result=[];
 for(let r=0;r<2*n;r++){
  const len=rowLengths[r], next=rowLengths[r+1];
  for(let i=0;i<len;i++){
   const v=start+i;
   if(i+1<len)result.push([v,v+1,r%2===0?1:-1]);
   if(r===n-1)result.push([v,v+len,1]);
   else if(r<n-1){
    result.push([v,start+len+i,-1]);
    result.push([v,start+len+i+1,r%2===0?1:-1]);
   }else if(next){
    if(i>0)result.push([v,start+len+i-1,-1]);
    if(i<next)result.push([v,start+len+i,r%2===0?1:-1]);
   }
  }
  start+=len;
 }
 return result;
}
function rank(M){
 const rows=M.map(r=>r.slice());
 let pivot=0;
 for(let j=0;j<(rows[0]?.length??0);j++){
  const i=rows.findIndex((r,k)=>k>=pivot&&r[j]===1);
  if(i<0)continue;
  [rows[i],rows[pivot]]=[rows[pivot],rows[i]];
  for(let r=pivot+1;r<rows.length;r++)if(rows[r][j]){
   for(let c=j;c<rows[r].length;c++)rows[r][c]^=rows[pivot][c];
  }
  pivot++;
 }
 return pivot;
}
const bits=k=>Array.from({length:k},(_,i)=>Array.from({length:k},(_,j)=>+(i===j)));
for(let h=4;h<8;h++)for(const v of bits(7)){
 let x=v;
 for(let a=1;a<=12;a++)x=step(x,h,a);
 if(x.some((y,i)=>y!==v[i]))throw Error('12-step transfer');
}
const representatives=[];
for(let h=1;h<=12;h++){
 const values=bits(3).map(e=>end(h,e));
 representatives.push(values.map(v=>v.join("")).join(" "));
 if(rank(values)!==(h%6===3||h%6===4?2:3))throw Error('even transfer determinant');
}
let entries=0;
for(let n=1;n<=40;n++){
 const h=n>>1;
 const edge=edges(n);
 const X=[],Y=[],Z=[];
 for(let a=1;a<=h;a++){
  const x=half(n,[a,n+1-a]);
  const z=half(n,Array.from({length:n+1-2*a},(_,i)=>i+a+1));
  const y=z.map((entry,j)=>entry^x[j]);
  X.push(join(x,y,n));
  Y.push(join(y,x,n));
  Z.push(join(z,z,n));
 }
 for(const v of [...X,...Y]){
  const residual=Array(v.length).fill(0);
  for(const [a,b] of edge){residual[a]^=v[b];residual[b]^=v[a];}
  if(residual.some(Boolean))throw Error('kernel vector at '+n);
 }
 const f=t=>(Math.floor((n-1)/2)-Math.floor((t-1)/2))&1;
 const matrix=[];
 for(let a=1;a<=h;a++){
  const row=[];
  for(let b=1;b<=h;b++){
   const left=Math.min(a,b),right=Math.max(a,b);
   let predicted=+(a===b);
   if(a!==b){
    let value=0;
    for(let t=right+1;t<=n+1-right;t++)value^=f(t);
    predicted^=((right-left)&1)&value;
    if(n%2===0)for(let t=n+2-right;t<=n+1-left;t++)predicted^=f(t);
   }
   let divided=0;
   for(const [i,j,sign] of edge)divided+=sign*(X[a-1][i]*Z[b-1][j]-X[a-1][j]*Z[b-1][i]);
   if(divided%2!==0||((divided/2)&1)!==predicted)throw Error('divided form at '+n+': '+a+','+b);
   row.push(predicted);
   entries++;
  }
  matrix.push(row);
 }
 if(rank(matrix)!==h-([6,7,8].includes(n%12)?1:0))throw Error('rank at '+n);
 if(n%2===0){
  const t=a=>(h+a)&1;
  const g=a=>(Math.floor(h/2)+h+Math.ceil(a/2))&1;
  const w=Array.from({length:h},(_,i)=>Array.from({length:h},(_,j)=>{
   const a=i+1,b=j+1;
   let v=matrix[i][j];
   if(a<h)v^=matrix[i+1][j];
   if(b<h)v^=matrix[i][j+1];
   if(a<h&&b<h)v^=matrix[i+1][j+1];
   return v;
  }));
  for(let a=1;a<=h;a++)for(let b=1;b<=h;b++){
   const l=Math.min(a,b),r=Math.max(a,b);
   const expected=(a===b?+(a===h):(r===h?g(l):t(r)))^+(r===l+1);
   if(w[a-1][b-1]!==expected)throw Error('even bordered matrix at '+n);
  }
 }
}
console.log({checkedDividedFormEntries:entries,stepTests:28,representatives});
