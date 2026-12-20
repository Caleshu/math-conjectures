// Exact abstract sign patterns for double chains; no numerical geometry.
function test(n,p) {
 const order = Array.from({length:p},(_,i)=>["a",i])
  .concat(Array.from({length:n-p},(_,i)=>["b",n-p-1-i]));
 let tested=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  if(j===i+1||(i===0&&j===n-1))continue;
  tested++;
  const [u,k]=order[i], [v,l]=order[j];
  const sign=order.map(([w,z],t)=>{
   if(t===i||t===j)return 0;
   if(u===v)return w===u&&(z<Math.min(k,l)||z>Math.max(k,l))?1:-1;
   return z>(w==="a"?k:l)?1:-1;
  });
  const runs=[]; let cur=[];
  // start just after endpoint i, and end at endpoint i
  for(let a=1;a<=n;a++){
   const t=(i+a)%n;
   if(sign[t]===0||(cur.length&&sign[cur[0]]!==sign[t])){
    if(cur.length)runs.push(cur); cur=[];
   }
   if(sign[t])cur.push(t);
  }
  const bySide=[-1,1].map(s=>runs.filter(r=>sign[r[0]]===s));
  if(bySide.some(rs=>rs.length>2))throw Error("too many runs");
  const cap=bySide.map(rs=>rs.reduce((sum,r)=>sum+Math.floor(r.length/2),0));
  if(Math.max(...cap)<4||cap[0]+cap[1]<6)throw Error(JSON.stringify({n,p,i,j,cap}));
 }
 return tested;
}
for(let n=19;n<=24;n++){
 let tested=0;for(let p=1;p<=n/2;p++)tested+=test(n,p);
 console.log({n,tested});
}
