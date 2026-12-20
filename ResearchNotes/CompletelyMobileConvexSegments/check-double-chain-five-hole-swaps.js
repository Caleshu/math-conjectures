// Check the six clean-cycle edges needed at each noncycle segment on representative double chains.
function test(p,q) {
 const n=p+q,M=10000000;
 const A=Array.from({length:p},(_,i)=>[2*i,M+4*i*i]);
 const B=Array.from({length:q},(_,i)=>[2*i+1,-M-(2*i+1)**2]).reverse();
 const pts=A.concat(B),cyc=pts.map((_,i)=>[i,(i+1)%n]);
 const det=(i,j,k)=>{const [x,y]=pts[i],[a,b]=pts[j],[u,v]=pts[k];return Math.sign((a-x)*(v-y)-(b-y)*(u-x));};
 const stat={lines:0,failures:0,firstFailure:null};
 function findMatch(edges,k,used=0n,i=0){
  if(!k)return [];
  for(;i<=edges.length-k;i++){
   const [a,b]=edges[i], m=(1n<<BigInt(a))|(1n<<BigInt(b));
   if(used&m)continue;
   const rest=findMatch(edges,k-1,used|m,i+1);if(rest)return [edges[i],...rest];
  }
 }
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  if(j===i+1||i===0&&j===n-1)continue;
  stat.lines++;
  const s=pts.map((_,k)=>det(i,j,k));
  const eligible=cyc.filter(([a,b])=>s[a]&&s[a]===s[b]);
  const masks=[];
  for(const side of [1,-1]){
   let f=findMatch(eligible.filter(([a])=>s[a]===side),4);
   if(f){const used=f.reduce((m,[a,b])=>m|(1n<<BigInt(a))|(1n<<BigInt(b)),0n);const ha=findMatch(eligible,2,used);if(ha)masks.push(f.concat(ha));}
  }
  if(!masks.length){stat.failures++;stat.firstFailure??=[i,j];}
 }
 return stat;
}
const res=[];
for(let n=19;n<=24;n++){
 let tests=0,fail=[];
 for(let p=1;p<=n/2;p++){const s=test(p,n-p);tests+=s.lines;if(s.failures)fail.push([p,n-p,s.failures,s.firstFailure]);}
 if(fail.length)throw Error(JSON.stringify({n,fail}));res.push({n,tests,fail});
}
console.log(JSON.stringify(res));