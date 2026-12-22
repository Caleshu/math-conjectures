// Requires nauty geng on PATH; node ResearchNotes/check-cubic-grundy-total-domination.js
const {execFileSync}=require("child_process");
const expect={4:["C~"],6:[],8:["G?zTb_"],10:[],12:["K??FEb_F?wD_"],14:[]};
const expectedCounts={4:1,6:2,8:5,10:19,12:85,14:509};
function grundy(n,N){
 const F=(1<<n)-1,dp=new Int8Array(F+1);dp.fill(-1);dp[0]=0;
 for(let s=0;s<F;s++)if(dp[s]>=0)for(const nb of N){
  let t=s|nb;if(t!==s)dp[t]=Math.max(dp[t],dp[s]+1);
 }
 return dp[F];
}
let total=0;
for(let n=4;n<=14;n+=2){
 const data=execFileSync("geng",["-q","-c","-d3","-D3",String(n)],{encoding:"utf8"}).trim().split(/\n/);
 const equalities=[];
 for(const g of data){
  if(g.charCodeAt(0)-63!==n)throw Error("Unexpected graph6 order");
  const N=Array(n).fill(0);let pos=0;
  for(let b=1;b<n;b++)for(let a=0;a<b;a++){
   const bit=(g.charCodeAt(1+Math.floor(pos/6))-63)>>(5-pos%6)&1;pos++;
   if(bit){N[a]|=1<<b;N[b]|=1<<a;}
  }
  if(grundy(n,N)===n/2)equalities.push(g);
 }
 if(data.length!==expectedCounts[n]||equalities.length!==expect[n].length)throw Error("Mismatch at "+n);
 total+=data.length;console.log({n,tested:data.length,equalities});
}
const N=Array(12).fill(0);
function add(a,b){N[a]|=1<<b;N[b]|=1<<a;}
for(let offset of [0,6])for(let a=0;a<3;a++)for(let b=3;b<6;b++)if(a!==0||b!==3)add(a+offset,b+offset);
add(0,9);add(6,3);
if(grundy(12,N)!==6)throw Error("Explicit switched graph mismatch");
console.log("All",total,"graphs agree; explicit switched graph has value 6.");
