// Exact moments for orders one through three of the black-first Aztec rule.
function moments(n) {
  const black=[], white=new Map();
  for(let u=-n;u<=n;u++)for(let v=-n;v<=n;v++){
    if((u&1)===(v&1))continue;
    if(u&1)black.push([u,v]);
    else white.set(u+','+v,white.size);
  }
  const masks=black.map(([u,v])=>{
    let m=0;
    for(const a of [-1,1])for(const b of [-1,1]){
      const j=white.get((u+a)+','+(v+b));
      if(j!==undefined)m|=1<<j;
    }
    return m;
  });
  const B=black.length, full=(1<<B)-1, pack=1<<white.size;
  const count=new Uint8Array(1<<B), around=new Uint16Array(1<<B);
  const idx=b=>31-Math.clz32(b);
  for(let s=1;s<=full;s++){
    const b=s&-s;
    count[s]=count[s^b]+1;
    around[s]=around[s^b]|masks[idx(b)];
  }
  const den=[1n], memo=new Map();
  for(let k=1;k<=B;k++)den.push(den[k-1]*12n*BigInt(k));
  function walk(s,o) {
    if(!s)return [0n,0n];
    o&=around[s];
    const key=s*pack+o;
    if(memo.has(key))return memo.get(key);
    const restDen=den[count[s]-1];
    let first=0n,second=0n;
    for(let v=s;v;v&=v-1){
      const b=v&-v, ns=s^b, free=masks[idx(b)]&~o;
      if(!free){
        const [x,y]=walk(ns,o);first+=12n*x;second+=12n*y;
        continue;
      }
      let j=0, a=0n,c=0n;
      for(let w=free;w;w&=w-1){
        const [x,y]=walk(ns,o|(w&-w));
        j++;a+=x+restDen;c+=y+2n*x+restDen;
      }
      first+=BigInt(12/j)*a;second+=BigInt(12/j)*c;
    }
    const value=[first,second];memo.set(key,value);return value;
  }
  const [a,c]=walk(full,0), D=den[B], N=D*c-a*a, Q=D*D;
  let p=Q,q=N;
  while(q)[p,q]=[q,p%q];
  return [N/p,Q/p,memo.size];
}
const expected=[
 '0/1',
 '44315159/167961600',
 '4516952216259039677202778215911/8182930678279588799777341440000',
];
for(let n=1;n<=3;n++){
  const [a,b,states]=moments(n), value=a+'/'+b;
  if(value!==expected[n-1])throw Error('order '+n+' mismatch: '+value);
  console.log({n,variance:value,states});
}
