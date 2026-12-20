// Exact completely mobile search for the small double chains. Uses shortest-path
// distances also when diameter is greater than two.
function solve(n,minH,p){
 const M=10000000,pts=Array.from({length:p},(_,i)=>[2*i,M+4*i*i]).concat(Array.from({length:n-p},(_,i)=>[2*i+1,-M-(2*i+1)**2]));
 const orient=(a,b,c)=>{const [x,y]=pts[a],[u,v]=pts[b],[r,s]=pts[c];return Math.sign((u-x)*(s-y)-(v-y)*(r-x));};
 const seg=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)seg.push([i,j]);
 const N=seg.length, bit=i=>1n<<BigInt(i), full=bit(N)-1n;
 const disjoint=(i,j)=>{const [a,b]=seg[i],[c,d]=seg[j];return a!==c&&a!==d&&b!==c&&b!==d&&!(orient(a,b,c)*orient(a,b,d)<0&&orient(c,d,a)*orient(c,d,b)<0);};
 const adj=seg.map((_,i)=>seg.map((__,j)=>disjoint(i,j))), nbr=adj.map(row=>row.flatMap((v,j)=>v?[j]:[]));
 const dist=nbr.map((_,r)=>{const d=Array(N).fill(Infinity),q=[r];d[r]=0;for(const i of q)for(const j of nbr[i])if(d[j]===Infinity){d[j]=d[i]+1;q.push(j);}return d;});
 let constraints=[],long=[];
 for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)if(!adj[a][b]){
  if(dist[a][b]===2){const C=[a,b];for(let h=0;h<N;h++)if(adj[a][h]&&adj[b][h])C.push(h);constraints.push(C);}
  else {
   const paths=[];function visit(i,mask){if(i===b){paths.push(mask);return;}for(const j of nbr[i])if(dist[j][b]===dist[i][b]-1)visit(j,j===b?mask:mask|bit(j));}
   visit(a,0n);long.push({a,b,paths});
  }
 }
 constraints.sort((a,b)=>a.length-b.length);
 const cover=seg.map((_,h)=>constraints.reduce((m,C,i)=>C.includes(h)?m|bit(i):m,0n)),all=bit(constraints.length)-1n;
 function admissible(H,mask,coverage){if(coverage!==all)return false;for(const {a,b,paths} of long)if(!(mask&bit(a))&&!(mask&bit(b))&&!paths.some(p=>(p&mask)===p))return false;return true;}
 for(let holes=minH;holes<N;holes++){
  const seenStart=new Set(), failed=new Set(), starts=new Set();let compCount=0,stateCount=0,transitions=0,generated=0;
  function explore(H,mask) {
   if(seenStart.has(mask))return false;
   const init=Int16Array.from(seg,(_,i)=>H.includes(i)?-1:i),parent=Int16Array.from(seg,(_,i)=>i),coverLabel=seg.map((_,i)=>init[i]>=0?bit(i):0n);let components=N-holes,visible=full^mask;
   function find(i){while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i];}return i;}
   function join(i,j){i=find(i);j=find(j);if(i!==j){parent[j]=i;coverLabel[i]|=coverLabel[j];components--;}}
   function success(){if(visible!==full)return false;if(components===1)return true;for(let i=0;i<N;i++)if(init[i]>=0&&parent[i]===i&&coverLabel[i]!==full)return false;return true;}
   const states=[{H,labels:init,mask}],seen=new Map([[mask,0]]);seenStart.add(mask);compCount++;
   let reached=false;
   for(let t=0;t<states.length;t++){
    const {H,labels,mask}=states[t];
    for(let k=0;k<holes;k++){
     const h=H[k],rest=H.filter(x=>x!==h),coverage=rest.reduce((v,x)=>v|cover[x],0n);
     for(const x of nbr[h]){
      if(labels[x]<0)continue;
      const nextMask=(mask^bit(h))|bit(x);if(failed.has(nextMask))continue;let i=seen.get(nextMask);
      if(i===undefined){
       const nextH=[...rest,x].sort((a,b)=>a-b);
       if(!admissible(nextH,nextMask,coverage|cover[x])){failed.add(nextMask);continue;}
       const copy=labels.slice(),id=copy[x];copy[h]=id;copy[x]=-1;
       i=states.length;states.push({H:nextH,labels:copy,mask:nextMask});seen.set(nextMask,i);seenStart.add(nextMask);
       coverLabel[find(id)]|=bit(h);visible|=bit(h);
      } else {
       const other=states[i].labels;
       for(let j=0;j<N;j++)if(j!==x&&j!==h&&labels[j]>=0&&labels[j]!==other[j])join(labels[j],other[j]);
       if(labels[x]!==other[h])join(labels[x],other[h]);
      }
      transitions++;
      if(success()){reached=true;break;}
     }
     if(reached)break;
    }
    if(reached)break;
   }
   stateCount+=states.length;
   if(reached)return {n,p,holes,robots:N-holes,initialHoles:H.map(i=>seg[i]),componentsChecked:compCount,states:stateCount,transitions,returnOrbits:components,generated};
   return false;
  }
  // Exact search of all size-h hitting sets of the distance-two constraints.
  // Branch on the first uncovered constraint; once covered, extend by every
  // unused segment. Memoization is safe since validity depends only on mask.
  function dfs(mask,coverage,H){
   if(starts.has(mask))return false;starts.add(mask);
   if(H.length===holes){if(!admissible(H,mask,coverage))return false;generated++;return explore(H.slice().sort((a,b)=>a-b),mask);}
   let next;
   if(coverage!==all){let i=0;while(coverage&bit(i))i++;next=constraints[i];}
   else next=Array.from({length:N},(_,i)=>i);
   for(const v of next)if(!(mask&bit(v))){const result=dfs(mask|bit(v),coverage|cover[v],[...H,v]);if(result)return result;}
   return false;
  }
  const result=dfs(0n,0n,[]);
  if(result)return result;
  console.log(JSON.stringify({n,p,holes,ruledOut:true,components:compCount,states:stateCount,transitions,generated}));
 }
}

const table={5:[6,6],6:[7,7,7],7:[7,7,8],8:[7,7,7,8],9:[6,6,6,7],10:[6,6,5,6,6],11:[5,5,5,5,6]};
for(let n=5;n<=11;n++)for(let p=1;p<=n/2;p++)console.log(JSON.stringify(solve(n,table[n][p-1],p)));
for(let n=12;n<=13;n++)console.log(JSON.stringify(solve(n,6,1)));
