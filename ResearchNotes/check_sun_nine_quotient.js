// Run with Node.js. Canonicalize residue counts under units modulo 9.
{
const d=9;
const N=2*d+1,a=Array(d).fill(0);
const mod=(x,q)=>((x%q)+q)%q;
function ok(rows,p,q){if(q===1)return true;const A=rows.map(v=>v.map(y=>mod(y,q)));let i=0;for(let j=0;j<d;j++){let k=i;while(k<A.length&&A[k][j]%p===0)k++;if(k===A.length)continue;[A[i],A[k]]=[A[k],A[i]];let z=1;while(z*A[i][j]%q!==1)z++;for(let l=0;l<=d;l++)A[i][l]=A[i][l]*z%q;for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){const z=A[k][j];for(let l=0;l<=d;l++)A[k][l]=mod(A[k][l]-z*A[i][l],q);}i++;}const B=A.slice(i);return !B.some(r=>r.some(x=>x%p))&&ok(B.map(r=>r.map(x=>x/p)),p,q/p);}
const primePowers=[]; for(let x=d,p=2;x>1;p++){if(x%p)continue;let q=1;while(x%p===0){x/=p;q*=p;}primePowers.push([p,q]);}
const survivors=[];let total=0,reps=0;const units=[2,4,5,7,8];
function profiles(i,l){if(i===d){if(l)return;total++;for(const u of units){for(let j=1;j<d;j++){const b=a[u*j%d];if(a[j]!==b){if(a[j]>b)return;break;}}}reps++;
const T=[],vv=Array(d).fill(0),suf=Array(d+1).fill(0);for(let j=d-1;j>=0;j--)suf[j]=suf[j+1]+a[j];
function pick(i,l,r){if(i===d-2){let k=mod(-r-i*l,d);for(;k<=l;k+=d)if(k<=a[i+1]&&l-k<=a[i]){vv[i]=l-k;vv[i+1]=k;T.push([vv.slice(),-(r+i*l+k)/d]);}return;}for(let k=Math.max(0,l-suf[i+1]);k<=Math.min(a[i],l);k++){vv[i]=k;pick(i+1,l-k,r+i*k);}}pick(0,d,0);const split=a.map((x,j)=>T.some(([v])=>0<v[j]&&v[j]<x));const rows=T.map(([v,b])=>[...v.map((x,j)=>split[j]?x:Number(x>0)),b]);if(primePowers.every(([p,q])=>ok(rows,p,q)))survivors.push({a:a.slice(),split,rows});return;}for(let k=0;k<=Math.min(l,d);k++){a[i]=k;profiles(i+1,l-k);}}

profiles(0,N);
const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
function primitive(v){let g=0n;for(const x of v)g=gcd(g,x);return g>1n?v.map(x=>x/g):v;}
function eCert(rows){
 // Each unit-free integer elimination row is tracked in its original integer row basis.
 const m=rows.length,A=rows.map((r,i)=>[...r.map(BigInt),...Array.from({length:m},(_,j)=>i===j?1n:0n)]);
 let n=0;
 for(let j=0;j<=d;j++){
  let k=n;while(k<m&&!A[k][j])k++;if(k===m)continue;
  [A[n],A[k]]=[A[k],A[n]];
  for(k=0;k<m;k++)if(k!==n&&A[k][j]){let x=A[n][j],y=A[k][j];A[k]=primitive(A[k].map((v,l)=>x*v-y*A[n][l]));}
  n++;
 }
 const r=A.find(r=>r[0]&&r.slice(1,d+1).every(x=>x===0n));
 if(!r)return null;
 const check=Array(d+1).fill(0n);for(let i=0;i<rows.length;i++)for(let j=0;j<=d;j++)check[j]+=BigInt(rows[i][j])*r[d+1+i];
 if(check.some((x,j)=>x!==r[j]))throw Error('bad identity');
 return r[0]<0n?-r[0]:r[0];
}

for(const {split,rows} of survivors){
 if(!split[0]||eCert(rows)!==BigInt(d))throw Error('missing exact certificate for '+d);
}

if(total!==2001285||reps!==333977||survivors.length!==253)throw Error('profile count mismatch');
console.log({d,total,reps,certificates:survivors.length});
}
