#!/usr/bin/env node
function mul(a,b){const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
function gen(g){const m=g.length,a=Array(m+g.filter(x=>x>0).length+1).fill(0n);
const product=(i=-1,j=-1)=>g.reduce((p,x,k)=>k!==i&&k!==j&&x>0?mul(p,[BigInt(x),1n]):p,[1n]);
const P=product();function add(k,p,w=1n){for(let i=0;i<p.length;i++)a[k+i]+=w*p[i]}
add(m,P);
for(let i=0;i<m;i++)if(g[i]!==0&&g[(i+1)%m]===0){
 let L=1;while(g[(i+L+1)%m]===0)L++;
 for(let t=1;t<=L;t++)add(m-t,P,BigInt(L-t+1));
 const j=(i+L+1)%m;
 if(g[i]>0&&g[j]>0)add(m-L,product(i,j),-BigInt(g[i]*g[j]));
}
return a}
function direct(g){const m=g.length,E=Array(m).fill(0);function edge(i,j){E[i]|=1<<j;E[j]|=1<<i}
for(let i=0;i<m;i++)edge(i,(i+1)%m);
for(let i=0;i<m;i++)if(g[i]>0)for(let j=0;j<g[i];j++){let k=E.length;E.push(0);edge(i,k);}
const p=Array(E.length+1).fill(0n);
for(let S=1;S<1<<E.length;S++){
 let z=S&-S;
 for(;;){let u=z;for(let t=z;t;t&=t-1)u|=E[31-Math.clz32(t&-t)]&S;if(u===z)break;z=u;}
 if(z!==S)continue;
 for(;;){let u=z;for(let t=z;t;t&=t-1){let w=E[31-Math.clz32(t&-t)]&~z;if((w&(w-1))===0)u|=w;}if(u===z)break;z=u;}
 if(z===(1<<E.length)-1)p[S.toString(2).replace(/0/g,"").length]++;
}return p}
let test=0;
for(let m=3;m<=7;m++){let g=Array(m).fill(0);function f(i,s,n){
 if(n>12)return;
 if(i===m){if(s<2)return;let a=gen(g),b=direct(g).slice(n-m-s);if(a.length!==b.length||a.some((x,i)=>x!==b[i]))throw Error(g);let down=false;for(let j=1;j<a.length;j++){if(a[j]<a[j-1])down=true;else if(down&&a[j]>a[j-1])throw Error("valley "+g);}test++;return;}
 for(let x of [0,2,3]){g[i]=x;f(i+1,s+!!x,n+x);}
}f(0,0,m)}
console.log({tested:test});
