// Exhaust every ordered walk in section 12 with up to eight times.
// Check the two injections, step constraints and inverse, including paths on
// which the second reflection changes the final upper row.
const walkAudit=N=>{
let count=0,n1=0,n2=0,both=0,hit=0,deep=0;let maxq=0;
function fail(key,value){throw Error(key+" "+JSON.stringify(value))}
function component(A,d,id){
 let seen=new Set([id]),queue=[id];
 for(let node of queue){
   let t=node>>1,i=node&1,w=A[t],gap=w[i]-w[i+2]-d;
   if(!gap)fail("equal component",{A,d,id,node});
   let touch=Math.min(w[0],w[2]+d)<Math.max(w[1],w[3]+d);
   let inspect=(q)=>{
      if(q<0||q>=2*A.length||seen.has(q))return;
      let f=A[q>>1],j=q&1,s=f[j]-f[j+2]-d;
      if(!s)return;
      if(Math.sign(s)!=Math.sign(gap))fail("sign conflict",{A,d,id,node,q});
      seen.add(q);queue.push(q);
   };
   inspect(node-2);inspect(node+2);if(touch)inspect(node^1);
 }
 return seen;
}
function turn(A,d,S){for(let id of S){let w=A[id>>1],j=id&1;[w[j],w[j+2]]=[w[j+2]+d,w[j]-d];}}
function reflect(path,d,root,L){
 let A=path.map(w=>w.slice()),P=component(A,d,2*(A.length-1)+root);
 let a=P.has(2*L),b=P.has(2*L+1);
 if(a&&b)fail("two P at L",{path,d,root,L});
 let Q=(a||b)?component(A,-d,2*L+(a?1:0)):new Set();
 if(Q.size)both++;for(let t of Q)if(P.has(t))fail("overlap",{path,d,root,L});
 if(Q.has(2*A.length-2))hit++;
 turn(A,d,P);turn(A,-d,Q);return A;
}
function test(P,L,p,q,r,d){
 let z=P[P.length-1],g=reflect(P,d,r,L);
 if(JSON.stringify(reflect(g,d,r,L))!=JSON.stringify(P))fail("reversal",{P,L,p,q,r,d,g});
 for(let t=1;t<g.length;t++){
   let w=g[t],f=g[t-1];if(w[0]<w[1]||w[2]<w[3])fail("partition",{P,L,p,q,r,d,g,t});
   let s=w.map((u,i)=>u-f[i]);let a=s[0]+s[1],b=s[2]+s[3];
   if(s.some(u=>u!==0&&u!==1)||(t<=L?a!=1||b!=1:a+b!==(t<=L+q?1:3)))fail("transition",{P,L,p,q,r,d,g,t});
 }
 let w=g[g.length-1];
 if(!r&&(w[0]!=z[1]||w[1]!=z[1]||w[3]!=z[3]||w[2]!=z[0]-d))fail("top end",{P,L,p,q,r,d,g});
 if(r&&(w[1]!=z[1]-1||w[3]!=z[3]+1||w[0]<=w[1]||w[2]<w[3]))fail("bottom end",{P,L,p,q,r,d,g});
}
function dfs(A,L,p,q){
 let t=A.length-1,w=A[t];if(t==L+p+q){
   count++;
   if(w[1]>w[3]&&w[0]>w[1]&&w[2]==w[3]){test(A,L,p,q,0,w[1]-w[3]);n1++;}
   if(w[1]>=w[3]+2&&w[2]>w[3]){test(A,L,p,q,1,w[1]-w[3]-1);n2++;}
   return;
 }
 let masks=t<L?[5,6,9,10]:(t<L+q?[1,2,4,8]:[14,13,11,7]);
 for(let m of masks){let z=w.map((u,j)=>u+(m>>j&1));if(z[0]<z[1]||z[2]<z[3])continue;A.push(z);dfs(A,L,p,q);A.pop();}
}
for(let n=0;n<=N;n++)for(let p=0;p<=n;p++)for(let q=0;q<=n-p;q++)dfs([[0,0,0,0]],n-p-q,p,q);
return {count,n1,n2,both,hit}
};
console.log(walkAudit(8));
