'use strict';
function relation(n){
 const d=n/2-1,z=BigInt(1^(n/2&1));
 let p=0n,q=2n,f=1n;
 for(let j=1;j<=d;j++){
  f^=q;
  [p,q]=[q,(q<<1n)^(z*q)^p^1n];
 }
 return f;
}
function rem(a,b){
 let m=b.toString(2).length;
 for(let k=a.toString(2).length;k>=m;k--){
  if((a>>BigInt(k-1))&1n)a^=b<<BigInt(k-m);
 }return a;
}
function direct(n){
 let a=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(Math.abs(i-j)===1)));
 const seen=new Map(), signatures=[];
 for(let t=0;;t++){
  const h=a.map((r,i)=>r.slice(i+1).join('')).join('');
  if(seen.has(h))return [seen.get(h),t-seen.get(h),signatures.slice(seen.get(h))];
  if(t>50000)throw Error('cap '+n);
  seen.set(h,t);
  const degree=a.map(r=>r.reduce((s,x)=>s+x,0)), c=degree.map(x=>+(x%4===2));
  if(n<10)signatures.push(degree.sort((a,b)=>a-b).join());
  a=a.map((r,i)=>r.map((x,j)=>x^c[i]^c[j]));
 }
}
function fibForm(n){
 const d=n/2-1,z=BigInt(1^(n/2&1)),j=d>>1;
 const mulY=a=>(a<<1n)^(z*a);
 let a=0n,b=1n;
 for(let i=0;i<j;i++)[a,b]=[b,mulY(b)^a];
 const sq=x=>{let y=0n,i=0n;while(x){if(x&1n)y|=1n<<(2n*i);x>>=1n;i++}return y};
 return d%2?mulY(sq(b))^sq(a):sq(b)^mulY(sq(a));
}
for(let n=4;n<=300;n+=2)if(fibForm(n)!==relation(n))throw Error('closed form '+n);
const rows=[];
for(let n=4;n<=36;n+=2){
 const [mu,p,sig]=direct(n),f=relation(n), want=+(n%8===6||n%12===8);
 if(mu!==want||+(f%2n===0n)!==want||(!(f%2n)&&f%4n!==2n))throw Error('transient '+n);
 if((p%2===0)!==(n%12===6||n%8===4)||p<n/2-mu)throw Error('parity/lower bound '+n);
 const h=f>>BigInt(mu), b=h^(h<<1n);
 if(rem((1n<<BigInt(p))^1n,b))throw Error('period '+n);
 for(let k=1;k<p;k++)if(p%k===0&&!rem((1n<<BigInt(k))^1n,b))throw Error('nonminimal '+n);
 if(n===8&&new Set(sig).size!==p)throw Error('unexpected degree multiset repetition');
 rows.push([n,mu,p]);
}
console.log(rows);