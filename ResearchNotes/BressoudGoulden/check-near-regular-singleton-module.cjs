'use strict';
const A=require('node:assert/strict');
const Q=(f,w,h=1)=>{const g=Array(f.length+h*(w-1)).fill(0n);for(let i=0;i<f.length;i++)for(let j=0;j<w;j++)g[i+h*j]+=f[i];return g;};
const sum=(f,g,s=0)=>{for(let i=0;i<g.length;i++) f[i+s]=(f[i+s]??0n)+g[i];};
function widths(s,h){let f=[1n];for(let j=1;j<=s;j++) f=Q(f,2*j-(j<=h?1:0));return f;}
function direct(r,wins,root) {
  const n=wins.length, lim=1<<n, sz=[0], deg=[0], dp=[[1n]];
  for(let S=1;S<lim;S++){
    const bit=S&-S,i=31-Math.clz32(bit),U=S^bit,a=i===root?1:2;
    sz[S]=sz[U]+a;deg[S]=deg[U]+a*sz[U];const f=dp[S]=Array(deg[S]+1).fill(0n);
    for(let T=S;T;T&=T-1){
      const b=T&-T,v=31-Math.clz32(b),V=S^b;
      sum(f,v===root?dp[V]:Q(dp[V],sz[S]-1),sz[V&wins[v]]);
    }
  }
  return dp[lim-1];
}
let seed=314159265;
function draw(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>30)&1;}
let checks=0;
for(let r=3;r<=10;r++)for(let t=0;t<12;t++){
  const m=r-1,x=r,a=m,wins=Array(r+1).fill(0);
  for(let i=0;i<m;i++)for(let j=i+1;j<m;j++){if(draw())wins[i]|=1<<j;else wins[j]|=1<<i;}
  const z=[[1n]],lim=1<<m;
  for(let S=1;S<lim;S++){
    const f=z[S]=[];
    for(let T=S;T;T&=T-1){const b=T&-T,i=31-Math.clz32(b),U=S^b;let n=0;for(let B=U&wins[i];B;B&=B-1)n++;sum(f,z[U],n);}
    for(let j=0;j<f.length;j++)f[j]??=0n;
  }
  const H=Array(r*r+r).fill(0n);
  sum(H,Q(widths(r,r),2*r-2),2);
  for(let h=0;h<=m;h++)sum(H,Q(widths(m,h),3),m+h);
  const R=Q(H,r,2), f=Array(2*r*r+1).fill(0n);
  for(let i=0;i<z[lim-1].length;i++)if(z[lim-1][i])sum(f,R.map(c=>c*z[lim-1][i]),2*i);
  wins[x]|=1<<a;
  for(let i=0;i<m;i++){wins[a]|=1<<i;wins[i]|=1<<x;}
  A.deepEqual(f,direct(r,wins,x));checks++;
}
console.log(JSON.stringify({moduleIdentityChecks:checks}));
