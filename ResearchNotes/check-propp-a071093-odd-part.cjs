'use strict';

function unit(n,power=16){
 const N=n*(n+1)/2, rows=Array.from({length:N},()=>new Map()), active=new Uint8Array(N).fill(1);
 let modulus=2*power, mask=modulus-1, count=N, oddPart=1, exponent=0;
 function set(i,j,u){
  if(i===j)return;
  const value=u&mask;
  if(value){rows[i].set(j,value);rows[j].set(i,(-value)&mask);}
  else {rows[i].delete(j);rows[j].delete(i);}
 }
 const idx=(r,i)=>r*(r-1)/2+i;
 for(let r=1;r<=n;r++)for(let i=0;i<r;i++){
   const a=idx(r,i);
   if(i+1<r)set(a,a+1,r%2?1:-1);
   if(r<n){set(a,idx(r+1,i),1);set(a,idx(r+1,i+1),r%2?-1:1);}
 }
 while(count){
  let pivot=-1, partner=-1;
  for(let i=0;i<N&&pivot<0;i++){
   if(!active[i])continue;
   for(const [j,value] of rows[i])if(j>i&&(value&1)){pivot=i;partner=j;break;}
  }
  if(pivot<0){
   if(modulus===power)throw Error("second global division at "+n);
   modulus=power;mask=modulus-1;exponent+=count/2;
   for(let i=0;i<N;i++)for(const [j,value] of rows[i])rows[i].set(j,value/2);
   continue;
  }
  let between=0;
  for(let i=pivot+1;i<partner;i++)between+=active[i];
  if(between&1)oddPart=-oddPart;
  const orientation=rows[pivot].get(partner);
  oddPart=(oddPart*orientation)&mask;
  let inverse=1;
  while((orientation*inverse&mask)!==1)inverse+=2;
  const a=[...rows[pivot]].filter(([i])=>i!==partner);
  const b=[...rows[partner]].filter(([i])=>i!==pivot);
  for(const [i,v] of a){
   const coefficient=(-v*inverse)&mask;
   for(const [j,w] of b){
    if(i!==j)set(i,j,(rows[i].get(j)??0)+coefficient*w);
   }
  }
  for(const [i] of a)rows[i].delete(pivot);
  for(const [i] of b)rows[i].delete(partner);
  rows[pivot].clear();rows[partner].clear();
  active[pivot]=active[partner]=0;count-=2;
 }
 return [oddPart&(power-1),exponent];
}

const published=[1n,2n,6n,2196n,37004n,2317631400n,216893681800n,2326335506123418128n,1208982377794384163088n,2220650888749669503773432361504n,6408743336016148761893699822360672n,2015895925780490675949731718780144934779733312n,32307672245407537492814937397129549558917000333504n];
const limit=48;
const oddParts=[1];
for(let k=1;k<=limit;k++){
 const side=k%2?2*k+1:2*k;
 const [residue,exponent]=unit(side,256);
 if(exponent!==Math.ceil(k/2))throw Error("Unexpected valuation at index "+k);
 if(k<published.length&&residue!==Number((published[k]>>BigInt(exponent))&255n)){
   throw Error("OEIS count mismatch at index "+k);
 }
 oddParts.push(residue);
}
for(const [modulus,period,bound] of [[8,8,48],[16,16,48],[32,32,48],[16,8,48],[32,16,48],[64,32,48],[4,8,48]]){
 for(let k=0;k+period<=bound;k++){
  if((oddParts[k]-oddParts[k+period])&(modulus-1))throw Error("Period mismatch at index "+k);
 }
 console.log([modulus,period,bound].join(" "));
}
