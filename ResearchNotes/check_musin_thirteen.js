'use strict';
// Run with node check_musin_thirteen.js.
// 1. Coordinate-compressed upper bounds, sorted alphabets of total size at most 12.
function maxDown(bounds,N=12){
 const dims=bounds.length,mult=[1]; for(let i=1;i<dims;i++)mult.push(mult.at(-1)*bounds[i-1]);
 const size=mult.at(-1)*bounds.at(-1),point=Array.from({length:size},(_,j)=>bounds.map((b,i)=>Math.floor(j/mult[i])%b));
 const rank=point.map(p=>p.reduce((a,b)=>a+b,0)),pred=point.map((p,i)=>p.map((v,j)=>v?i-mult[j]:-1).filter(j=>j>=0));
 const present=new Set([0,...mult]); const choices=point.map((_,i)=>i).filter(i=>!present.has(i));
 let best=-1,num=0,opts=[],nodes=0;
 function go(ix,k,E){
  nodes++;
  if(k===N){num++;if(E>=best){if(E>best){opts=[];best=E;}if(opts.length<10)opts.push([...present].map(i=>point[i]));}return;}
  for(let j=ix;j<choices.length;j++){let v=choices[j];if(pred[v].every(i=>present.has(i))){present.add(v);go(j+1,k+1,E+rank[v]);present.delete(v);}}
 }
 go(0,dims+1,dims);return {bounds,best,num,opts,nodes};
}
function partitions(n,k,min=2){
 if(!k)return n===0?[[]]:[];
 let out=[];for(let i=min;i*k<=n;i++)for(let r of partitions(n-i,k-1,i))out.push([i,...r]);return out;
}
for(let d=4;d<=6;d++) for(let s=2*d;s<=12;s++)
 for(const b of partitions(s,d)){
  const {best,num}=maxDown(b); console.log(b.join(""),best,num);
 }

// 2. Two-cylinder enumeration.
function choose(n,k,fn,j=0,L=[]){if(!k){fn(L);return;}for(let i=j;i<=n-k;i++){L.push(i);choose(n,k-1,fn,i+1,L);L.pop();}}
function scan(D){
 let V=[];for(let i=0;i<2;i++)for(let j=0;j<2;j++)for(let k=0;k<D[2];k++)for(let l=0;l<D[3];l++)V.push([i,j,k,l]);
 let data={boxes:D,cores:0,sets:0,survivors:0,example:null,cap:-1};
 for(let x of [2,3])for(let y of [2,3])for(let a of [3,4])for(let b of [3,4]){
  if(a>D[x]||b>D[y])continue;
  const hitA=v=>v[1]===0&&v[5-x]===0&&v[x]<a;
  for(let w=0;w<D[5-y];w++)choose(D[y],b,B=>{
   const hitB=v=>v[0]===0&&v[5-y]===w&&B.includes(v[y]);
   let C=V.filter(v=>hitA(v)||hitB(v)),P=V.filter(v=>!hitA(v)&&!hitB(v));if(C.length>12)return;
   data.cores++;
   // Cylinder directions i and j have no other edges.
   let pool=[...C,...P],N=pool.map((u,k)=>pool.map((v,l)=>{let d=-1;for(let z=0;z<4;z++)if(u[z]!==v[z]){if(d!==-1)return -1;d=z;}if(d===0&&!(hitA(u)&&hitA(v))||d===1&&!(hitB(u)&&hitB(v)))return -1;return d;}));
   choose(P.length,12-C.length,L=>{
    data.sets++;
    let I=[...C.map((_,i)=>i),...L.map(i=>C.length+i)];
    let E=0,dirs=0;
    for(let i of I){let s=0;for(let j of I)if(N[i][j]>=0){s++;dirs|=1<<N[i][j];}
     if(s<3)return;E+=s;
    }
    if(dirs!==15)return;
    data.cap=Math.max(data.cap,E/2);
    if(E<48)return;
    data.survivors++;
    data.example??=[I.map(i=>pool[i]),x,y,a,b,w,[...B],E/2];
   });
  });
 }
 return data;
}

for(const d of [[2,2,2,5],[2,2,2,6],[2,2,3,5]])console.log(scan(d));
