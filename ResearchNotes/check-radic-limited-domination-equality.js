// Independent check of the structural test vs. all admissible subsets on labeled graphs up to six vertices.
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const bits=mask=>{let a=[];while(mask){let b=mask&-mask;mask^=b;a.push(31-Math.clz32(b))}return a};
function brute(N,q){let n=N.length,F=(1<<n)-1;for(let S=0;S<=F;S++)if(pop(S)>q&&bits(S).every(v=>N[v]&~S)&&bits(F^S).every(v=>pop(N[v]&S)<=q))return false;return true}
function remove(N,v){return N.filter((_,i)=>i!==v).map(m=>(m&((1<<v)-1))|((m>>(v+1))<<v))}
function rule(N,q){
 let n=N.length,F=(1<<n)-1;if(!n||!q)return true;
 for(let i=0;i<n;i++)if(!N[i])return rule(remove(N,i),q);
 for(let i=0;i<n;i++)if(pop(N[i])===n-1)return rule(remove(N,i),q-1);
 const d=Math.min(...N.map(pop)),D=Math.max(...N.map(pop));
 if(D<=q){
  let E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(N[a]>>b&1)E.push([a,b]);
  let A=new Uint8Array(n);
  function rec(i,k,S){
   if(k===q+1){for(const [a,b]of S)if(A[a]>1&&A[b]>1)return false;return true;}
   if(E.length-i<q+1-k)return false;
   for(let j=i;j<E.length;j++){let[a,b]=E[j];A[a]++;A[b]++;S.push(E[j]);let r=rec(j+1,k+1,S);S.pop();A[a]--;A[b]--;if(r)return true}return false;
  }
  return !rec(0,0,[]);
 }
 if(d<=q)return false;
 for(let S=0;S<=F;S++)if(pop(S)===q+1){let common=F;for(let v of bits(S))common&=N[v];if(!common)return false}
 for(let Q=0;Q<=F;Q++)if(pop(Q)===q&&bits(Q).every(v=>(N[v]&Q)===(Q^(1<<v)))){
  let W=F;for(let v of bits(Q))W&=N[v];
  let rem=W,comp=[];
  while(rem){let C=rem&-rem,old=0;while(C!==old){old=C;for(let v of bits(C))C|=N[v]&W}comp.push(C);rem&=~C}
  if(comp.length<=1)continue;
  for(let C of comp){let M=C|Q,old=0;while(M!==old){old=M;for(let v of bits(F&~M))if(pop(N[v]&M)>q)M|=1<<v}
   if(!bits(M).some(v=>(N[v]&~M)===0))return false;
  }
 }
 return true;
}
let total=0;
for(let n=3;n<=6;n++){
 let E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)E.push([a,b]);
 let tested=0,eq=0;
 for(let e=0;e<1<<E.length;e++){
  let N=Array(n).fill(0);for(let i=0;i<E.length;i++)if(e>>i&1){let[a,b]=E[i];N[a]|=1<<b;N[b]|=1<<a}
  let d=Math.min(...N.map(pop)),D=Math.max(...N.map(pop));
  for(let q=Math.max(1,d);q<D;q++){tested++;let b=brute(N,q),r=rule(N,q);if(b)eq++;if(r!==b)throw Error(JSON.stringify({n,e,q,b,r}));}
 }
 total+=tested;console.log({n,tested,eq});
}
console.log("All",total,"graph-parameter pairs agree.");
