'use strict';
function graph(n,{reduce=false,removeAxisEnds=false,removeAxialEdge=false}={}){
  const rows=Array.from({length:2*n},(_,r)=>Math.min(r+1,2*n-r));
  const vertices=[],lookup=new Map();
  for(let r=0;r<2*n;r++)for(let j=0;j<rows[r];j++){
    const x=2*j-rows[r]+1;
    if(removeAxisEnds&&x===0&&(r===n-1||r===n))continue;
    lookup.set(r+','+x,vertices.length);vertices.push({r,x});
  }
  const axial=vertices.filter(v=>v.x===0);
  const cuts=new Set(reduce?axial.filter((_,i)=>i%2===0).map(v=>v.r):[]);
  const edges=[];
  for(let i=0;i<vertices.length;i++){
    const {r,x}=vertices[i];
    const other=r===n-1?[[r+1,x]]:[[r+1,x-1],[r+1,x+1]];
    other.push([r,x+2]);
    for(const [q,y] of other){
      const j=lookup.get(q+','+y);
      if(j===undefined)continue;
      if(removeAxialEdge&&x===0&&y===0)continue;
      if((x===0&&y>0&&cuts.has(r))||(y===0&&x>0&&cuts.has(q)))continue;
      edges.push([i,j]);
    }
  }
  return {vertices,edges};
}
function rankGF2({vertices,edges}){
 const n=vertices.length;
 const bits=Array.from({length:n},(_,i)=>1n<<BigInt(i));
 const rows=vertices.map(()=>0n);
 for(const [i,j] of edges){rows[i]|=bits[j];rows[j]|=bits[i];}
 const pivots=new Map();
 let nullity=0;
 for(let r of rows){
  while(r){
   const pivot=r&-r;
   if(!pivots.has(pivot)){pivots.set(pivot,r);break;}
   r^=pivots.get(pivot);
  }
  if(!r)nullity++;
 }
 return nullity;
}

function signedMatrix(g){
  const n=g.vertices.length;
  const matrix=Array.from({length:n},()=>Array(n).fill(0n));
  for(const [i,j] of g.edges){
    const {r,x}=g.vertices[i];
    const next=g.vertices[j];
    let forward;
    if(next.r===r) forward=r%2===0;
    else if(next.x===x) forward=true;
    else forward=next.x>x && r%2===0;
    matrix[i][j]=forward?1n:-1n;
    matrix[j][i]=-matrix[i][j];
  }
  return matrix;
}
function exactMatches(g){
  const matrix=signedMatrix(g);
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

const published="1,1,2,10,116,3212,209152,32133552,11631456480,9922509270288,19946786274879008,94492874103638971552,1054865198752147761744448".split(',').map(BigInt);
for (let n=0;n<=14;n++){
  const odd=n%2===1;
  const factor=1n<<BigInt(n>>1);
  const original=exactMatches(graph(n));
  const left=exactMatches(graph(n,{reduce:true,removeAxialEdge:odd}));
  const right=odd?exactMatches(graph(n,{reduce:true,removeAxisEnds:true})):0n;
  const restored=factor*((odd?2n:1n)*left+right);
  if(restored!==original)throw Error('reflection formula at '+n);
  if(n<published.length&&published[n]!==original)throw Error('published order '+n);
  console.log({n,original:String(original),quotient:String(original/factor)});
}
const notSharp=[];
for(let n=0;n<=80;n++){
  const nullity=rankGF2(graph(n,{reduce:true,removeAxisEnds:n%2===1}));
  if(nullity)notSharp.push([n,nullity]);
  const expected=[6,7,8].includes(n%12)?2:0;
  if(nullity!==expected)throw Error('finite observed pattern at '+n);
}
console.log({notSharp});
