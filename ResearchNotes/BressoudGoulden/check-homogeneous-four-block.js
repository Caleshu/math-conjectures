function ratio(p,a,b){const n=p.length+a-b,v=Array(n).fill(0n);for(let j=0;j<n;j++)v[j]=(p[j]??0n)-(p[j-a]??0n)+(v[j-b]??0n);return v}
function step4(p){const v=Array(p.length).fill(0n);for(let j=0;j<v.length;j++)v[j]=p[j]+4n*(p[j-2]??0n)+(p[j-4]??0n)-(v[j-4]??0n);return v}
function uniform(p,a){const v=Array(p.length+a-1);let s=0n;for(let j=0;j<v.length;j++){s+=(p[j]??0n)-(p[j-a]??0n);v[j]=s}return v}
function init(n){let p=[1n];for(let j=1;j<=n;j++){p=ratio(p,2*j,2);p=uniform(p,2*j-1)}return p}
function pack(a,h,stride=1,sign=0){const z="0".repeat(h),g=z.repeat(stride-1),x=[];for(let i=a.length-1;i>=0;i--){let v=a[i];if(sign===1 && v<0n)v=0n;else if(sign===-1)v=v<0n?-v:0n;x.push(v?v.toString(16).padStart(h,"0"):z)}return BigInt('0x'+x.join(g))}
function extrema(p,E,mode){const v=Array(p.length+3*E);
for(let r=0;r<3;r++){let items=[r-3],vals=[0n],head=0;for(let j=r;j<v.length;j+=3){let y=p[j]??0n;while(items.length>head&&(mode===1?vals.at(-1)<=y:vals.at(-1)>=y)){items.pop();vals.pop()}items.push(j);vals.push(y);while(items[head]<j-3*E)head++;v[j]=vals[head]}}return v}
function env(n,p,t,u){let f=1n;for(let j=2;j<=2*n+1;j++)f*=BigInt(j);
const b=(f*16n).toString(16).length,h=b, step=BigInt(4*h),off=1n<<(step-1n),base="8"+"0".repeat(h-1),N=2*n*n+n-4*(t+u)+5;
let sl=0n,su=0n,sv=0n,G=[1n];
for(let k=0;k<=n;k++){
 if(k){p=ratio(p,2*k,2*(n-k+1)-1);G=ratio(G,n-k+1,k)}
 const a=G.length===1?1n:pack(G,h,2), shift=step*BigInt(k),d=Array(p.length+1),dd=Array(p.length+2);
 for(let j=0;j<d.length;j++)d[j]=(p[j]??0n)-(p[j-1]??0n);
 for(let j=0;j<dd.length;j++)dd[j]=(d[j]??0n)-(d[j-1]??0n)
 const signed=v=>pack(v,h,1,1)-pack(v,h,1,-1);
 sl+=(a*signed(extrema(d,n-k,-1)))<<shift;
 su+=(a*signed(extrema(d,n-k,1)))<<shift;
 sv+=(a*signed(extrema(dd,n-k,1)))<<shift;
}
const q=BigInt("0x"+base.repeat(N)),l=(q+sl).toString(16).padStart(h*N,"0"),u0=(q+su).toString(16).padStart(h*N,"0"),v0=(q+sv).toString(16).padStart(h*N,"0");
let A=N,Z=-1;for(let j=0;j<N;j++){let i=(N-1-j)*h;if(A===N&&l[i]<'8')A=j;if(u0.slice(i,i+h)>base)Z=j}
let mx=-1;for(let j=A+1;j<=Z;j++){let i=(N-1-j)*h;if(v0.slice(i,i+h)>base){mx=j;break}}
return [A,Z,mx];
}
function run(n,t,u){let p=init(n);for(let i=0;i<t+u;i++)p=ratio(p,2,6);for(let i=0;i<u;i++)p=step4(p);return env(n,p,t,u)}

const first=Number(process.argv[2]??10),last=Number(process.argv[3]??49),all=process.argv[4]==="all";
if(!(10<=first&&first<=last&&last<=49)) throw new Error("Use 10 <= first <= last <= 49");
for(let n=first;n<=last;n++)for(let u=1;u<=(all?Math.floor(n/4):1);u++)for(let t=0;t<=(all?Math.floor((n-4*u)/3):0);t++){
 const v=run(n,t,u); console.log(n,t,u,...v); if(v[2]>=0) process.exit(1);
}
