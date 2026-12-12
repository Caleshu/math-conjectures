import crypto from 'node:crypto';
let data=''; for await(const s of process.stdin)data+=s;
const expected='26203e97cc710e14aa64a426512618add39b9f42f7a619dcf3058c35df15b37a';
if(crypto.createHash('sha256').update(data).digest('hex')!==expected)throw Error('unexpected source hash');
const lines=data.trim().split(/\r?\n/);
if(lines.length!==6880||new Set(lines).size!==6880)throw Error('wrong catalogue');
const n=8,size=256,N=28, stride=29;
let maxMin=0, worst=0;
for(const row of lines){
 if(!/^[01]{28}$/.test(row))throw Error('bad row');
 const outgoing=new Uint16Array(n);
 let k=0;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(row[k++]==='1')outgoing[i]|=1<<j;else outgoing[j]|=1<<i;
 const a=new Uint32Array(size*stride); a[0]=1;
 for(let mask=1;mask<size;mask++)for(let vs=mask;vs;vs&=vs-1){
   const v=31-Math.clz32(vs&-vs), prev=mask^(1<<v);
   let shift=0;for(let z=outgoing[v]&prev;z;z&=z-1)shift++;
   for(let d=0;d+shift<=N;d++)a[mask*stride+d+shift]+=a[prev*stride+d];
 }
 const p=a.slice((size-1)*stride);
 if(p.reduce((a,b)=>a+b,0)!==40320)throw Error('mass');
 for(let j=0;j<N/2;j++)if(p[j]>p[j+1]||p[j]!==p[N-j])throw Error('not unimodal or symmetric');
 const min=p.findIndex(c=>c>0);
 if(min>maxMin){maxMin=min;worst=1;}else if(min===maxMin)worst++;
}
if(maxMin!==8||worst!==66)throw Error('unexpected minimum distribution');
console.log(JSON.stringify({tournaments:lines.length,maxMin,worst,sha256:crypto.createHash('sha256').update(data).digest('hex')}));
