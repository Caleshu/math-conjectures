function check(){
const pc=x=>{let k=0;while(x){x&=x-1;k++}return k}, ids=(s,n)=>Array.from({length:n},(_,i)=>i).filter(i=>s>>i&1);
function values(N){
 let n=N.length,U=(1<<n)-1,C=N.map((a,i)=>a|1<<i),cov=new Uint32Array(U+1),open=new Uint32Array(U+1),dp=new Uint8Array(U+1);dp[0]=1;let gamma=0,Gr=0,Ds=[];
 for(let s=1;s<=U;s++){let b=s&-s,i=31-Math.clz32(b);cov[s]=cov[s^b]|C[i];open[s]=open[s^b]|N[i]}
 for(let s=0;s<=U;s++){
 if(dp[s]){gamma=Math.max(gamma,pc(s));for(let i=0;i<n;i++)if(!(s>>i&1)&&(N[i]&~cov[s]))dp[s|1<<i]=1}
 if(open[s]===U&&ids(s,n).every(i=>open[s^(1<<i)]!==U)){let k=pc(s);if(k>Gr){Gr=k;Ds=[]}if(k===Gr)Ds.push(s)}
 }return {gamma,Gr,Ds}
}
function partition(N,D){
 let n=N.length,U=(1<<n)-1,C=N.map((a,i)=>a|1<<i),edges=[];
 for(let i of ids(D,n)){let P=N[i]&D;if(pc(P)!==1)return null;let j=31-Math.clz32(P);if(i<j)edges.push((1<<i)|P)}
 let A=[],l=edges.length,R=0;
 for(let e of edges){let a=0;for(let i=0;i<n;i++)if((N[i]&D)&&!(N[i]&D&~e))a|=1<<i;
 let iv=ids(a,n);if(iv.length<2||iv.some(i=>C[i]!==C[iv[0]]))return null;A.push(a);R|=a;
 }
 for(let i=0;i<l;i++)for(let j=i+1;j<l;j++)if(N[ids(A[i],n)[0]]&A[j])return null;
 let H=ids(U^R,n),S=H.map(v=>A.reduce((s,a,i)=>s|((N[v]&a)===a?1<<i:0),0));if(S.some(s=>pc(s)<2))return null;
 let h=H.length,E=H.map(v=>H.reduce((s,w,j)=>s|((N[v]>>w&1)<<j),0));
 return {l,h,S,E};
}
function tauCriterion({l,h,S,E}){
 let L=(1<<l)-1,B=(1<<h)-1;
 for(let u=0;u<=B;u++){
 let fam=new Set;
 for(let y=u;y;y=(y-1)&u){
 let P=0,X=0;for(let i=0;i<l;i++){let d=ids(y,h).filter(j=>S[j]>>i&1).length;if(d===1)P|=1<<i;if(d)X|=1<<i}
 for(let j=X;;j=(j-1)&X){if((j&P)===P&&ids(B^y,h).every(w=>pc(E[w]&y)+pc(S[w]&j)!==1))fam.add(j);if(j===0)break}
 }
 for(let t=0;t<=L;t++)if(pc(t)<pc(u)&&[...fam].every(j=>j&t))return false;
 }
 return true;
}
let ntested=0, partitions=0, equal=0;
for(let n=2;n<=6;n++){
 let pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let e=0;e<2**pairs.length;e++){let N=Array(n).fill(0);pairs.forEach(([i,j],k)=>{if(e>>k&1){N[i]|=1<<j;N[j]|=1<<i}});if(N.some(a=>!a))continue;
 let {gamma,Gr,Ds}=values(N);let ok=gamma*2===Gr;
 let found=false;for(let D of Ds){let p=partition(N,D);if(p){partitions++;let yes=tauCriterion(p);if(yes!==ok)throw Error(JSON.stringify({N,D,p,yes,ok}));found|=yes}}
 if(Boolean(found)!==ok)throw Error(JSON.stringify({N,ok,found}));ntested++;equal+=ok;
 }
}
// Explicit counterexample and all 64 internal four-vertex H graphs.
let joinCases=0,propCounter=0,explicit=null;
for(let e=0;e<64;e++){let N=Array(8).fill(0),pairs=[],add=(i,j)=>{N[i]|=1<<j;N[j]|=1<<i};add(0,1);add(2,3);for(let i=0;i<4;i++)for(let j=4;j<8;j++)add(i,j);for(let i=4;i<8;i++)for(let j=i+1;j<8;j++)pairs.push([i,j]);pairs.forEach(([i,j],k)=>{if(e>>k&1)add(i,j)});
 let v=values(N),p=partition(N,15);let H=N.slice(4).map(x=>x>>4),r=H.filter(x=>!x).length,gh=values(H).gamma;if(v.gamma!==Math.max(2,gh+Math.min(r,2)))throw Error("join formula");if(!p)throw Error("partition");let yes=tauCriterion(p);if(yes!==(v.Gr===2*v.gamma))throw Error(JSON.stringify({e,v,yes}));joinCases++;if(e===1) explicit={upperTotal:v.Gr,ZGrundy:v.gamma,criterion:yes,maximumMinimalTDS:v.Ds};
}
return {ntested,partitions,equal,joinCases,explicit}
} 
console.log(check());