function check(maxN=6) {
 let cases=0,lCases=0,closedYes=0,lYes=0;
 const pc=x=>{let k=0;while(x){x&=x-1;k++}return k};
 for(let n=1;n<=maxN;n++){
  let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);
  let U=(1<<n)-1;
  for(let mask=0;mask<2**edges.length;mask++){
   const N=Array(n).fill(0);edges.forEach(([i,j],k)=>{if(mask>>k&1){N[i]|=1<<j;N[j]|=1<<i}});
   const C=N.map((v,i)=>v|1<<i), delta=Math.min(...N.map(pc));
   function maxSequence(P){
    let dp=new Uint8Array(1<<n), cover=new Uint32Array(1<<n);dp[0]=1;let best=0;
    for(let s=1;s<=U;s++){let b=s&-s;cover[s]=cover[s^b]|P[31-Math.clz32(b)]}
    for(let s=0;s<=U;s++)if(dp[s]){best=Math.max(best,pc(s));for(let i=0;i<n;i++)if(!(s>>i&1)&&(C[i]&~cover[s]))dp[s|1<<i]=1}
    return best;
   }
   function obstruction(q,S){
    for(let f=S;f;f=(f-1)&S){let valid=true;for(let i=0;i<n;i++){let d=pc(N[i]&f);if(f>>i&1?d<q:d===1){valid=false;break}}if(valid)return true}return false;
   }
   function criterion(q){return N.some((a,i)=>pc(a)===delta&&!obstruction(q,U&~C[i]))}
   function matchingCriterion(){
    if(n-delta===1)return true;
    for(let x=0;x<n;x++)if(pc(N[x])===delta)for(let y=x+1;y<n;y++)if(pc(N[y])===delta&&!(C[x]>>y&1)){
     let R=U&~(C[y]|1<<x),T=U&~(C[x]|1<<y);
     function count(r,t){if(!r)return 1;let b=r&-r,i=31-Math.clz32(b),k=0;for(let z=t&C[i];z;z&=z-1){k+=count(r^b,t^(z&-z));if(k>1)return 2}return k}
     if(count(R,T)===1)return true;
    } return false;
   }
   let a=maxSequence(C)===n-delta, b=criterion(1), c=matchingCriterion();if(a!==b||a!==c)throw Error(JSON.stringify({n,mask,a,b,c}));cases++;closedYes+=a;
   if(delta>0){let x=maxSequence(N)===n-delta+1,y=criterion(2);if(x!==y)throw Error(JSON.stringify({n,mask,x,y}));lCases++;lYes+=x;}
  }
 }
 return {cases,lCases,closedYes,lYes};
}
console.log(check());