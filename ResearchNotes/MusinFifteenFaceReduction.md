# A narrower search for exactly fifteen in Musin's problem

**Update.** The [sixteen-face theorem](MusinSpernerSixteen.md) completed the exclusion using the reduction below. The [base-case eighteen-face result](MusinFourSphereEighteen.md) remains unchanged. At the intermediate stage recorded here, this filter showed that any hypothetical fifteen-face witness must have **exactly four active colors, and at least one of them binary**, and would descend to an S⁵ → S³ witness by Musin's fixed vertex-link reduction.

Use the published compression/edge/Euler test on each exact actual alphabet profile B (allowing compression to shrink its sizes). For q from 5 to 7 and all sorted B with sum at most fifteen, nothing even passes the preliminary capped-edge and incident-rectangle test. The case q≤3 descends to the base case as before. For q=4, strengthen the published relaxation:

- E_i ≥ 3(s_i−1) when the triangle count T_i=0 or 2, where s_i is the original alphabet size, not the compressed size. For no triangles, each used unordered value-pair occurs on at least three lines, since every edge has two distinct rectangular partners. Used pairs connect the alphabet. For two triangles, mod-two incidence parity forces the same triple on two different lines. These three special pairs occur at least twice, every other pair at least thrice, and the connected value graph contains a triangle, so has at least s_i edges. For general T_i the elementary weaker bound E_i ≥ 3(s_i−1)−3T_i holds: a pair used by any triangle costs at most two edges relative to three, so its deficit is at most its triangle-incidence count by parity; sum over all pairs.
- If T_i=0 and Q_ij>0 then Q_ij is at least 2: for a fixed i-pair its opposite-edge partners form cycles, and one j-change alone cannot close. Thus any Q_ij=1 forces positive triangle counts in both involved directions.
- Directions joined by positive mixed rectangle counts form a connected graph. The cyclic link of any vertex cannot split its incident directions between components of that graph, since consecutive edges of distinct directions define a rectangle. Each fiber edge has the same direction at both endpoints, so connectedness of the fiber proves the assertion.
- The number of actual triangular faces on an i-line with k vertices is at most max(0,2k−5) (instead of binom(k,3)). They are embedded in the S² link of the fixed simplex, and 3 times their number is at most twice the planar edge bound 3k−6. Equality would make every edge of the selected triangles incident to two selected triangles, which by face adjacency would make the entire connected fiber lie on that line, impossible here. The function max(0,2k−5) is convex, so the same row majorization bounds its sum after compression. The checker computes this cap using line lengths.

These constraints eliminate all four-coordinate boxes with minimum alphabet ≥3. They leave binary-containing profiles. Exact ideal counts are counts of padded-box subsets, not counts of distinct fibers. Next useful approach is to treat a binary direction as a family of annular bands and use its cross-section cycles in addition to the count constraints. This reduction does not raise either lower bound.

```js
function* parts(n,d,lo=2){if(!d){if(!n)yield [];return;}for(let x=lo;x*d<=n;x++)for(const a of parts(n-x,d-1,x))yield [x,...a];}
function scan(B,N){
 const d=B.length,m=[1];for(let k=1;k<d;k++)m.push(m[k-1]*B[k-1]);const size=m.at(-1)*B.at(-1);
 const P=Array.from({length:size},(_,v)=>B.map((b,i)=>Math.floor(v/m[i])%b)),pr=P.map((p,v)=>p.flatMap((x,i)=>x?[v-m[i]]:[]));
 const D=new Uint8Array(size),S=[0,...m];S.forEach(v=>D[v]=1);let total=0,pre=0,pass=0,ex=null;
 function test(){
  total++;const E=Array(d).fill(0),T=E.slice(),Q=[];
  const lines=Array.from({length:d},()=>new Map());
  for(const v of S)for(let i=0;i<d;i++){const x=P[v][i];E[i]+=Math.min(x,3);const o=v-x*m[i];lines[i].set(o,1+(lines[i].get(o)??0));}
  if(E.reduce((a,b)=>a+b,0)<2*N||E.some(e=>e<3))return;
  const R=E.map(()=>0);
  for(let i=0;i<d;i++){
    // Proper subset of triangles in the 2-sphere link has at most 2k-5 faces.
    for(const k of lines[i].values())T[i]+=Math.max(0,2*k-5);
    for(let j=i+1;j<d;j++){let u=0;for(const v of S)u+=P[v][i]*P[v][j];if(u)Q.push([i,j,u]);R[i]+=u;R[j]+=u;}
  }
  if(R.some(r=>r<3))return;pre++;R.fill(0);
  const suffix=Array.from({length:Q.length+1},()=>Array(d).fill(0)),rr=Q.map(()=>0);
  for(let k=Q.length-1;k>=0;k--){suffix[k]=suffix[k+1].slice();const [i,j,u]=Q[k];suffix[k][i]+=u;suffix[k][j]+=u;}
  function goal(k,t){
   if(R.some((r,i)=>r>E[i]||r+suffix[k][i]<3))return false;
   if(k===Q.length){
    const comp=new Set([0]);for(let j=0;j<d;j++)Q.forEach(([a,b],i)=>{if(rr[i]&&(comp.has(a)||comp.has(b))){comp.add(a);comp.add(b);}});if(comp.size!==d)return false;
    const forbidden=E.map(()=>false);Q.forEach(([a,b],i)=>{if(rr[i]===1)forbidden[a]=forbidden[b]=true;});
    let sums=new Set([0]);
    for(let i=0;i<d;i++){
      const a=[];
      for(let s=0;s<=Math.min(Math.floor(T[i]/2),Math.floor((E[i]-R[i])/3));s++){
       if(!s&&forbidden[i])continue;
       if(R[i]+3*s<3*(B[i]-1) && s<=1)continue;
       if(R[i]+3*s<3*(B[i]-1)-6*s && s>=2)continue;
       a.push(s);
      }
      sums=new Set([...sums].flatMap(x=>a.map(y=>x+y)));
      if(!sums.size)return false;
    }
    for(const s of sums)if(t+s>=N&&!((s+t-N)%2)){ex??={E,T,Q,rr:[...rr],s,S:S.map(v=>P[v])};return true;}
    return false;
   }
   const [i,j,u]=Q[k];for(let y=0;y<=Math.min(u,E[i]-R[i],E[j]-R[j]);y++){rr[k]=y;R[i]+=y;R[j]+=y;if(goal(k+1,t+y))return true;R[i]-=y;R[j]-=y;}return false;
  }
  if(goal(0,0))pass++;
 }
 function f(i){if(S.length===N){test();return;}for(let v=i;v<size;v++)if(!D[v]&&pr[v].every(k=>D[k])){D[v]=1;S.push(v);f(v+1);S.pop();D[v]=0;}}
 f(0);return {B,total,pre,pass,ex};
}
for(let d=4;d<=7;d++)for(let n=2*d;n<=15;n++)for(const B of parts(n,d,2)){
 const {total,pre,pass,ex}=scan(B,15);
 if((d>=5 && pre)||(d===4&&B[0]>=3&&pass))throw Error(JSON.stringify({B,pre,pass}));
 console.log(JSON.stringify({B,total,pre,pass,ex:pass?ex:null}));
}
```

The checker tests 66 exact boxes and a total of 1,801,567 compressed ideals, counting repeated ideals in different enclosing boxes separately. The surviving exact profiles and admissible ideal counts in this relaxation are:

| Alphabet profile | Compressed ideals passing |
| --- | ---: |
| (2,2,2,3) | 3 |
| (2,2,2,4) | 3 |
| (2,2,3,3) | 8 |
| (2,2,2,5) | 3 |
| (2,2,3,4) | 6 |
| (2,3,3,3) | 3 |
| (2,2,2,6) | 3 |
| (2,2,3,5) | 5 |
| (2,2,4,4) | 4 |
| (2,3,3,4) | 1 |
| (2,2,3,6) | 3 |
| (2,2,4,5) | 3 |
| (2,3,3,5) | 1 |
| (2,2,4,6) | 1 |
| (2,2,5,5) | 2 |
| (2,3,3,6) | 1 |

In particular every surviving profile has alphabet-size sum at most fourteen, even though the fiber would have fifteen vertices. AI-assisted reduction; checker replayed; no attainment claim.
