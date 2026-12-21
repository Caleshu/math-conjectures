// Independent decorated-base automorphism enumeration for Slimani's threshold.
// Run: node ResearchNotes/check-circulant-edge-threshold.js
const assert=require('node:assert/strict');
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let tests=0,aut=0;
for(let n=4;n<=14;n++)for(let a=1;a<=n/2;a++)for(let b=a+1;b<=n/2;b++){
 if(gcd(gcd(n,a),b)>1)continue;
 for(const [L1,L2] of [[1,1],[2,1],[3,1],[4,1],[1,2],[1,3],[1,4]]){
  const L=[L1,L2],gs=[a,b],p=[1,b*2===n&&L2>1?2:1];
  const mod=x=>((x%n)+n)%n;
  const label=(x,y)=>{let g=gs.findIndex(g=>mod(x-y)===g||mod(y-x)===g);return g<0?0:(L1===L2?1:g+1)};
  const E=[],map=new Map();
  for(let g=0;g<2;g++)for(let x=0;x<n;x++){
   let y=mod(x+gs[g]);if(gs[g]*2===n&&x>y)continue;
   map.set([Math.min(x,y),Math.max(x,y)].join(','),E.length);E.push([x,y,g]);
  }
  let M=E.reduce((s,[x,y,g])=>s+L[g]*p[g],0),f=Array(n).fill(-1),used=new Set(),max=0,cnt=0;
  // Follow actual path-block cycles, tracking whether their composite reverses.
  // For two parallel paths the maximum is attained by returning each path to itself.
  function evaluate(){
   cnt++;if(f.every((x,i)=>x===i))return;
   let seen=new Set(),num=0;
   for(let i=0;i<E.length;i++)if(!seen.has(i)){
    let cur=i,flip=0;
    do{
     seen.add(cur);let [x,y]=E[cur],z=f[x],w=f[y];
     cur=map.get([Math.min(z,w),Math.max(z,w)].join(','));
     flip^=+(E[cur][0]!==z);
    }while(cur!==i);
    let g=E[i][2];num+=p[g]*(flip?Math.ceil(L[g]/2):L[g]);
   }
   max=Math.max(max,num);
  }
  function scan(i){
   if(i===n){evaluate();return}
   for(let y=0;y<n;y++)if(!used.has(y)&&f.every((x,j)=>x<0||label(i,j)===label(y,x))){
    f[i]=y;used.add(y);scan(i+1);used.delete(y);f[i]=-1;
   }
  }
  scan(0);aut+=cnt;
  if(p[1]===2)max=Math.max(max,M-L2);
  let theta;
  if(L1===1&&L2===1){
   if(n===4||n===5)theta=n*(n-1)/2-n+3;
   else if(n===6&&a===1&&b===3)theta=7;
   else if(n===8&&a+b===4)theta=13;
   else if(n===10&&gs.every(x=>x%2===1)&&b!==5)theta=14;
   else if(a+b===n/2)theta=2*n-3;
  }
  if(theta===undefined){
   let D=gcd(n,2),r=gs.map(g=>g*2===n?1:2),F=0;
   for(let t=0;t<D;t++)F=Math.max(F,D/2*gs.reduce((s,g,i)=>s+r[i]*p[i]*(L[i]*+(2*g===n&&t===0)+(L[i]%2)*+(t===g%D)),0));
   if(2*b===n)F=Math.max(F,n/2*p[1]*(L2%2));
   if(2*b!==n)for(let u=1;u<n;u++)if(gcd(n,u)===1)for(let j=0;j<2;j++)
    if(mod(u*gs[j])===gs[j]&&mod(u*gs[1-j])===mod(-gs[1-j])){
     let d=gcd(n,u-1);F=Math.max(F,d*(L[j]+(L[1-j]%2)*+(gs[1-j]%d===0)));
    }
   theta=1+Math.max((M+F)/2,p[1]===2?M-L2:0);
  }
  tests++;assert.equal(theta,max+1,JSON.stringify({n,a,b,L,theta,actual:max+1,cnt}));
 }
}
console.log({tests,baseAutomorphisms:aut});
