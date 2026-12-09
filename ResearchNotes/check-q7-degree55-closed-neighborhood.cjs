{
for (const h of [3]) {
const getw=x=>x.toString(2).replace(/0/g,'').length;
const w=Array.from({length:128},(_,i)=>getw(i)), mask=w.reduce((m,z,i)=>z>=h?m|1n<<BigInt(i):m,0n);
const up=w.map((z,i)=>[z,i]).filter(([z])=>z>h).map(([,i])=>i), um=up.reduce((m,i)=>m|1n<<BigInt(i),0n);
const graph=Array.from({length:130},()=>[]), caps=[];
const add=(a,b,c,d)=>{graph[a].push([b,caps.length]);graph[b].push([a,caps.length+1]);caps.push(c,d)};
for(let a=0;a<128;a++)if(w[a]>=h)for(let j=0;j<7;j++)if(!(a>>j&1))add(a,a^(1<<j),1,1);
let pairs=0, eq=0, bad=0, arcs=0, near=0;const collected=new Set();const pop=m=>m.toString(2).replace(/0/g,'').length;
for(let k=h+1;k<=6;k++){
const b=(1<<k)-1;
for(const c of up) for(const d of up) if(c<d&&d!==127&&c!==b&&d!==b){
const prev=caps.length;
add(128,127,14,0);add(128,b,14,0);add(c,129,14,0);add(d,129,14,0);
const cp=Int8Array.from(caps), p=new Int16Array(130), e=new Int16Array(130), q=new Int16Array(130);let f=0;
for(;f<14;f++){
p.fill(-1);p[128]=128;q[0]=128;let end=1;
for(let i=0;i<end&&p[129]===-1;i++){const u=q[i];for(const [v,j] of graph[u])if(cp[j]>0&&p[v]===-1){q[end++]=v;p[v]=u;e[v]=j}}
if(p[129]===-1)break;
for(let v=129;v!==128;v=p[v]){cp[e[v]]--;cp[e[v]^1]++;}
}
pairs++;
if(f<12)bad++;
if(f===13)throw Error('cut of size 13');
if(f===12){
eq++;
const closure=(start,rev)=>{let result=0n;let end=1;q[0]=start;p.fill(-1);p[start]=0;for(let i=0;i<end;i++){const u=q[i];if(u<128)result|=1n<<BigInt(u);for(const [v,j] of graph[u])if(cp[rev?j^1:j]>0&&p[v]<0){p[v]=0;q[end++]=v}}return result};
const search=(a,b)=>{if(a&b)return;const u=mask&~(a|b);if(!u){const s=pop(a&um)<=pop(b&um)?a:b;collected.add(s);return;}const x=(u&-u).toString(2).length-1;search(a|closure(x,false),b);search(a,b|closure(x,true));};
search(closure(128,false),closure(129,true));
for(let u=0;u<128;u++)if(w[u]>=h)for(const [v,j] of graph[u])if(v<128&&cp[j]===1){
  arcs++;
  // Force u onto the source side, allow exactly this outgoing arc, and close under all the others.
  p.fill(-1);p[128]=0;p[u]=0;q[0]=128;q[1]=u;let end=2;
  for(let i=0;i<end&&p[129]===-1&&p[v]===-1;i++)for(const [x,k] of graph[q[i]])if(k!==j&&cp[k]>0&&p[x]===-1){p[x]=0;q[end++]=x;}
  if(p[129]===-1&&p[v]===-1)near++;
}
}
caps.length=prev;for(const v of [127,b,c,d])graph[v].pop();graph[128].length=graph[129].length=0;
}}
const hist={};let nonadj=0;
for(const x of collected){const k=[pop(x),pop(x&um)].join(',');hist[k]=(hist[k]||0)+1;const verts=up.filter(i=>x>>BigInt(i)&1n);if(verts.length!==2||getw(verts[0]^verts[1])!==1)nonadj++;}
console.log({h,pairs,eq,bad,hist,nonadj,arcs,near});
if(arcs!==1096638||near!==0||pairs!==5673||eq!==2175||bad||nonadj||collected.size!==148)throw Error('H3 cut check');

}}
{
const w=Array.from({length:128},(_,i)=>i.toString(2).replace(/0/g,'').length);
const L=Array.from({length:8},(_,j)=>w.map((k,i)=>[k,i]).filter(([k])=>k===j).map(([,i])=>i));
const N=w.map((_,i)=>Array.from({length:7},(_,j)=>i^(1<<j)));
const A=Array.from({length:3},()=>[]);
const comb=(list,k,out,at,f)=>{if(k===0){f(out.slice());return;}for(let i=at;i<=list.length-k;i++){out.push(list[i]);comb(list,k-1,out,i+1,f);out.pop();}};
for(let i=0;i<3;i++)comb(L[1],i,[],0,z=>{A[i].push(z);A[i].push([0,...z])});
const ht={};const vals=[];let t=0;
function visit(H,Y) {
const r=H.length,j=Y.length;
for(let a=0;a<=2;a++) {
if((r?7-j:j)+6*a>13)continue;
const smax=Math.min(5,Math.floor((13-(r?7-j:j)-6*a)/(3-a)));
for(const Z of A[a]){
const F=[...H,...Y,...Z];const known=new Uint8Array(138);
for(const v of F)known[v]=1;
const base=F.reduce((s,v)=>s+7-N[v].reduce((c,u)=>c+known[u],0),0);
const cand=L[2].map(v=>{const d=N[v].reduce((s,u)=>s+known[u],0);return {v,g:Math.max(0,5-d)-d,d}}).filter(x=>x.d).sort((x,y)=>x.g-y.g);
const S=[];
function dfs(at,cost){
if(cost<=13&&F.length+S.length>=2){
const U=[...F,...S];let ok=true;const D=[];
for(const v of U){const dig=N[v].reduce((c,u)=>c+known[u],0);
if(dig===0){ok=false;break;}const p=Math.max(0,7-dig-(w[v]===2?2:0));if(p)D.push([v,p]);}
if(ok){
const key=[r,j,S.length,a,Z.includes(0)?1:0,cost].join(',');
ht[key]=(ht[key]||0)+1;vals.push({U,D,cost});}
}
if(S.length>=smax)return;
let lb=cost;for(let k=at;k<cand.length&&k-at<smax-S.length&&cand[k].g<0;k++)lb+=cand[k].g;
if(lb>13)return;
for(let k=at;k<cand.length;k++){const {v,g}=cand[k];S.push(v);known[v]=1;dfs(k+1,cost+g);known[v]=0;S.pop();}
}
dfs(0,base);
}}
}
for(let j=0;j<=3;j++)comb(L[3],j,[],0,y=>visit([],y));
for(const x of L.slice(4).flat())for(let j=0;j<=3;j++)comb(L[3],j,[],0,y=>{if (7+4*j-2*y.filter(v=>N[x].includes(v)).length <= 13)visit([x],y);});
console.log({hist:ht,count:vals.length});
const triples=vals.filter(z=>z.U.length===3);
if(vals.length!==504||triples.length!==210||vals.some(z=>z.U.length>3))throw Error('terminal counts');
for(const z of triples){
  const types=z.U.map(x=>w[x]).sort().join(',');
  const center=z.U.find(v=>z.U.filter(u=>N[v].includes(u)).length===2);
  if(center===undefined||![1,3].includes(w[center])||!['1,2,2','2,2,3'].includes(types)||z.cost!==13)throw Error('new terminal shape');
}
}
{
const w=Array.from({length:128},(_,i)=>i.toString(2).replace(/0/g,'').length);
const L=Array.from({length:8},(_,j)=>w.map((k,i)=>[k,i]).filter(([k])=>k===j).map(([,i])=>i));
const N=w.map((_,i)=>Array.from({length:7},(_,j)=>i^(1<<j)));
const A=Array.from({length:3},()=>[]);
const comb=(list,k,out,at,f)=>{if(k===0){f(out.slice());return;}for(let i=at;i<=list.length-k;i++){out.push(list[i]);comb(list,k-1,out,i+1,f);out.pop();}};
for(let i=0;i<3;i++)comb(L[1],i,[],0,z=>{A[i].push(z);A[i].push([0,...z])});
const hp=3, baseCh=v=>(w[v]===2&&v!==hp?2:0)+(N[hp].includes(v)?1:0);const ht={};const vals=[];let t=0;
function visit(H,Y) {
const r=H.length,j=Y.length;
for(let a=0;a<=2;a++) {
if((r?7-j:j)+6*a>15)continue;
const smax=Math.min(5,Math.floor((15-(r?7-j:j)-6*a)/(3-a)));
for(const Z of A[a]){
const F=[...H,...Y,...Z];const known=new Uint8Array(128);
for(const v of F)known[v]=1;
const base=F.reduce((s,v)=>s+7-N[v].reduce((c,u)=>c+known[u],0),0);
const cand=L[2].map(v=>{const d=N[v].reduce((s,u)=>s+known[u],0);return {v,g:Math.max(0,5-d)-d,d}}).filter(x=>x.d).sort((x,y)=>x.g-y.g);
const S=[];
function dfs(at,cost){
if(cost<=15&&F.length+S.length>=2){
const U=[...F,...S];let ok=true;const D=[];
for(const v of U){const dig=N[v].reduce((c,u)=>c+known[u],0);
if(dig===0){ok=false;break;}const p=Math.max(0,7-dig-baseCh(v));if(p)D.push([v,p]);}
if(ok&&D.reduce((s,[,p])=>s+p,0)<=8){
const real=D.reduce((s,[,p])=>s+p,0);
const key=[r,j,S.length,a,Z.includes(0)?1:0,real].join(',');
ht[key]=(ht[key]||0)+1;vals.push({U,D,cost:real});}
}
if(S.length>=smax)return;
let lb=cost;for(let k=at;k<cand.length&&k-at<smax-S.length&&cand[k].g<0;k++)lb+=cand[k].g;
if(lb>15)return;
for(let k=at;k<cand.length;k++){const {v,g}=cand[k];S.push(v);known[v]=1;dfs(k+1,cost+g);known[v]=0;S.pop();}
}
dfs(0,base);
}}
}
for(let j=0;j<=3;j++)comb(L[3],j,[],0,y=>visit([],y));
for(const x of L.slice(4).flat())for(let j=0;j<=3;j++)comb(L[3],j,[],0,y=>{if (7+4*j-2*y.filter(v=>N[x].includes(v)).length <= 15)visit([x],y);});
console.log({afterHeavyCount:vals.length});
if(vals.length)throw Error('after heavy check');
}
{
const assert=(b,m)=>{if(!b)throw Error(m)};
const w=Array.from({length:128},(_,i)=>i.toString(2).replace(/0/g,'').length);
const N=w.map((_,i)=>Array.from({length:7},(_,j)=>i^(1<<j)));
const B=w.map(x=>x===2?2:0), P=B.slice();P[3]=0;for(const u of N[3])P[u]++;
function qZero(D,q){
const A=D.slice(); const bu=new Uint8Array(128), count=new Uint8Array(128), qlist=new Uint8Array(128);
for(;;){
if(A[q])return false;
bu.fill(0);count.fill(0);qlist[0]=q;bu[q]=1;let end=1;
for(let i=0;i<end;i++)for(const u of N[qlist[i]])if(!bu[u]&&++count[u]>A[u]){qlist[end++]=u;bu[u]=1;}
if(end===128)return true;
for(let u=0;u<128;u++)if(!bu[u])for(const v of N[u])if(bu[v]){A[u]--;A[v]++;}
}}
function rankZero(D){
for(const q of [127,...w.map((_,i)=>i)])if(D[q]===0&&qZero(D,q))return true;
return false;
}
function tested(base,k){
let count=0;
const test=(s,l)=>{if(l===0){count++;assert(rankZero(base),'found positive rank '+JSON.stringify(base));return;}
for(let i=s;i<128;i++){base[i]++;test(i,l-1);base[i]--;}};
test(0,k);return count;
}
let n=0;
for(const [a,b] of [[0,1],[1,3],[3,7],[7,15],[15,31],[31,63],[63,127]]){
const D=B.slice();let k=13;for(const v of [a,b]){const d=6-B[v];D[v]+=d;k-=d;}
n+=tested(D,k);
}
let m=0;
for(let j=0;j<3;j++)for(let k=0;k<6;k++){
const v=((1<<j)-1)|(((1<<k)-1)<<2);
const D=P.slice();const d=7-P[v];D[v]+=d;m+=tested(D,8-d);
}
let t=0;for(const [x,y,z] of [[1,3,5],[7,3,5]]){const D=B.slice();D[x]=5;D[y]=D[z]=6;t+=tested(D,0);}
console.log({pairChecks:n,heavyChecks:m,tripleChecks:t});assert(n===716160&&m===733824&&t===2,'replay counts');

}
