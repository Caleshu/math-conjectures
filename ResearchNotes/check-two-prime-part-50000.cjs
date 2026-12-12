const L=Number(process.argv[2]||50000), method=process.argv[3]||'binary';
const comp=new Uint8Array(L+1);
for(let p=2;p*p<=L;p++)if(!comp[p])for(let j=p*p;j<=L;j+=p)comp[j]=1;
const pow=(z,v)=>z**BigInt(v);
function root(A,v,bits){
 if(method==='float'){
  let z=BigInt(Math.floor(Math.pow(Number(A),1/v)));
  while(pow(z,v)>A)--z;
  while(pow(z+1n,v)<=A)++z;
  return z;
 }
 let lo=1n,hi=1n<<BigInt(Math.ceil(bits/v));
 while(lo+1n<hi){const m=(lo+hi)>>1n;if(pow(m,v)<=A)lo=m;else hi=m;}
 return lo;
}
const cnt={P:0,A:0,root:0,gap:0,beta:0,witness:0}; const witnesses=[];
for(let p=2;p<=L;p++)if(!comp[p]){
 const a=BigInt(p);
 for(let P=a,al=1;P<=L;P*=a,al++){
  cnt.P++;
  for(let A=a,u=1;u<=6*al;u++,A*=a){
   cnt.A++;
   const bits=A.toString(2).length;
   for(let v=3;v<=bits;v++){
    cnt.root++;
    const z=root(A,v,bits), b=z+1n,C=pow(b,v),e=C-A;
    if(!(pow(z,v)<=A&&A<C))throw Error('root');
    if(C>=2n*A||b%a===0n)continue;
    const beta0=Math.ceil(v/3), beta1=Math.floor((v-1)/2);
    let Q=pow(b,beta0);
    // Even the smallest permitted Q must be below P^3+1, and satisfy the necessary weak gap.
    if(Q>P**3n||e*e*(P*Q)**3n>=C*C)continue;
    cnt.gap++;
    for(let beta=beta0;beta<=beta1;beta++,Q*=b){
     if(Q<=P)continue;
     const B=P*Q,N=B**3n;
     if(e*e*N>=C*C)break;
     cnt.beta++;
     const y=N*e/C,d=N-y;
     if(y*y>=d||N*y*y<B*B*d)continue;
     if((N*y*y)%d!==0n)throw Error('integrality');
     witnesses.push({p,al,b:String(b),beta,z:String(B)});cnt.witness++;
    }
   }
  }
 }
}
console.log(JSON.stringify({L,method,cnt,witnesses}));
if (cnt.gap !== 0) process.exitCode = 1;
