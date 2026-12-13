function rank(n,t,k){const prime=1009,full=1<<n,piv=new Map(),cols=[];
for(let m=0;m<full*full;m++){let x=m,c=0;while(x){c++;x&=x-1}if(c===k)cols.push(m)}
const idx=new Map(cols.map((v,i)=>[v,i]));
function add(edges){
 const row=new Int16Array(cols.length);
 for(let s=0;s<(1<<k);s++){let m=0,z=1;for(let i=0;i<k;i++){let [a,b]=edges[i];if((s>>i)&1){m|=1<<(n+b);z=-z}else m|=1<<a}row[idx.get(m)]=z===1?1:prime-1}
 for(let j=0;j<row.length;j++)if(row[j]){
  const r=piv.get(j);if(r){let c=row[j];for(let h=j;h<r.length;h++){let v=(row[h]-c*r[h])%prime;row[h]=v<0?v+prime:v}}
  else {let a=1;while(a*row[j]%prime!==1)a++;for(let h=j;h<row.length;h++)row[h]=a*row[h]%prime;piv.set(j,row);return}
 }
}
function recurse(i,m,edges){if(edges.length===k){add(edges);return}if(n-i+edges.length<k)return;recurse(i+1,m,edges);
for(let b=0;b<n;b++)if(!(m&(1<<b))&&!(i===b&&i<t))recurse(i+1,m|(1<<b),[...edges,[i,b]]);
}
recurse(0,0,[]);return piv.size}
for(const e of [[4,4,3],[5,5,4],[6,6,5],[4,4,4],[5,5,5],[6,6,6]]) console.log(e.join(' '),rank(...e));

// Assert exact expected ranks where an analytic upper bound is available.
const assert = require('node:assert/strict');
const choose = (n,k) => { if(k<0||k>n)return 0; let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return a; };
for(let m=3;m<=6;m++) for(let t=0;t<=m;t++){
  const lower=rank(m,t,m-1), top=rank(m,t,m);
  assert.equal(lower,choose(2*m,m-1)-choose(2*m,m-2));
  assert.equal(top,choose(2*m,m)-choose(2*m,m-1)-t-Number(m===4 && t===4));
  console.log('PASS',m,t,lower,top);
}
