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

const patterns={
  6:["001010011011","001011100011",6,1],
  7:["001001001001","000010110100",5,2],
  8:["001101100101","001100011101",6,2],
 18:["001010011011","000001111000",6,1],
 19:["001001001001","001011111101",5,2],
 20:["001101100101","001100011101",6,2]
};
function word(s,n){
  return [0,...Array.from({length:n},(_,i)=>Number(s[i%s.length]))];
}
function prefix(a){
  const b=[0];
  for(let i=1;i<a.length;i++)b.push(b[i-1]^a[i]);
  return b;
}
function heightData(a,n){
  const P=prefix(a);
  const F=i=>(Math.floor((n-1)/2)-Math.floor((i-1)/2))&1;
  const Q=prefix(a.map((x,i)=>x&F(i)));
  const H=a.map((_,i)=>i===0?0:(F(i)&P[i-1])^Q[n]^Q[i]);
  const R=prefix(H);
  return {
   u:i=>P[n]^P[i-1]^P[n-i],
   f:i=>a[i]^a[n+1-i],
   x:a=>H[a]^H[n+1-a],
   y:a=>R[n-a]^R[a-1]
  };
}
function value(a,r,i){
  const P=prefix(a);
  return P[r]^P[i-1]^P[r-i];
}
function check(n){
 const [s,t,r,i]=patterns[n%24];
 const v=word(s,n),w=word(t,n),q=w.map((a,j)=>a^v[j]);
 const data=[v,w,q].map(x=>heightData(x,n));
 const tests=[[0,0],[1,2]];
 let boundary=0,pairings=0;
 for(const [i,j] of tests){
  const x=data[i],y=data[j];
  for(let a=1;a<=n;a++){
   if((x.u(a)^y.f(a))||(y.u(a)^x.f(a)))throw Error('boundary '+n+' '+a);
   boundary+=2;
  }
  for(let a=1;a<=Math.floor(n/2);a++){
   if((x.x(a)^y.y(a)^y.u(a))||(x.y(a)^y.x(a)^x.u(a)))throw Error('radical '+n+' '+a);
   pairings+=2;
  }
 }
 const endpoints=[i,i+1].map(j=>[value(v,r,j),value(w,r,j)]);
 if((endpoints[0][0]&endpoints[1][1])===(endpoints[0][1]&endpoints[1][0]))throw Error('edge '+n);
 return {boundary,pairings,endpoints};
}
let boundary=0,pairings=0;
for(let n=96;n<144;n++)if(patterns[n%24]){
 const result=check(n);
 boundary+=result.boundary;pairings+=result.pairings;
}
for(const n of [6,7,8,18,19,20])console.log({n,...check(n)});
console.log({representativeOrders:12,boundary,pairings});

function fixes(n,r,i){
 const [a,b]=patterns[n%24],u=word(a,r),v=word(b,r);
 return (value(u,r,i)&value(v,r,i+1))^(value(v,r,i)&value(u,r,i+1));
}
for(const n of [6,7,8]){
 let E=0,L=0,J=0,K=0;
 for(let a=1;a<=12;a++)for(let b=1;b<=12;b++){
  const hit=fixes(n,24+a,b);
  if(hit!==fixes(n+12,24+a,b))throw Error('weight pattern after 12');
  E+=hit;
  L+=hit*+(b<a);
  J+=hit*+(a<=n);
  K+=hit*+(a<=n&&b<a);
 }
 const expected={6:[46,18,20,2],7:[56,32,26,8],8:[48,22,32,8]}[n];
 if([E,L,J,K].some((value,i)=>value!==expected[i]))throw Error('count formula');
}
function verifyAllSmallEdges(n){
 const {vertices,edges}=graph(n);
 const bits=vertices.map((_,i)=>1n<<BigInt(i)),next=vertices.map(()=>[]);
 for(const [i,j] of edges)next[i].push(j);
 const memo=new Map([[0n,1n]]);
 function count(mask){
  if(memo.has(mask))return memo.get(mask);
  const start=bits.findIndex(bit=>(bit&mask)!==0n);
  let answer=0n;
  for(const v of next[start])if(mask&bits[v])answer+=count(mask^bits[start]^bits[v]);
  memo.set(mask,answer);
  return answer;
 }
 const full=(1n<<BigInt(bits.length))-1n,B=count(full);
 let repairs=0,checked=0;
 for(const [i,j] of edges){
  const {r,x}=vertices[i];
  if(vertices[j].r!==r)continue;
  const row=Math.min(r+1,2*n-r);
  const column=(x+row+1)/2;
  const adjusted=B+2n*count(full^bits[i]^bits[j]);
  const sharp=(adjusted>>BigInt(n>>1))&1n;
  if(sharp!==BigInt(fixes(n,row,column)))throw Error('matching check at '+n+','+r+','+column);
  repairs+=Number(sharp);checked++;
 }
 return {n,repairs,checked};
}
for(const n of [6,7,8])console.log(verifyAllSmallEdges(n));
