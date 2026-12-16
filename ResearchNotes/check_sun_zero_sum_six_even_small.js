'use strict';
// Run with node ResearchNotes/check_sun_zero_sum_six_even_small.js.
// All computations are exact. Separate lexical blocks preserve the independently replayed loops.
// All profiles m=5,6,7
{
for(const m of [5,6,7]){
 const n=2*m,L=4*m-7;let totals=0,residual=0,tested=0;
 const a=Array(m).fill(0);
 const gcd=(x,y)=>y?gcd(y,x%y):x;
 const maps=[];
 if(true)for(let u=3;u<n;u+=2)if(gcd(u,n)===1){const a0=Array(m);for(let i=0;i<m;i++)a0[(u*i+(u-1)/2)%m]=i;maps.push(a0);}
 function representative(){for(const perm of maps){for(let i=0;i<m;i++){const x=a[perm[i]];if(x<a[i])return false;if(x>a[i])break;}}return true;}
 const mod=(z,q)=>((z%q)+q)%q;
 const inv=(a,q)=>{for(let x=1;x<q;x++)if(a*x%q===1)return x;return 0};
 function solvable(rows,p,q,cols){
  if(q===1)return true;
  if(p===2&&q>2){const P=Array(cols).fill(0);for(const r of rows){let mask=0;for(let j=0;j<=cols;j++)if(r[j]&1)mask|=1<<j;let v=mask;for(let j=0;j<cols&&v;j++)if((v>>j)&1){if(P[j])v^=P[j];else{P[j]=v;v=0;break;}}if(v===(1<<cols))return false;}}
  const A=rows.map(r=>r.map(x=>mod(x,q)));
  let i=0;
  for(let j=0;j<cols;j++){
   let k=i;while(k<A.length&&!inv(A[k][j],q))k++;
   if(k===A.length)continue;
   [A[i],A[k]]=[A[k],A[i]];let u=inv(A[i][j],q);
   for(let l=0;l<=cols;l++)A[i][l]=A[i][l]*u%q;
   for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){let t=A[k][j];for(let l=0;l<=cols;l++)A[k][l]=mod(A[k][l]-t*A[i][l],q);}
   i++;
  }
  const rem=A.slice(i);
  if(rem.some(r=>r.some(x=>x%p)))return false;
  return solvable(rem.map(r=>r.map(x=>x/p)),p,q/p,cols);
 }
 function oddvec(i,w,left,c,out){if(i===a.length){if(left===0)out.push([c.slice(),w]);return;}for(let k=0;k<=Math.min(a[i],left);k++){c[i]=k;oddvec(i+1,w+k*(2*i+1),left-k,c,out);}}
 function check(a){

 totals++;
  if(Math.max(...a)>=n)return;
  if(!representative())return;
  if(m===10&&(a.filter(v=>v>0).length!==3||a.some(v=>v>0&&v<m-6)))return;
  const total=a.reduce((u,k,r)=>u+k*r,0)%m;
  function hit(r,left,s){if(left===0)return s%m===total;if(r>=m)return false;
  for(let i=0;i<=Math.min(left,a[r]);i++)if(hit(r+1,left-i,s+r*i))return true;return false;}
  if(m>=8&&hit(0,m-7,0))return;
  function half(r,left,s){if(left===0)return s%m===0;if(r>=m)return false;
  for(let i=0;i<=Math.max(0,Math.min(left,(a[r]-1)>>1));i++)if(half(r+1,left-i,s+r*i))return true;return false;}
  if(half(0,m,0))return;
  const rowsL=Object.fromEntries([n,n-2,n-4,n-6].map(L=>{
   const vals=[];oddvec(0,0,L,[],vals);
   const buckets=Array.from({length:n},()=>[]);
   for(const [c,v] of vals)buckets[v%n].push([c,v]);
   return [L,buckets];
  }));
  const odd0=rowsL[n][0];
  const split0=a.map((x,j)=>odd0.some(([c])=>c[j]>0&&c[j]<x));
  const oddMatrix=odd0.map(([c,v])=>[...c.map((x,j)=>split0[j]?x:Number(x>0)),-v/n]);
  const factors=({5:[[2,2],[5,5]],6:[[2,4],[3,3]],7:[[2,2],[7,7]],8:[[2,16]],9:[[2,2],[3,9]],10:[[2,4],[5,5]]}[m]);
  if(!factors.every(([p,q])=>solvable(oddMatrix,p,q,m)))return;
  residual++;
  for(let e=2;e<n;e+=2)for(let f=e;f<n;f+=2)for(let g=f;g<n;g+=2)for(let h=g;h<n;h+=2)for(let j=h;j<n;j+=2)for(let l=j;l<n;l+=2){
   let rows=[];const b=[e,f,g,h,j,l];
   for(let s=0;s<64;s++){
    const eq=[s&1,(s>>1)&1,(s>>2)&1,(s>>3)&1,(s>>4)&1,(s>>5)&1];
    const k=eq.reduce((u,v)=>u+v,0);
    const ev=b[0]*eq[0]+b[1]*eq[1]+b[2]*eq[2]+b[3]*eq[3]+b[4]*eq[4]+b[5]*eq[5];
    for(const [c,v] of rowsL[n-2*(k>>1)][mod(-ev,n)])rows.push([c,eq,(v+ev)/n]);
   }
   const split=a.map((x,j)=>rows.some(([c])=>c[j]>0&&c[j]<x));
   rows=rows.map(([c,eq,q])=>[...c.map((k,j)=>split[j]?k:Number(k>0)),...eq,-q]);
   if(factors.every(([p,q])=>solvable(rows,p,q,m+6)))throw Error(JSON.stringify({m,a,b}));
   tested++;
  }
 }
 function gen(i,left,budget){
   if(i===m-1){if(m>=9&&Math.min(left,m-6)>budget)return;a[i]=left;check(a);return;}
   for(let k=0;k<=left;k++){let cost=m>=9?Math.min(k,m-6):0;if(cost>budget)break;a[i]=k;gen(i+1,left-k,budget-cost);}
 }
 gen(0,L,0);console.log({m,totals,residual,tested});
}
}

// Normalized profiles m=8
{
for(const m of [8]){
 const n=2*m,L=4*m-7;let totals=0,residual=0,tested=0;
 const a=Array(m).fill(0);
 const gcd=(x,y)=>y?gcd(y,x%y):x;
 const maps=[];
 if(false)for(let u=3;u<n;u+=2)if(gcd(u,n)===1){const a0=Array(m);for(let i=0;i<m;i++)a0[(u*i+(u-1)/2)%m]=i;maps.push(a0);}
 function representative(){for(const perm of maps){for(let i=0;i<m;i++){const x=a[perm[i]];if(x<a[i])return false;if(x>a[i])break;}}return true;}
 const mod=(z,q)=>((z%q)+q)%q;
 const inv=(a,q)=>{for(let x=1;x<q;x++)if(a*x%q===1)return x;return 0};
 function solvable(rows,p,q,cols){
  if(q===1)return true;
  if(p===2&&q>2){const P=Array(cols).fill(0);for(const r of rows){let mask=0;for(let j=0;j<=cols;j++)if(r[j]&1)mask|=1<<j;let v=mask;for(let j=0;j<cols&&v;j++)if((v>>j)&1){if(P[j])v^=P[j];else{P[j]=v;v=0;break;}}if(v===(1<<cols))return false;}}
  const A=rows.map(r=>r.map(x=>mod(x,q)));
  let i=0;
  for(let j=0;j<cols;j++){
   let k=i;while(k<A.length&&!inv(A[k][j],q))k++;
   if(k===A.length)continue;
   [A[i],A[k]]=[A[k],A[i]];let u=inv(A[i][j],q);
   for(let l=0;l<=cols;l++)A[i][l]=A[i][l]*u%q;
   for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){let t=A[k][j];for(let l=0;l<=cols;l++)A[k][l]=mod(A[k][l]-t*A[i][l],q);}
   i++;
  }
  const rem=A.slice(i);
  if(rem.some(r=>r.some(x=>x%p)))return false;
  return solvable(rem.map(r=>r.map(x=>x/p)),p,q/p,cols);
 }
 function oddvec(i,w,left,c,out){if(i===a.length){if(left===0)out.push([c.slice(),w]);return;}for(let k=0;k<=Math.min(a[i],left);k++){c[i]=k;oddvec(i+1,w+k*(2*i+1),left-k,c,out);}}
 function check(a){
  if(a.reduce((u,k,r)=>u+r*k,0)%m!==0)return;
 totals++;
  if(Math.max(...a)>=n)return;
  if(!representative())return;
  if(m===10&&(a.filter(v=>v>0).length!==3||a.some(v=>v>0&&v<m-6)))return;
  const total=a.reduce((u,k,r)=>u+k*r,0)%m;
  function hit(r,left,s){if(left===0)return s%m===total;if(r>=m)return false;
  for(let i=0;i<=Math.min(left,a[r]);i++)if(hit(r+1,left-i,s+r*i))return true;return false;}
  if(hit(0,m-7,0))return;
  function half(r,left,s){if(left===0)return s%m===0;if(r>=m)return false;
  for(let i=0;i<=Math.max(0,Math.min(left,(a[r]-1)>>1));i++)if(half(r+1,left-i,s+r*i))return true;return false;}
  if(half(0,m,0))return;
  const rowsL=Object.fromEntries([n,n-2,n-4,n-6].map(L=>{
   const vals=[];oddvec(0,0,L,[],vals);
   const buckets=Array.from({length:n},()=>[]);
   for(const [c,v] of vals)buckets[v%n].push([c,v]);
   return [L,buckets];
  }));
  const odd0=rowsL[n][0];
  const split0=a.map((x,j)=>odd0.some(([c])=>c[j]>0&&c[j]<x));
  const oddMatrix=odd0.map(([c,v])=>[...c.map((x,j)=>split0[j]?x:Number(x>0)),-v/n]);
  const factors=({5:[[2,2],[5,5]],6:[[2,4],[3,3]],7:[[2,2],[7,7]],8:[[2,16]],9:[[2,2],[3,9]],10:[[2,4],[5,5]]}[m]);
  if(!factors.every(([p,q])=>solvable(oddMatrix,p,q,m)))return;
  residual++;
  for(let e=2;e<n;e+=2)for(let f=e;f<n;f+=2)for(let g=f;g<n;g+=2)for(let h=g;h<n;h+=2)for(let j=h;j<n;j+=2)for(let l=j;l<n;l+=2){
   let rows=[];const b=[e,f,g,h,j,l];
   for(let s=0;s<64;s++){
    const eq=[s&1,(s>>1)&1,(s>>2)&1,(s>>3)&1,(s>>4)&1,(s>>5)&1];
    const k=eq.reduce((u,v)=>u+v,0);
    const ev=b[0]*eq[0]+b[1]*eq[1]+b[2]*eq[2]+b[3]*eq[3]+b[4]*eq[4]+b[5]*eq[5];
    for(const [c,v] of rowsL[n-2*(k>>1)][mod(-ev,n)])rows.push([c,eq,(v+ev)/n]);
   }
   const split=a.map((x,j)=>rows.some(([c])=>c[j]>0&&c[j]<x));
   rows=rows.map(([c,eq,q])=>[...c.map((k,j)=>split[j]?k:Number(k>0)),...eq,-q]);
   if(factors.every(([p,q])=>solvable(rows,p,q,m+6)))throw Error(JSON.stringify({m,a,b}));
   tested++;
  }
 }
 function gen(i,left,budget){
   if(i===m-1){if(m>=9&&Math.min(left,m-6)>budget)return;a[i]=left;check(a);return;}
   for(let k=0;k<=left;k++){let cost=m>=9?Math.min(k,m-6):0;if(cost>budget)break;a[i]=k;gen(i+1,left-k,budget-cost);}
 }
 gen(1,L,0);console.log({m,totals,residual,tested});
}
}

// DGM-cap and exceptional periodic profiles m=9,10
{
for(const m of [9,10]){
 const n=2*m,L=4*m-7;let totals=0,residual=0,tested=0;
 const a=Array(m).fill(0), seen=new Set();
 const gcd=(x,y)=>y?gcd(y,x%y):x;
 const maps=[];
 if(true)for(let u=3;u<n;u+=2)if(gcd(u,n)===1){const a0=Array(m);for(let i=0;i<m;i++)a0[(u*i+(u-1)/2)%m]=i;maps.push(a0);}
 function representative(){for(const perm of maps){for(let i=0;i<m;i++){const x=a[perm[i]];if(x<a[i])return false;if(x>a[i])break;}}return true;}
 const mod=(z,q)=>((z%q)+q)%q;
 const inv=(a,q)=>{for(let x=1;x<q;x++)if(a*x%q===1)return x;return 0};
 function solvable(rows,p,q,cols){
  if(q===1)return true;
  if(p===2&&q>2){const P=Array(cols).fill(0);for(const r of rows){let mask=0;for(let j=0;j<=cols;j++)if(r[j]&1)mask|=1<<j;let v=mask;for(let j=0;j<cols&&v;j++)if((v>>j)&1){if(P[j])v^=P[j];else{P[j]=v;v=0;break;}}if(v===(1<<cols))return false;}}
  const A=rows.map(r=>r.map(x=>mod(x,q)));
  let i=0;
  for(let j=0;j<cols;j++){
   let k=i;while(k<A.length&&!inv(A[k][j],q))k++;
   if(k===A.length)continue;
   [A[i],A[k]]=[A[k],A[i]];let u=inv(A[i][j],q);
   for(let l=0;l<=cols;l++)A[i][l]=A[i][l]*u%q;
   for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){let t=A[k][j];for(let l=0;l<=cols;l++)A[k][l]=mod(A[k][l]-t*A[i][l],q);}
   i++;
  }
  const rem=A.slice(i);
  if(rem.some(r=>r.some(x=>x%p)))return false;
  return solvable(rem.map(r=>r.map(x=>x/p)),p,q/p,cols);
 }
 function oddvec(i,w,left,c,out){if(i===a.length){if(left===0)out.push([c.slice(),w]);return;}for(let k=0;k<=Math.min(a[i],left);k++){c[i]=k;oddvec(i+1,w+k*(2*i+1),left-k,c,out);}}
 function check(a){
  const key=a.join(','); if(seen.has(key))return;seen.add(key);
 totals++;
  if(Math.max(...a)>=n)return;
  if(!representative())return;
 
  const total=a.reduce((u,k,r)=>u+k*r,0)%m;
  function hit(r,left,s){if(left===0)return s%m===total;if(r>=m)return false;
  for(let i=0;i<=Math.min(left,a[r]);i++)if(hit(r+1,left-i,s+r*i))return true;return false;}
  if(hit(0,m-7,0))return;
  function half(r,left,s){if(left===0)return s%m===0;if(r>=m)return false;
  for(let i=0;i<=Math.max(0,Math.min(left,(a[r]-1)>>1));i++)if(half(r+1,left-i,s+r*i))return true;return false;}
  if(half(0,m,0))return;
  const rowsL=Object.fromEntries([n,n-2,n-4,n-6].map(L=>{
   const vals=[];oddvec(0,0,L,[],vals);
   const buckets=Array.from({length:n},()=>[]);
   for(const [c,v] of vals)buckets[v%n].push([c,v]);
   return [L,buckets];
  }));
  const odd0=rowsL[n][0];
  const split0=a.map((x,j)=>odd0.some(([c])=>c[j]>0&&c[j]<x));
  const oddMatrix=odd0.map(([c,v])=>[...c.map((x,j)=>split0[j]?x:Number(x>0)),-v/n]);
  const factors=({5:[[2,2],[5,5]],6:[[2,4],[3,3]],7:[[2,2],[7,7]],8:[[2,16]],9:[[2,2],[3,9]],10:[[2,4],[5,5]]}[m]);
  if(!factors.every(([p,q])=>solvable(oddMatrix,p,q,m)))return;
  residual++;
  for(let e=2;e<n;e+=2)for(let f=e;f<n;f+=2)for(let g=f;g<n;g+=2)for(let h=g;h<n;h+=2)for(let j=h;j<n;j+=2)for(let l=j;l<n;l+=2){
   let rows=[];const b=[e,f,g,h,j,l];
   for(let s=0;s<64;s++){
    const eq=[s&1,(s>>1)&1,(s>>2)&1,(s>>3)&1,(s>>4)&1,(s>>5)&1];
    const k=eq.reduce((u,v)=>u+v,0);
    const ev=b[0]*eq[0]+b[1]*eq[1]+b[2]*eq[2]+b[3]*eq[3]+b[4]*eq[4]+b[5]*eq[5];
    for(const [c,v] of rowsL[n-2*(k>>1)][mod(-ev,n)])rows.push([c,eq,(v+ev)/n]);
   }
   const split=a.map((x,j)=>rows.some(([c])=>c[j]>0&&c[j]<x));
   rows=rows.map(([c,eq,q])=>[...c.map((k,j)=>split[j]?k:Number(k>0)),...eq,-q]);
   if(factors.every(([p,q])=>solvable(rows,p,q,m+6)))throw Error(JSON.stringify({m,a,b}));
   tested++;
  }
 }
 function gen(i,left,budget){
   if(i===m-1){if(m>=9&&Math.min(left,m-7)>budget)return;a[i]=left;check(a);return;}
   for(let k=0;k<=left;k++){let cost=m>=9?Math.min(k,m-7):0;if(cost>budget)break;a[i]=k;gen(i+1,left-k,budget-cost);}
 }
 gen(0,L,2*m-9);
 function compositions(coords,k,f,j=0){
   if(j===coords.length-1){a[coords[j]]=k;f();a[coords[j]]=0;return;}
   for(let i=0;i<=k;i++){a[coords[j]]=i;compositions(coords,k-i,f,j+1);}a[coords[j]]=0;
 }
 const indices=[...Array(m).keys()];
 a.fill(0);
 if(m===9){for(let c=0;c<3;c++){const C=indices.filter(i=>i%3===c);for(const i of indices.filter(i=>i%3!==c)){a[i]=1;compositions(C,28,()=>check(a));a[i]=0;}}}
 if(m===10){
  for(let c=0;c<2;c++)compositions(indices.filter(i=>i%2===c),L,()=>check(a));
  for(let c=0;c<5;c++){
   const C=indices.filter(i=>i%5===c),D=indices.filter(i=>i%5!==c);
   compositions(C,30,()=>compositions(D,3,()=>check(a)));
   for(let d=c+1;d<5;d++)compositions(indices.filter(i=>i%5===c||i%5===d),L,()=>check(a));
  }
 }
 console.log({m,totals,residual,tested});
}
}

// Three-heavy profiles m=11,12
{
for(const m of [11,12]){
 const n=2*m,L=4*m-7;let totals=0,residual=0,tested=0;
 const a=Array(m).fill(0);
 const gcd=(x,y)=>y?gcd(y,x%y):x;
 const maps=[];
 if(true)for(let u=3;u<n;u+=2)if(gcd(u,n)===1){const a0=Array(m);for(let i=0;i<m;i++)a0[(u*i+(u-1)/2)%m]=i;maps.push(a0);}
 function representative(){for(const perm of maps){for(let i=0;i<m;i++){const x=a[perm[i]];if(x<a[i])return false;if(x>a[i])break;}}return true;}
 const mod=(z,q)=>((z%q)+q)%q;
 const inv=(a,q)=>{for(let x=1;x<q;x++)if(a*x%q===1)return x;return 0};
 function solvable(rows,p,q,cols){
  if(q===1)return true;
  if(p===2&&q>2){const P=Array(cols).fill(0);for(const r of rows){let mask=0;for(let j=0;j<=cols;j++)if(r[j]&1)mask|=1<<j;let v=mask;for(let j=0;j<cols&&v;j++)if((v>>j)&1){if(P[j])v^=P[j];else{P[j]=v;v=0;break;}}if(v===(1<<cols))return false;}}
  const A=rows.map(r=>r.map(x=>mod(x,q)));
  let i=0;
  for(let j=0;j<cols;j++){
   let k=i;while(k<A.length&&!inv(A[k][j],q))k++;
   if(k===A.length)continue;
   [A[i],A[k]]=[A[k],A[i]];let u=inv(A[i][j],q);
   for(let l=0;l<=cols;l++)A[i][l]=A[i][l]*u%q;
   for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){let t=A[k][j];for(let l=0;l<=cols;l++)A[k][l]=mod(A[k][l]-t*A[i][l],q);}
   i++;
  }
  const rem=A.slice(i);
  if(rem.some(r=>r.some(x=>x%p)))return false;
  return solvable(rem.map(r=>r.map(x=>x/p)),p,q/p,cols);
 }
 function oddvec(i,w,left,c,out){if(i===a.length){if(left===0)out.push([c.slice(),w]);return;}for(let k=0;k<=Math.min(a[i],left);k++){c[i]=k;oddvec(i+1,w+k*(2*i+1),left-k,c,out);}}
 function check(a){

 totals++;
  if(Math.max(...a)>=n)return;
  if(!representative())return;
  if(m===10&&(a.filter(v=>v>0).length!==3||a.some(v=>v>0&&v<m-6)))return;
  const total=a.reduce((u,k,r)=>u+k*r,0)%m;
  function hit(r,left,s){if(left===0)return s%m===total;if(r>=m)return false;
  for(let i=0;i<=Math.min(left,a[r]);i++)if(hit(r+1,left-i,s+r*i))return true;return false;}
  if(hit(0,m-7,0))return;
  function half(r,left,s){if(left===0)return s%m===0;if(r>=m)return false;
  for(let i=0;i<=Math.max(0,Math.min(left,(a[r]-1)>>1));i++)if(half(r+1,left-i,s+r*i))return true;return false;}
  if(half(0,m,0))return;
  const rowsL=Object.fromEntries([n,n-2,n-4,n-6].map(L=>{
   const vals=[];oddvec(0,0,L,[],vals);
   const buckets=Array.from({length:n},()=>[]);
   for(const [c,v] of vals)buckets[v%n].push([c,v]);
   return [L,buckets];
  }));
  const odd0=rowsL[n][0];
  const split0=a.map((x,j)=>odd0.some(([c])=>c[j]>0&&c[j]<x));
  const oddMatrix=odd0.map(([c,v])=>[...c.map((x,j)=>split0[j]?x:Number(x>0)),-v/n]);
  const factors=({5:[[2,2],[5,5]],6:[[2,4],[3,3]],7:[[2,2],[7,7]],8:[[2,16]],9:[[2,2],[3,9]],10:[[2,4],[5,5]],11:[[2,2],[11,11]],12:[[2,8],[3,3]]}[m]);
  if(!factors.every(([p,q])=>solvable(oddMatrix,p,q,m)))return;
  residual++;
  for(let e=2;e<n;e+=2)for(let f=e;f<n;f+=2)for(let g=f;g<n;g+=2)for(let h=g;h<n;h+=2)for(let j=h;j<n;j+=2)for(let l=j;l<n;l+=2){
   let rows=[];const b=[e,f,g,h,j,l];
   for(let s=0;s<64;s++){
    const eq=[s&1,(s>>1)&1,(s>>2)&1,(s>>3)&1,(s>>4)&1,(s>>5)&1];
    const k=eq.reduce((u,v)=>u+v,0);
    const ev=b[0]*eq[0]+b[1]*eq[1]+b[2]*eq[2]+b[3]*eq[3]+b[4]*eq[4]+b[5]*eq[5];
    for(const [c,v] of rowsL[n-2*(k>>1)][mod(-ev,n)])rows.push([c,eq,(v+ev)/n]);
   }
   const split=a.map((x,j)=>rows.some(([c])=>c[j]>0&&c[j]<x));
   rows=rows.map(([c,eq,q])=>[...c.map((k,j)=>split[j]?k:Number(k>0)),...eq,-q]);
   if(factors.every(([p,q])=>solvable(rows,p,q,m+6)))throw Error(JSON.stringify({m,a,b}));
   tested++;
  }
 }
 function gen(i,left,budget){
   if(i===m-1){if(m>=9&&Math.min(left,m-6)>budget)return;a[i]=left;check(a);return;}
   for(let k=0;k<=left;k++){let cost=m>=9?Math.min(k,m-6):0;if(cost>budget)break;a[i]=k;gen(i+1,left-k,budget-cost);}
 }
 for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)for(let k=j+1;k<m;k++){
  for(let out=-1;out<m;out++){
   if(out>=0&&(m===12||out===i||out===j||out===k))continue;
   if(out>=0)a[out]=1;const u=Number(out>=0);
   for(let x=m-7;x<n;x++)for(let y=m-7;y<n;y++){
    const z=L-u-x-y;if(z<m-7||z>=n)continue;
    a[i]=x;a[j]=y;a[k]=z;check(a);
   }
   a[i]=a[j]=a[k]=0;if(out>=0)a[out]=0;
  }
 }
 console.log({m,totals,residual,tested});
}
}

// Two-heavy endpoint check at m=11
{

let patterns=0, tested=0;
for(let m=11;m<12;m++)for(let j=0;j<=5;j++)for(let r=1;r<=6+j;r++){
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
}
