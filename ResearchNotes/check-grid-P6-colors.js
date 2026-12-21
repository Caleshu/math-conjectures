'use strict';
let cases=0,components=0,maxdiam=0;
for(let q=3;q<=30;q++){
 const N=4*q*q,enc=(a,p,b,r)=>(((p*2+r)*q+a)*q+b),adj=Array.from({length:N},()=>[]),c=Array(N);
 for(let p=0;p<2;p++)for(let r=0;r<2;r++)for(let a=0;a<q;a++)for(let b=0;b<q;b++){
  let u=enc(a,p,b,r);c[u]=a===b?q:(p===r?a:b);
  for(let x=0;x<q;x++){if(x!==a)adj[u].push(enc(x,1-p,b,r));if(x!==b)adj[u].push(enc(a,p,x,1-r))}
 }
 if(adj.some((ns,u)=>ns.some(v=>c[u]===c[v])))throw Error('improper q='+q);
 for(let a=0;a<=q;a++)for(let b=a+1;b<=q;b++){
  cases++;let seen=new Set;
  function bfs(u){let dist=new Map([[u,0]]),queue=[u],sum=0,f=u;
   for(let j=0;j<queue.length;j++){let v=queue[j];seen.add(v);if(dist.get(v)>dist.get(f))f=v;
    for(let w of adj[v])if(c[w]===a||c[w]===b){sum++;if(!dist.has(w)){dist.set(w,dist.get(v)+1);queue.push(w)}}}
   return {f,sum,len:queue.length,rad:dist.get(f)}
  }
  for(let u=0;u<N;u++)if((c[u]===a||c[u]===b)&&!seen.has(u)){
   components++;let x=bfs(u);if(x.sum!==2*(x.len-1))throw Error('cycle q='+q);
   let diam=bfs(x.f).rad;maxdiam=Math.max(maxdiam,diam);
   if(diam>(b===q?4:2))throw Error('diameter q='+q)
  }
 }
}
console.log({cases,components,maxdiam});