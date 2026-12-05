const faces=[
 {axis:0,sign:1},{axis:0,sign:-1},
 {axis:1,sign:1},{axis:1,sign:-1}
];
const parity=x=>((x%2)+2)%2;
const type=(face,n)=>parity(n)===(face.axis===0?1:0)?"B":"W";
const depth=(z,face,n)=>Math.floor((n-face.sign*z[face.axis])/2);
let boards=0, blackSites=0, cornerMappings=0, sideRows=0;
for(let n=1;n<=96;n++){
 const rows=faces.map(()=>new Map());
 const seen=new Set();
 let count=0;
 for(let a=-n;a<n;a++)for(let b=-n;b<n;b++){
  // The square [a,a+1] x [b,b+1] is fully inside the order-n diamond.
  const inside=Math.max(Math.abs(a),Math.abs(a+1))+Math.max(Math.abs(b),Math.abs(b+1))<=n+1;
  const z=[a+b+1,a-b];
  if(inside!==(Math.max(...z.map(Math.abs))<=n))throw Error("diamond coordinates");
  if(!inside||parity(a+b)!==0)continue;
  if(parity(z[0])!==1||parity(z[1])!==0)throw Error("black parity");
  if(seen.has(z.join(",")))throw Error("coordinate map is not injective");
  seen.add(z.join(","));
  count++;
  faces.forEach((face,i)=>{
   const d=depth(z,face,n), row=rows[i];
   row.set(d,(row.get(d)??0)+1);
  });
  for(const u of faces.slice(0,2))for(const v of faces.slice(2)){
   let x=u.sign*z[0], y=v.sign*z[1];
   // Reorder so the white boundary is the first coordinate.
   if(type(u,n)==="B")[x,y]=[y,x];
   x-=n;y-=n;
   const dW=type(u,n)==="W"?depth(z,u,n):depth(z,v,n);
   const dB=type(u,n)==="B"?depth(z,u,n):depth(z,v,n);
   if(x!==-1-2*dW||y!==-2*dB)throw Error("corner normalization");
   cornerMappings++;
  }
 }
 if(count!==n*(n+1))throw Error("black cell count");
 blackSites+=count;boards++;
 for(let i=0;i<4;i++){
  const isBlack=type(faces[i],n)==="B", rowWidth=isBlack?n:n+1, rowCount=isBlack?n+1:n;
  if(rows[i].size!==rowCount)throw Error("normal row count");
  for(let d=0;d<rowCount;d++)if(rows[i].get(d)!==rowWidth)throw Error("tangent row width");
  sideRows+=rowCount;
 }
}
console.log(JSON.stringify({boards,blackSites,cornerMappings,sideRows}));
