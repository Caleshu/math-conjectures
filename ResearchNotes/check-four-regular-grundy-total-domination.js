// Requires nauty geng on PATH. Run: node ResearchNotes/check-four-regular-grundy-total-domination.js
const {execFileSync}=require("child_process");
let total=0;
for(let n of [6,9,12]){
 const data=execFileSync("geng",["-q","-c","-d4","-D4",String(n)],{encoding:"utf8"}).trim().split(/\n/);
 const equalities=[];
 for(const g of data){
  if(g.charCodeAt(0)-63!==n)throw Error("Invalid graph6 order");
  let N=Array(n).fill(0),pos=0;
  for(let b=1;b<n;b++)for(let a=0;a<b;a++){
   let bit=(g.charCodeAt(1+Math.floor(pos/6))-63)>>(5-pos%6)&1;pos++;
   if(bit){N[a]|=1<<b;N[b]|=1<<a;}
  }
  const F=(1<<n)-1,dp=new Int8Array(F+1);dp.fill(-1);dp[0]=0;
  for(let s=0;s<F;s++)if(dp[s]>=0)for(const nb of N){let t=s|nb;if(t!==s)dp[t]=Math.max(dp[t],dp[s]+1);}
  if(dp[F]===n/3)equalities.push(g);
 }
 if(data.length!==({6:1,9:16,12:1544}[n])||equalities.length!==({6:1,9:0,12:1}[n]))throw Error("Mismatch");
 total+=data.length;console.log({n,tested:data.length,equalities});
}
console.log("All",total,"graphs agree.");
