// Independent exhaustive cross-check, node ResearchNotes/check-grundy-total-domination-equality.js
const pop = x => { let n=0; while(x){x &= x-1; n++;} return n; };
let total=0;
for(let n=2;n<=6;n++){
  let edges=[]; for(let a=0;a<n;a++) for(let b=a+1;b<n;b++) edges.push([a,b]);
  let tested=0, equals=0, distinctOnly=0;
  for(let e=0;e<(1<<edges.length);e++){
    let N=Array(n).fill(0);
    for(let i=0;i<edges.length;i++) if(e>>i&1){const [a,b]=edges[i]; N[a]|=1<<b; N[b]|=1<<a;}
    const d=Math.min(...N.map(pop)); if(!d) continue; tested++;
    const full=(1<<n)-1, dp=new Int8Array(1<<n); dp.fill(-100); dp[0]=0;
    for(let S=0;S<=full;S++) if(dp[S]>=0) for(let v=0;v<n;v++){
      const T=S|N[v]; if(T!==S) dp[T]=Math.max(dp[T],dp[S]+1);
    }
    const attained=dp[full]===n-d+1; if(attained) equals++;
    // Count perfect matchings independently, stopping after two.
    function matchingCount(R,C){
      if(!R) return 1;
      const r=R&-R, u=31-Math.clz32(r); let opts=N[u]&C, count=0;
      while(opts){
        const c=opts&-opts; opts^=c;
        count+=matchingCount(R^r,C^c); if(count>=2) return 2;
      }
      return count;
    }
    let diag=false, off=false;
    for(let x=0;x<n;x++) if(pop(N[x])===d) for(let y=0;y<n;y++)
      if(pop(N[y])===d&&!(N[x]>>y&1)){
        const R=full&~(N[y]|1<<x), C=full&~(N[x]|1<<y);
        if(matchingCount(R,C)===1){if(x===y)diag=true;else off=true;}
      }
    if(attained!==(diag||off)) throw Error(JSON.stringify({n,e,d,attained,diag,off}));
    if(!diag&&off) distinctOnly++;
  }
  total+=tested; console.log({n,tested,equals,distinctOnly});
}
console.log("All",total,"graphs agree.");
