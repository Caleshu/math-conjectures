// Usage: node check_sun_mixed_quotients.js [5 7 8]
// Expected capped-profile and certificate counts.
const expected={5:[735,34],7:[42252,327],8:[294624,474]};
const requested=process.argv.length>2?process.argv.slice(2).map(Number):[5,7,8];
if(requested.some(d=>!Object.hasOwn(expected,d)))throw Error('unsupported modulus');
for(const d of requested){
const N=2*d+1,a=Array(d).fill(0),v=Array(d).fill(0),blocks=[];
function gen(i,l,r){if(i===d){if(!l&&r%d===0)blocks.push([v.slice(),-r/d]);return;}for(let k=0;k<=l;k++){v[i]=k;gen(i+1,l-k,r+i*k)}}
gen(0,d,0);
const mod=(x,q)=>((x%q)+q)%q;
function ok(rows,p,q){if(q===1)return true;const A=rows.map(v=>v.map(y=>mod(y,q)));let i=0;for(let j=0;j<d;j++){let k=i;while(k<A.length&&A[k][j]%p===0)k++;if(k===A.length)continue;[A[i],A[k]]=[A[k],A[i]];let z=1;while(z*A[i][j]%q!==1)z++;for(let l=0;l<=d;l++)A[i][l]=A[i][l]*z%q;for(k=0;k<A.length;k++)if(k!==i&&A[k][j]){const z=A[k][j];for(let l=0;l<=d;l++)A[k][l]=mod(A[k][l]-z*A[i][l],q);}i++;}const B=A.slice(i);return !B.some(r=>r.some(x=>x%p))&&ok(B.map(r=>r.map(x=>x/p)),p,q/p);}
const primePowers=[]; for(let x=d,p=2;x>1;p++){if(x%p)continue;let q=1;while(x%p===0){x/=p;q*=p;}primePowers.push([p,q]);}
const survivors=[];let total=0;
function profiles(i,l){if(i===d){if(l)return;total++;const T=blocks.filter(([v])=>a.every((x,j)=>v[j]<=x));const split=a.map((x,j)=>T.some(([v])=>0<v[j]&&v[j]<x));const rows=T.map(([v,b])=>[...v.map((x,j)=>split[j]?x:Number(x>0)),b]);if(primePowers.every(([p,q])=>ok(rows,p,q)))survivors.push({a:a.slice(),split,rows});return;}for(let k=0;k<=Math.min(l,d);k++){a[i]=k;profiles(i+1,l-k);}}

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

const bins={}; for(const {a,split,rows} of survivors){
if(d===5&&a[0]<3)throw Error('survivor with at most two zeros');
bins[a[0]]=(bins[a[0]]??0)+1;
 if(!split[0]||eCert(rows)!==BigInt(d))throw Error('missing exact certificate for '+d);
}
if(total!==expected[d][0]||survivors.length!==expected[d][1])throw Error('count mismatch for '+d);
console.log({d,total,certificates:survivors.length,zeroCounts:bins});
}
