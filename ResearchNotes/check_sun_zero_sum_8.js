// Sun Conjecture 1.1(i), exact modulus-eight check.
// No floating-point rank calculations or external dependencies.
function explore(){
 const N=8,K=N-1;
 let reviewed=0,bad=0,byParity=new Array(2*N).fill(0),minEquations=1e9;
 const prof=new Array(K).fill(0),target=new Array(K).fill(0);
 function consistency(A,width,m){
   for(let j=0;j<width;j++){
     const i=A.findIndex(row=>row[j]%2);
     if(i<0)continue;
     const pivot=A.splice(i,1)[0];
     const inv=pivot[j]%m; // odd residues self-inverse mod 2,4,8
     for(const row of A){
       const f=(row[j]*inv)%m;
       if(f) for(let k=0;k<=width;k++)row[k]=(row[k]-f*pivot[k])&(m-1);
     }
   }
   if(A.some(row=>row[width]%2))return false;
   if(m===2)return true;
   return consistency(A.map(row=>row.map(v=>v>>1)),width,m>>1);
 }
 function check(){
   const good=[]; let split=0;
   const rem=new Array(K+1).fill(0);
   for(let j=K-1;j>=0;j--)rem[j]=rem[j+1]+prof[j];
   function pick(j,k,sum,mask){
     if(j===K){
       if(k===0&&sum%N===0){good.push([...target,(-sum/N)&(N-1)]);split|=mask;}
       return;
     }
     for(let u=Math.max(0,k-rem[j+1]);u<=Math.min(k,prof[j]);u++){
       target[j]=u;pick(j+1,k-u,sum+(j+1)*u,mask|((u>0&&u<prof[j])?1<<j:0));
     }
   }
   pick(0,N,0,0);pick(0,N+1,0,0);
   minEquations=Math.min(good.length,minEquations);
   for(const row of good)for(let j=0;j<K;j++)if(!(split&(1<<j)))row[j]=+(row[j]>0);
   reviewed++;byParity[prof[0]+prof[2]+prof[4]+prof[6]]++;
   if(consistency(good,K,N)){bad++;if(bad===1)console.log({badProfile:[...prof]});}
 }
 function recurse(j,k){if(j===K-1){prof[j]=k;check();return;}
 for(let m=0;m<=k;m++){prof[j]=m;recurse(j+1,k-m);}}
 recurse(0,2*N-1);
 return {reviewed,bad,minEquations,byParity};
}
const result = explore();
console.log(result);
if (result.reviewed !== 54264 || result.bad !== 0) process.exitCode = 1;
