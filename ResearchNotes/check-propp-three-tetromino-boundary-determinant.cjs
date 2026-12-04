function seam(n, mask, fromRight) {
  const matrix=Array.from({length:n},()=>new Int32Array(n));
  for(let seed=1;seed<=n;seed++){
    let prev=new Int32Array(n+2),row=new Int32Array(n+2),next=new Int32Array(n+2);
    row[1]=+(seed===1);
    for(let r=1;r<=n;r++){
      const sign=r%2?1:-1;
      if(r===n){
        for(let i=1;i<=r;i++){
          const within=sign*(row[i+1]-row[i-1])+sign*prev[i-1]+prev[i];
          matrix[i-1][seed-1]=(within+row[i])&mask;
        }
        break;
      }
      next[fromRight?r+1:1]=+(r+1===seed);
      for(let step=1;step<=r;step++){
        const i=fromRight?r+1-step:step;
        const within=sign*(row[i+1]-row[i-1])+sign*prev[i-1]+prev[i];
        if(fromRight)next[i]=(sign*next[i+1]+within)&mask;
        else next[i+1]=(sign*(next[i]-within))&mask;
      }
      [prev,row,next]=[row,next,prev];
    }
  }
  return matrix;
}
function seamValuation(n, power=20, fromRight=false){
  let mask=(1<<power)-1;
  const a=seam(n,mask,fromRight);
  let valuation=0,k=0;
  const pivots=[];
  while(k<n){
    let i=k,j=k;
    while(i<n){
      for(j=k;j<n;j++)if(a[i][j]&1)break;
      if(j<n)break;
      i++;
    }
    if(i===n){
      valuation+=n-k;
      pivots.push(n-k);
      if(mask===1)return {lowerBound:valuation,pivots};
      mask>>=1;
      for(i=k;i<n;i++)for(j=k;j<n;j++)a[i][j]>>=1;
      continue;
    }
    [a[k],a[i]]=[a[i],a[k]];
    if(k!==j)for(i=k;i<n;i++)[a[i][j],a[i][k]]=[a[i][k],a[i][j]];
    const unit=a[k][k];
    let inverse=1;
    for(let b=1;b<power;b*=2)inverse=Math.imul(inverse,2-Math.imul(unit,inverse))&mask;
    for(i=k+1;i<n;i++){
      const factor=Math.imul(a[i][k],inverse)&mask;
      if(factor)for(j=k+1;j<n;j++)a[i][j]=(a[i][j]-Math.imul(factor,a[k][j]))&mask;
    }
    k++;
  }
  return {valuation,pivots};
}

function exactSeamCount(n) {
  if(n===0)return 1n;
  const a=Array.from({length:n},()=>Array(n).fill(0n));
  for(let seed=1;seed<=n;seed++){
    let prev=[],row=[0n,BigInt(seed===1)];
    for(let r=1;r<=n;r++){
      const sign=r%2?1n:-1n;
      const next=[0n,BigInt(r+1===seed)];
      for(let i=1;i<=r;i++){
        const within=sign*((row[i+1]??0n)-row[i-1])
          +sign*(prev[i-1]??0n)+(prev[i]??0n);
        if(r<n)next.push(sign*(next[i]-within));
        else a[i-1][seed-1]=within+row[i];
      }
      [prev,row]=[row,next];
    }
  }
  let previous=1n;
  for(let k=0;k+1<n;k++){
    let i=k;
    while(i<n&&a[i][k]===0n)i++;
    if(i===n)return 0n;
    [a[i],a[k]]=[a[k],a[i]];
    const pivot=a[k][k];
    for(i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
      const numerator=pivot*a[i][j]-a[i][k]*a[k][j];
      if(numerator%previous!==0n)throw Error('nonintegral Bareiss division');
      a[i][j]=numerator/previous;
    }
    previous=pivot;
  }
  const value=a[n-1][n-1];
  return value<0n?-value:value;
}
const known="1,1,2,10,116,3212,209152,32133552,11631456480,9922509270288,19946786274879008,94492874103638971552,1054865198752147761744448,27750283524986166806054754496,1720324263368314210643406715107456".split(",").map(BigInt);
for(let n=0;n<known.length;n++){
  if(exactSeamCount(n)!==known[n])throw Error('exact count order '+n);
}
for(let n=0;n<=175;n++){
  if(n>14&&![6,7,8].includes(n%12))continue;
  const r=seamValuation(n);
  if(r.valuation===undefined)throw Error('insufficient precision');
  if([7,8].includes(n%12)&&r.valuation!==(n>>1)+1)throw Error('observed excess at '+n);
  if(n<known.length){
    let actual=known[n],valuation=0;
    while((actual&1n)===0n){actual>>=1n;valuation++;}
    if(r.valuation!==valuation)throw Error('valuation of exact count '+n);
  }
}
console.log({exactCounts:known.length,finiteResidueRange:175});

const first=seamValuation(342,20),last=seamValuation(342,18,true);
if(first.valuation!==181||last.valuation!==181)throw Error('order 342');
for(let n=18;n<=354;n+=24)if(seamValuation(n).valuation!==(n>>1)+2)throw Error('odd m order '+n);
console.log({order342Valuation:181,oddParameterRange:354});
