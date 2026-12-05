
const P1 = [1n,0n,-8n,0n,8n];
const P2 = [1n,-16n,48n,-64n,32n];
const P4 = [1n,-155776n,1198848n,-17721344n,183134208n,-1051525120n,3925475328n,-10958667776n,26417299456n,-62243471360n,143948513280n,-295815872512n,488015659008n,-601295421440n,515396075520n,-274877906944n,68719476736n];

// Multiplication by 2+u+v+w in Z[u,v,w] with
// u²=2, v²=8u, w²=4(2+u)v. The degree-16 polynomial is
// the characteristic polynomial of that multiplier with X replaced by X².
function scaledLevelEight() {
  const basisProduct = (i,j) => {
    const out=Array(8).fill(0n);
    function put(a,b,c,m) {
      if(c>=2){put(a,b+1,c-2,8n*m);put(a+1,b+1,c-2,4n*m);return;}
      if(b>=2){put(a+1,b-2,c,8n*m);return;}
      if(a>=2){put(a-2,b,c,2n*m);return;}
      out[a+2*b+4*c]+=m;
    }
    put((i&1)+(j&1),((i>>1)&1)+((j>>1)&1),((i>>2)&1)+((j>>2)&1),1n);
    return out;
  };
  const columns=Array.from({length:8},(_,i)=> {
    const col=Array(8).fill(0n);col[i]=2n;
    for(const j of [1,2,4])basisProduct(i,j).forEach((u,k)=>{col[k]+=u;});
    return col;
  });
  const step=col=>Array.from({length:8},(_,i)=>col.reduce((s,c,j)=>s+c*columns[j][i],0n));
  let rows=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>i===j?1n:0n));
  const traces=[8n],coeff=[1n];
  for(let k=1;k<=8;k++){
    rows=rows.map(step);traces.push(rows.reduce((s,col,i)=>s+col[i],0n));
    const numerator=coeff.reduce((s,c,i)=>s+c*traces[k-i],0n);
    if(numerator%BigInt(k))throw Error("Newton identity did not divide");
    coeff.push(-numerator/BigInt(k));
  }
  const out=Array(17).fill(0n);
  coeff.forEach((c,i)=>{out[16-2*i]=c;});
  return out;
}

function factorDegrees(poly,p) {
  const mod=x=>((x%p)+p)%p;
  const trim=a=>{while(a.length&&!a.at(-1))a.pop();return a;};
  const inv=x=>{for(let y=1;y<p;y++)if(mod(x*y)===1)return y;throw Error("nonunit");};
  const f=poly.map(c=>mod(Number(c%BigInt(p))));
  const rem=(a,b)=>{const z=a.slice(),u=inv(b.at(-1));for(let i=z.length-1;i>=b.length-1;i--){const c=mod(z[i]*u);if(c)for(let j=0;j<b.length;j++)z[i-b.length+1+j]=mod(z[i-b.length+1+j]-c*b[j]);}return trim(z);};
  const gcd=(a,b)=>{while(b.length)[a,b]=[b,rem(a,b)];return a.length-1;};
  if(gcd(f,trim(f.slice(1).map((c,i)=>mod(c*(i+1))))))return null;
  const mul=(a,b)=>{const out=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)out[i+j]+=a[i]*b[j];return rem(out.map(mod),f);};
  const pow=(a,b)=>{let out=[1];while(b){if(b&1)out=mul(out,a);b>>=1;if(b)a=mul(a,a);}return out;};
  const degrees=[];let x=[0,1],used=0;
  for(let k=1;used<f.length-1;k++){
    x=pow(x,p);
    const z=x.slice();while(z.length<2)z.push(0);z[1]=mod(z[1]-1);
    const newDegree=gcd(f,trim(z))-degrees.filter(d=>k%d===0).reduce((s,d)=>s+d,0);
    if(newDegree%k||k>=f.length)throw Error("Frobenius gcd mismatch");
    for(let i=0;i<newDegree/k;i++)degrees.push(k);
    used+=newDegree;
  }
  return degrees;
}

function predicted(k,p) {
  const cyc=p%16===1||p%16===15?1:p%16===7||p%16===9?2:4;
  if(k===1)return Array(4/cyc).fill(cyc);
  const d=2**k;
  let base;
  if(p%4===1){
    let even=0;
    for(let b=2;b*b<p;b+=2){if(Number.isInteger(Math.sqrt(p-b*b))){even=b;break;}}
    if(!even)throw Error("split prime has no Gaussian representative");
    let valuation=0;while(even%2===0){valuation++;even/=2;}
    const step=2**Math.max(0,k+1-valuation);
    base=Array(d/step).fill(step);
  }else {
    base=p%8===7?[1,1,...Array((d-2)/2).fill(2)]:Array(d/2).fill(2);
  }
  if(k%2===0)return base;
  return base.flatMap(step=>{const lcm=Math.max(step,cyc);return Array(2*step/lcm).fill(lcm);}).sort((a,b)=>a-b);
}

const counts=[];
for(const [k,poly] of [[1,P1],[2,P2],[3,scaledLevelEight()],[4,P4]]) {
  let checked=0;const nonSquarefree=[];
  for(let p=3;p<=499;p+=2) {
    if(Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).some(i=>p%i===0))continue;
    const actual=factorDegrees(poly,p), expected=predicted(k,p);
    if(actual===null){nonSquarefree.push(p);continue;}
    if(actual.join()!==expected.join())throw Error(`k=${k}, prime=${p}: ${actual} vs ${expected}`);
    checked++;
  }
  counts.push({k,checked,nonSquarefree});
}
console.log(JSON.stringify({counts,scaledLevelEight:scaledLevelEight().map(String)}));
