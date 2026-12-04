function graph(n){
  const rows=Array.from({length:2*n},(_,r)=>Math.min(r+1,2*n-r));
  const vertices=[],lookup=new Map();
  for(let r=0;r<2*n;r++)for(let j=0;j<rows[r];j++){
    const x=2*j-rows[r]+1;
    lookup.set(r+','+x,vertices.length);vertices.push({r,x});
  }
  const edges=[];
  for(let i=0;i<vertices.length;i++){
    const {r,x}=vertices[i];
    const other=r===n-1?[[r+1,x]]:[[r+1,x-1],[r+1,x+1]];
    other.push([r,x+2]);
    for(const [q,y] of other){
      const j=lookup.get(q+','+y);
      if(j===undefined)continue;
      edges.push([i,j]);
    }
  }
  return {vertices,edges};
}
function signedMatrix(g,weight){
  const n=g.vertices.length;
  const matrix=Array.from({length:n},()=>Array(n).fill(0n));
  for(const [i,j] of g.edges){
    const {r,x}=g.vertices[i];
    const next=g.vertices[j];
    let forward;
    if(next.r===r) forward=r%2===0;
    else if(next.x===x) forward=true;
    else forward=next.x>x && r%2===0;
    matrix[i][j]=(forward?1n:-1n)*BigInt(next.r===r?weight(r,x):1);
    matrix[j][i]=-matrix[i][j];
  }
  return matrix;
}
function exactMatches(g,weight){
  const matrix=signedMatrix(g,weight);
  if(!matrix.length)return 1n;
  let former=1n;
  for(let i=0;i<matrix.length;i+=2){
    let partner=i+1;
    while(partner<matrix.length&&!matrix[i][partner])partner++;
    if(partner===matrix.length)return 0n;
    if(partner!==i+1){
      [matrix[i+1],matrix[partner]]=[matrix[partner],matrix[i+1]];
      for(const row of matrix)[row[i+1],row[partner]]=[row[partner],row[i+1]];
    }
    const current=matrix[i][i+1];
    for(let j=i+2;j<matrix.length;j++)for(let k=j+1;k<matrix.length;k++){
      const next=current*matrix[j][k]-matrix[i][j]*matrix[i+1][k]+matrix[i][k]*matrix[i+1][j];
      if(next%former)throw Error('nonintegral Pfaffian step');
      matrix[j][k]=next/former;
      matrix[k][j]=-matrix[j][k];
    }
    former=current;
  }
  return former<0n?-former:former;
}


function exponent(x){
 if(!x)return Infinity;
 let k=0;
 while((x&1n)===0n){x>>=1n;k++;}
 return k;
}
function brute(g,weight){
 const bits=g.vertices.map((_,i)=>1n<<BigInt(i)),a=g.vertices.map(()=>[]);
 for(const [i,j] of g.edges){
  const {r,x}=g.vertices[i],w=BigInt(g.vertices[j].r===r?weight(r,x):1);
  if(w)a[i].push([j,w]);
 }
 const memo=new Map([[0n,1n]]);
 function count(mask){
  if(memo.has(mask))return memo.get(mask);
  const i=bits.findIndex(x=>Boolean(mask&x));
  let result=0n;
  for(const [j,w] of a[i])if(mask&bits[j])result+=w*count(mask^bits[i]^bits[j]);
  memo.set(mask,result);
  return result;
 }
 return count((1n<<BigInt(bits.length))-1n);
}
let cases=0,bruteCases=0;
for(let n=1;n<=14;n++)for(let parity=0;parity<=1;parity++)for(let serial=0;serial<3;serial++){
 const g=graph(n),h=n>>1;
 const weight=(r,x)=>parity+2*((r*13+Math.abs(x+1)*7+serial*11)%5)+(x+1>0?4*((r+serial)&1):0);
 const count=exactMatches(g,weight);
 const sharp=parity?![6,7,8].includes(n%12):(n%2===1||n===2);
 if((exponent(count)===h)!==sharp||exponent(count)<h)throw Error('weighted sharpness order '+n);
 if(n<=5){
  if(brute(g,weight)!==count)throw Error('unsigned count order '+n);
  bruteCases++;
 }
 cases++;
}
const witnesses=[];
for(const n of [6,7,8]){
 const g=graph(n),h=n>>1;
 let chosen;
 for(const [i,j] of g.edges){
  const {r,x}=g.vertices[i];
  if(g.vertices[j].r!==r||x===-1)continue;
  const weight=(t,y)=>t===r&&y===x?3:1;
  const count=exactMatches(g,weight);
  if(exponent(count)!==h)continue;
  chosen={n,row:r+1,leftCoordinate:x,count:String(count)};
  if(brute(g,weight)!==count)throw Error('independent witness count order '+n);
  break;
 }
 if(!chosen)throw Error('missing tested witness order '+n);
 witnesses.push(chosen);
}
console.log({cases,bruteCases,witnesses});
