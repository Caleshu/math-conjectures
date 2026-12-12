const LIMIT=10000000;
const comp=new Uint8Array(LIMIT+1);comp[0]=comp[1]=1;
for(let p=2;p*p<=LIMIT;p++)if(!comp[p])for(let q=p*p;q<=LIMIT;q+=p)comp[q]=1;
function floorCubeFloat(x){
 let a=BigInt(Math.floor(Math.cbrt(Number(x))));
 while(a**3n>x)a--;
 while((a+1n)**3n<=x)a++;
 return a;
}
function floorCubeNewton(x){
 let a=1n<<BigInt(Math.ceil(x.toString(2).length/3));
 for(;;){let b=(2n*a+x/(a*a))/3n;if(b>=a)return a;a=b;}
}
let count=0, candidates=[];
for(let w=2;w<=LIMIT;w++)if(!comp[w]){
 const q=BigInt(w), q4=q**4n;
 for(const [j,n] of [[4,q4],[5,q4*q]]){
  const a=floorCubeFloat(n), b=floorCubeNewton(n);
  if(a!==b||a**3n>n||(a+1n)**3n<=n)throw Error('root');
  const p=a+1n,v=p**3n-n;
  if(j===4 ? v*v<q : v<q) candidates.push({j,p:p.toString(),q:w,v:v.toString()});
 }
 count++;
}
if(count!==664579)throw Error('sieve count');
if(candidates.length!==0)throw Error(JSON.stringify(candidates));
const bound=floorCubeNewton(BigInt(LIMIT)**7n);
if(bound!==21544346900318837n||bound**3n>BigInt(LIMIT)**7n||
   (bound+1n)**3n<=BigInt(LIMIT)**7n)throw Error('base bound');
console.log({primesChecked:count,candidates:candidates.length,baseBound:bound.toString()});
