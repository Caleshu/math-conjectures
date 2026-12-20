function scan17(B){
 const n=17,C=B[0]*B[1]*B[2],m=[1,B[0],B[0]*B[1]],ind=[0,...m], chosen=new Set(ind);
 const P=Array.from({length:C},(_,k)=>B.map((x,i)=>Math.floor(k/m[i])%x));
 let all=0, initial=0, survivors=0;
 function run(k){
  if(chosen.size<n){for(let v=k;v<C;v++) if(!chosen.has(v) && P[v].every((x,i)=>!x || chosen.has(v-m[i]))){chosen.add(v);run(v+1);chosen.delete(v);}return;}
  all++;
  const E=[0,0,0],T=[0,0,0],Q=[0,0,0];
  for(const v of chosen){
   const [a,b,c]=P[v];Q[0]+=a*b;Q[1]+=a*c;Q[2]+=b*c;
   P[v].forEach((x,i)=>{E[i]+=Math.min(x,3);T[i]+=x*(x-1)/2;});
  }
  const sumE=E[0]+E[1]+E[2];if(E.some(e=>e<10)||T.some(t=>t<4)||sumE<40)return;initial++;
  for(let j=2;2*j<=T[0];j++)for(let k=2;2*k<=T[1];k++)for(let l=2;2*l<=T[2];l++){
   const S=j+k+l;if(34+S>sumE)continue;
   for(let g=1;34+S+4*(g-1)<=sumE;g++){
    const R=17-S+2*(g-1);
    for(let a=0;a<=Math.min(R,Q[0]);a++)for(let b=0;b<=Math.min(R-a,Q[1]);b++){
      const c=R-a-b;if(c>Q[2])continue;
      const X=[a+b,a+c,b+c],r=[j,k,l];
      if(X.every((x,i)=>x>=3 && x+3*r[i]>=10 && x+3*r[i]<=E[i])){survivors++;return;}
    }
   }
  }
 }
 run(0);return [B,all,initial,survivors];
}
for(const [B,x,y] of [[[4,4,9],5304,9],[[4,5,8],7013,14],[[4,6,7],7865,20],[[5,5,7],8907,19],[[5,6,6],9540,26]]){
 const out=scan17(B);if(JSON.stringify(out)!==JSON.stringify([B,x,y,0]))throw Error(JSON.stringify(out)); console.log(JSON.stringify(out));
}
