function scan(B,n){
 const [A,Bb,C]=B, H=Array(A*Bb).fill(0);
 let total=0, eligible=0, best=-1;
 function test(){
   // Require all unit vectors; a real compressed set must use every coordinate.
   if(H[0]<2 || !H[1] || !H[Bb])return;
   total++;
   const e=[0,0,0], t=[0,0,0];
   function line(k,i){e[i]+= k<=2 ? k*(k-1)/2 : 3*k-6; t[i]+=k*(k-1)*(k-2)/6;}
   for(let a=0;a<A;a++)for(let b=0;b<Bb;b++)line(H[a*Bb+b],2);
   for(let b=0;b<Bb;b++)for(let c=0;c<C;c++){
      let k=0;for(let a=0;a<A;a++)k+=+(H[a*Bb+b]>c);line(k,0);
   }
   for(let a=0;a<A;a++)for(let c=0;c<C;c++){
      let k=0;for(let b=0;b<Bb;b++)k+=+(H[a*Bb+b]>c);line(k,1);
   }
   if(e.some(x=>x<10)||t.some(x=>x<4))return;
   eligible++; best=Math.max(best,e[0]+e[1]+e[2]);
 }
 function visit(k,left){
   if(left===0){H.fill(0,k);test();return;}
   if(k===H.length)return;
   const a=Math.floor(k/Bb), b=k%Bb;
   let hi=Math.min(left,C,a?H[k-Bb]:C,b?H[k-1]:C);
   for(let h=0;h<=hi;h++){H[k]=h;visit(k+1,left-h);}
 }
 visit(0,n);
 return [B,n,total,eligible,best];
}
const expected={
 13:[[[4,4,5],878,0,-1]],
 14:[[[4,4,6],1477,0,-1],[[4,5,5],1655,0,-1]],
 15:[[[4,4,7],2329,8,32],[[4,5,6],2807,14,32],[[5,5,5],3153,24,32]],
 16:[[[4,4,8],3571,96,36],[[4,5,7],4530,142,36],[[4,6,6],4852,152,36],[[5,5,6],5465,221,36]]
};
for(const [key,rows] of Object.entries(expected)){
 const n=Number(key);
 for(const [B,N,k,e] of rows){
  const out=scan(B,n);
  if(JSON.stringify(out)!==JSON.stringify([B,n,N,k,e])||e>=2*n+6)throw Error(JSON.stringify(out));
  console.log(JSON.stringify(out));
 }
}

