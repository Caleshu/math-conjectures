const out=[];
const maxR=Number(process.argv[2]??7);
if(!Number.isInteger(maxR)||maxR<0||maxR>7)throw new RangeError('ordinary order must be between 0 and 7');
for(let r=0;r<=maxR;r++){
 const n=r+1, c=r*r, e=n*(n-1)/2;
 const ix=Array.from({length:n},()=>Array(n).fill(-1));let eno=0;
 for(let i=0;i<n;i++) for(let j=i+1;j<n;j++) ix[i][j]=ix[j][i]=eno++;
 const ps=[];
 function perm(p,rest){if(rest.length===0){ps.push([p]);}else for(const x of rest)perm([...p,x],rest.filter(y=>y!==x));}
 perm([],Array.from({length:r},(_,i)=>i));
 const oi=[];
 for(let i=0;i<r;i++)for(let j=i+1;j<r;j++)oi.push([i,j]);
 const lookup=ps.map(([p])=>oi.map(([i,j])=>[1<<ix[p[i]][p[j]],p[i]>p[j]]));
 // Cover all ordinary masks by relabeling the least remaining representative.
 const orbitSeen=new Set(), reps=[];
 for(let a=0;a<1<<oi.length;a++){
   // Convert compact ordinary-bit mask to full edge-bit mask.
   let m=0; for(let k=0;k<oi.length;k++)if(a&(1<<k))m|=1<<ix[oi[k][0]][oi[k][1]];
   if(orbitSeen.has(m))continue;
   reps.push(m);
   for(const map of lookup){let b=0;for(let k=0;k<map.length;k++)if(Boolean(a&(1<<k))!==map[k][1])b|=map[k][0]; orbitSeen.add(b);}
 }
 const limit=1<<n, weight=Array(limit).fill(0), degree=Array(limit).fill(0);
 for(let S=1;S<limit;S++){
   const bit=S&-S, A=S^bit, multiplicity=bit===(1<<r)?1:2;
   weight[S]=weight[A]+multiplicity;
   degree[S]=degree[A]+multiplicity*weight[A];
 }
 let core=0,fail=0,example=null,nonUni=0, compatFail=0, gapEx=null;
 if(orbitSeen.size!==2**oi.length)throw new Error('ordinary orbit coverage');
 for(const rep of reps)for(let imask=0;imask<1<<r;imask++){
   let m=rep;for(let i=0;i<r;i++)if(imask&(1<<i))m|=1<<ix[i][r];
   const arc=(a,b)=>(((m>>ix[a][b])&1)!==(a>b?1:0))?0:1;
   function reaches(inv){let set=1<<r; for(let k=0;k<n;k++)for(let a=0;a<n;a++)if((set>>a)&1)for(let b=0;b<n;b++)if(a!==b&& (inv?arc(b,a):arc(a,b)))set|=1<<b;return set===(1<<n)-1;}
   if(!reaches(false)||!reaches(true))continue;
   core++;
   const wins=Array(n).fill(0);
   for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j&&arc(i,j))wins[i]|=1<<j;
   const dp=[[1]];
   for(let S=1;S<limit;S++){
     const coeff=dp[S]=Array(degree[S]+1).fill(0);
     for(let bits=S;bits;bits&=bits-1){
       const bit=bits&-bits, v=31-Math.clz32(bit), A=S^bit, d=weight[A&wins[v]];
       const width=v===r?1:weight[S]-1, prev=dp[A];
       let sliding=0;
       for(let j=0;j<prev.length+width-1;j++){
         sliding+=(prev[j]||0)-(prev[j-width]||0);
         coeff[j+d]+=sliding;
       }
     }
   }
   const f=dp[limit-1];
   let words=1; for(let i=1;i<=2*r+1;i++)words*=i; words/=2**r;
   if(!Number.isSafeInteger(words)||f.reduce((a,b)=>a+b,0)!==words)throw new Error('coefficient mass');
   // Independent direct enumeration of the pair-score on actual words for small cores.
   if(n<=5){
     const direct=Array(2*c+1).fill(0), left=Array(n).fill(2), word=[];
     left[r]=1;
     function visit(){
       if(word.length===2*r+1){
         let score=0;
         for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){
           let prev=-1,j=0;
           for(const letter of word)if(letter===a||letter===b){
             if(j&&letter!==prev&&arc(letter,prev))score+=j;
             prev=letter;j++;
           }
         }
         direct[score]++;return;
       }
       for(let v=0;v<n;v++)if(left[v]){left[v]--;word.push(v);visit();word.pop();left[v]++;}
     }
     visit(); if(f.some((x,i)=>x!==direct[i]))throw new Error('word replay failed');
   }
   let bad=false, falling=false;
   for(let u=0;u<f.length;u++){
     if(u>0){if(f[u]<f[u-1])falling=true;else if(f[u]>f[u-1]&&falling)nonUni++;}
     for(let v=u+1;v<f.length;v++)if((u+v<2*c&&f[v]<f[u])||(u+v>2*c&&f[v]>f[u])){bad=true;example??={m,u,v,a:f[u],b:f[v]};}
   }
   fail+=+bad;
   const minNeg=[Infinity,Infinity],maxPos=[-Infinity,-Infinity];
   for(let s=0;s<=4*c;s++)for(let u=Math.min(0,s-2*c);2*u<s;u++){
      const v=s-u; if(u<0&&v>2*c)continue;
      const d=(f[v]||0)-(f[u]||0),p=s%2;
      if(d<0)minNeg[p]=Math.min(minNeg[p],s);
      if(d>0)maxPos[p]=Math.max(maxPos[p],s);
   }
   if(minNeg.some((v,i)=>v<maxPos[i])){compatFail++;gapEx??={m,minNeg,maxPos};}
 }
 out.push({n,ordinaryReps:reps.length,core,fail,example,nonUni,compatFail,gapEx});console.log(JSON.stringify(out.at(-1)));
}
if(out.some(({compatFail,nonUni})=>nonUni||compatFail))process.exitCode=1;
