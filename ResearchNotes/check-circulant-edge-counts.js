'use strict';
// Counts W_m up to label-preserving automorphisms for a fixed palette [k].
const assert=(x,msg)=>{if(!x)throw Error(msg)};
const divisors=n=>Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
function mu(n){let s=1;for(let p=2;p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0}return s}
const mod=(a,n)=>((a%n)+n)%n;
function lift(m,d,t,u,reflect){
 return Array.from({length:4*m},(_,e)=>{
  let i=e>>2,x=(e>>1)&1,y=e&1;
  let a=mod(reflect?t-i:i+d,m),b=mod(reflect?t-i-1:i+d+1,m);
  x^=(u>>a)&1;y^=(u>>b)&1;
  return reflect?4*b+2*y+x:4*a+2*x+y;
 });
}
function partitions4(){let out=[];function rec(a){if(a.length===4){out.push(a);return}
 for(let i=0;i<=Math.max(...a)+1;i++)rec([...a,i])}rec([0]);return out}
const P4=partitions4();
function falling(k,b){let r=1n;for(let i=0;i<b;i++)r*=BigInt(k-i);return r}
function flipMask(a){let mask=0;for(let v=0;v<4;v++)if(a.every((c,i)=>a[i^v]===c))mask|=1<<v;return mask}
function freeKernel(masks){
 let A=[[1,0],[0,1]];
 for(let mask of masks){let B=[[0,0],[0,0]];for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let h=0;h<2;h++)B[i][j]+=A[i][h]*((mask>>(2*h+j))&1);A=B.map(r=>r.map(x=>Math.min(2,x)))}
 return A[0][0]+A[1][1]===1
}
function powperm(p,d){let r=p.map((_,i)=>i);while(d--)r=r.map(i=>p[i]);return r}
const id=p=>p.every((v,i)=>i===v);
function countFixedFree(m,k,gens){
 // Traverse the block orbit, retaining the induced transport of four positions.
 const done=new Set,groups=[];
 for(let i=0;i<m;i++)if(!done.has(i)){
  let tr=new Map([[i,[0,1,2,3].map(j=>4*i+j)]]),q=[i];done.add(i);
  for(let h=0;h<q.length;h++)for(let g of gens){
   let t=tr.get(q[h]).map(e=>g[e]),b=t[0]>>2;
   if(!tr.has(b)){tr.set(b,t);done.add(b);q.push(b)}
  }
  let opt=new Map();
  for(let P of P4){
   let b=1+Math.max(...P),w=falling(k,b);if(w===0n)continue;
   let vals=Array(4*m).fill(-1);for(let t of tr.values())for(let j=0;j<4;j++)vals[t[j]]=P[j];
   if(gens.some(g=>q.some(i=>[0,1,2,3].some(j=>vals[4*i+j]!==vals[g[4*i+j]]))))continue;
   let masks=q.map(i=>flipMask(vals.slice(4*i,4*i+4))),s=masks.join(',');
   if(!opt.has(s))opt.set(s,{masks,w:0n});opt.get(s).w+=w;
  }
  groups.push({q,opt:[...opt.values()]});
 }
 let masks=Array(m),ans=0n;
 function rec(i,w){if(i===groups.length){if(freeKernel(masks))ans+=w;return}
  let {q,opt}=groups[i];for(let o of opt){q.forEach((j,t)=>masks[j]=o.masks[t]);rec(i+1,w*o.w)}
 }
 rec(0,1n);return ans;
}
function twin(m,k){
 let total=0n,nB=2**m;
 for(let d of divisors(m)){
  let us=[],a=0n,r=0n;
  for(let u=0;u<nB;u++){let g=lift(m,d,0,u,false);if(!id(powperm(g,m/d)))continue;us.push(g);a+=countFixedFree(m,k,[g])}
  for(let t=0;t<d;t++)for(let v=0;v<nB;v++){
   let h=lift(m,0,t,v,true);if(!id(powperm(h,2)))continue;
   for(let g of us)if(id(powperm(g.map(i=>h[i]),2)))r+=countFixedFree(m,k,[g,h])
  }
  assert(a%BigInt(nB)===0n&&r%BigInt(nB)===0n,'B quotient');
  total+=BigInt(mu(m/d))*(a-BigInt(m/d)*r);
 }
 let G=BigInt(2*m*nB);assert(total%G===0n,'orbit quotient');return total/G;
}
function bruteTwin(m,k){
 let gens=[];for(let t=0;t<m;t++)for(let u=0;u<2**m;u++)for(let f of [false,true]){
  let p=lift(m,t,t,u,f);if(!id(p))gens.push(p)
 }
 let a=Array(4*m).fill(0),z=0n;
 function rec(i){if(i===a.length){if(gens.every(p=>a.some((x,j)=>x!==a[p[j]])))z++;return}
  for(let c=0;c<k;c++){a[i]=c;rec(i+1)}
 }
 rec(0);return z/BigInt(2*m*2**m)
}
for(let k=1;k<=3;k++){let a=twin(3,k),b=bruteTwin(3,k);assert(a===b,'W3 '+k+' '+a+'/'+b);console.log({m:3,k,value:String(a)})}
for(let m=5;m<=6;m++)for(let k=1;k<=2;k++){let a=twin(m,k);console.log({m,k,value:String(a)})}

// Independent brute marks colorings fixed by at least one prime-order automorphism.
function prime(n){if(n<2)return false;for(let p=2;p*p<=n;p++)if(n%p===0)return false;return true}
function cycles(p){let seen=new Set,cs=[];for(let i=0;i<p.length;i++)if(!seen.has(i)){let c=[],j=i;do{seen.add(j);c.push(j);j=p[j]}while(j!==i);cs.push(c)}return cs}
function order(p){const gcd=(a,b)=>b?gcd(b,a%b):a;return cycles(p).reduce((s,c)=>s*c.length/gcd(s,c.length),1)}
function bruteBinary(group,M){
 let marked=new Uint8Array(2**M),uniq=new Map;
 for(let p of group)if(prime(order(p))){
  let masks=cycles(p).map(c=>c.reduce((a,i)=>a+2**i,0)).sort((a,b)=>a-b);uniq.set(masks.join(','),masks);
 }
 for(let masks of uniq.values()){
  function rec(j,s){if(j===masks.length){marked[s]=1;return}rec(j+1,s);rec(j+1,s+masks[j])}
  rec(0,0)
 }
 let bad=marked.reduce((a,b)=>a+b,0);
 return BigInt(2**M-bad)/BigInt(group.length)
}
for(let m of [3,5,6]){
 let G=[];for(let t=0;t<m;t++)for(let u=0;u<2**m;u++)for(let f of [false,true])G.push(lift(m,t,t,u,f));
 let a=bruteBinary(G,4*m),b=twin(m,2);assert(a===b,'binary W'+m);console.log({m,binary:String(a)})
}

// Arithmetic formula: Möbius inversion on cyclic translations and complements.
function gcd(a,b){return b?gcd(b,a%b):Math.abs(a)}
function affineData(n,a,b,L=[1,1],double=false){
 let gs=[a,b],paths=[],lookup=new Map,edges=[],lookupE=new Map;
 for(let i=0;i<2;i++)for(let x=0;x<n;x++){
  let y=(x+gs[i])%n;if(gs[i]*2===n&&x>y)continue;
  let row={x,y,L:L[i],copies:double&&i===1?2:1,idx:paths.length,g:i,offset:edges.length};paths.push(row);lookup.set(Math.min(x,y)*n+Math.max(x,y),row);
  for(let c=0;c<row.copies;c++)for(let j=0;j<L[i];j++)edges.push([row.idx,c,j]);
 }
 let H=[];for(let u=1;u<n;u++)if(gcd(u,n)===1&&gs.every((g,i)=>gs.some((h,j)=>L[i]===L[j]&&(mod(u*g,n)===h||mod(-u*g,n)===h))))H.push(u);
 function image(p,u,t){
  let x=mod(u*p.x+t,n),y=mod(u*p.y+t,n),q=lookup.get(Math.min(x,y)*n+Math.max(x,y));return [q,+(x!==q.x)];
 }
 function edgePerm(u,t,flips=0){
  return edges.map(([i,c,j])=>{let p=paths[i],[q,rev]=image(p,u,t);let cc=c;if(q.copies===2){let pairIndex=paths.slice(0,q.idx).filter(p=>p.copies===2).length;cc^=(flips>>pairIndex)&1}
  return q.offset+cc*q.L+(rev?q.L-1-j:j)})
 }
 return {paths,edges,H,image,edgePerm,group:H.flatMap(u=>Array.from({length:n},(_,t)=>[u,t])).flatMap(([u,t])=>Array.from({length:double?2**(n/2):1},(_,f)=>edgePerm(u,t,f)))}
}
function affine(n,a,b,L,k,double=false){
 const {paths,edges,H,image,edgePerm}=affineData(n,a,b,L,double);
 let subs=[];
 for(let mask=1;mask<2**H.length;mask++){
  let S=H.filter((_,i)=>(mask>>i)&1);if(!S.includes(1)||!S.every(u=>S.every(v=>S.includes(u*v%n))))continue;subs.push(S)
 }
 subs.sort((a,b)=>a.length-b.length);
 let mus=new Map;
 for(let S of subs){let x=S.length===1?1:-subs.filter(R=>R.length<S.length&&R.every(u=>S.includes(u))).reduce((s,R)=>s+mus.get(R),0);mus.set(S,x)}
 let total=0n;
 for(let S of subs){
  let w=mus.get(S);if(!w)continue;
  const shifts=new Map([[1,0]]),others=S.filter(u=>u!==1);
  function emit(){
   for(let u of S)for(let v of S)if(mod(shifts.get(u)+u*shifts.get(v),n)!==shifts.get(u*v%n))return;
   for(let e of divisors(n)){
    let mue=mu(e);if(!mue)continue;
    let P=S.flatMap(u=>Array.from({length:e},(_,j)=>[u,mod(shifts.get(u)+j*n/e,n)]));
    let count=1n;
    if(!double){
     let seen=new Set;for(let i=0;i<edges.length;i++)if(!seen.has(i)){count*=BigInt(k);for(let [u,t] of P)seen.add(edgePerm(u,t)[i])}
    }else{
     let seen=new Set;for(let p of paths)if(!seen.has(p.idx)){
      let rev=false;for(let [u,t] of P){let [q,r]=image(p,u,t);seen.add(q.idx);if(q.idx===p.idx&&r)rev=true}
      if(p.copies===1){count*=BigInt(k)**BigInt(rev?Math.ceil(p.L/2):p.L)}
      else{let Q=BigInt(k)**BigInt(p.L),R=BigInt(k)**BigInt(Math.ceil(p.L/2));count*=rev?R*(R-1n)/2n+(Q-R)/2n:Q*(Q-1n)/2n}
     }
    }
    total+=BigInt(w*mue)*count;
   }
  }
  function rec(i){if(i===others.length){emit();return}for(let t=0;t<n;t++){shifts.set(others[i],t);rec(i+1)}}
  rec(0)
 }
 let G=BigInt(n*H.length);assert(total%G===0n,'affine division');return total/G;
}
for(let [n,a,b,L,double] of [[7,1,2,[1,1],false],[8,1,2,[1,1],false],[8,1,4,[1,1],false],[4,1,2,[2,1],false],[5,1,2,[2,1],false],[4,1,2,[1,2],true],[6,1,3,[1,2],true],[7,1,2,[1,2],false],[12,1,3,[1,1],false],[12,2,3,[1,1],false]]){
 let D=affineData(n,a,b,L,double),f=affine(n,a,b,L,2,double),g=bruteBinary(D.group,D.edges.length);
 assert(f===g,'affine '+[n,a,b,L,double]+' '+f+'/'+g);console.log({n,a,b,L,double,answer:String(f)})
}


const perms=a=>a.length?a.flatMap((v,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[v,...p])):[[]];
const canon=p=>{let m=new Map;return p.map(v=>{if(!m.has(v))m.set(v,m.size);return m.get(v)})};
const join=(a,b)=>{let p=a.map((_,i)=>i),root=i=>{while(p[i]!==i)i=p[i];return i};for(let l of [a,b]){let seen=new Map;for(let i=0;i<l.length;i++){if(seen.has(l[i]))p[root(i)]=root(seen.get(l[i]));else seen.set(l[i],i)}}return canon(p.map((_,i)=>root(i)))};
const cyc=p=>{let c=Array(p.length).fill(-1);for(let i=0;i<p.length;i++)if(c[i]<0){let j=i;do{c[j]=i;j=p[j]}while(j!==i)}return canon(c)};
const key=a=>String.fromCharCode(...a),unkey=s=>Array.from(s,x=>x.charCodeAt(0));
const expected={K4:[0,-8,8,8,-9,0,1],K5:[0,0,-16,-20,30,30,-15,-10,0,0,1],
K33:[0,0,-24,8,36,-9,-12,0,0,1],
K44:[0,288,-24,-96,-366,24,-92,288,-23,72,-60,0,-12,0,0,0,1],
crown5:[0,0,16,60,-156,-120,90,80,80,0,-16,-10,-15,-10,0,0,0,0,0,0,1]};
for(let [name,r,kind] of [['K4',4,'clique'],['K5',5,'clique'],['K33',3,'bip'],['K44',4,'bip'],['crown5',5,'crown']]){
 let n=kind==='clique'?r:2*r,E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(kind==='clique'||(i<r&&j>=r&&(kind!=='crown'||j-r!==i)))E.push([i,j]);
 let ps=perms(Array.from({length:r},(_,i)=>i));let group=kind==='clique'?ps:ps.flatMap(p=>(kind==='crown'?[p]:ps).flatMap(q=>[p.concat(q.map(i=>i+r)),p.map(i=>i+r).concat(q)]));
 let em=new Map(E.map(([i,j],k)=>[i*n+j,k]));let G=group.map(p=>E.map(([i,j])=>{i=p[i];j=p[j];return em.get(Math.min(i,j)*n+Math.max(i,j))}));
 let parts=new Set(G.filter(p=>prime(order(p))).map(p=>key(cyc(p))));
 let m=new Map([[key(E.map((_,i)=>i)),1n]]);
 for(let s of parts){let next=new Map(m);for(let [a,c] of m){let j=key(join(unkey(a),unkey(s)));let v=(next.get(j)||0n)-c;if(v)next.set(j,v);else next.delete(j)}m=next}
 let coef=Array(E.length+1).fill(0n);for(let [a,c] of m)coef[new Set(a).size]+=c;
 assert(coef.every((x,i)=>x===BigInt(expected[name][i])),'polynomial '+name);
 let binary=coef.reduce((s,c,i)=>s+c*2n**BigInt(i),0n)/BigInt(G.length);
 assert(binary===bruteBinary(G,E.length),'finite binary '+name);console.log({name,binary:String(binary),primePartitions:parts.size});
}
