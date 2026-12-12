function perm(a, fn, i=0) {
 if(i===a.length){fn(a);return;}
 for(let j=i;j<a.length;j++){[a[i],a[j]]=[a[j],a[i]];perm(a,fn,i+1);[a[i],a[j]]=[a[j],a[i]];}
}
function verify(r,s,seed){
 const n=r+s, count=Array.from({length:n},(_,i)=>i<r?2:1);
 const out=Array.from({length:n},()=>Array(n).fill(false));
 let state=seed;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){state=(Math.imul(1664525,state)+1013904223)>>>0;out[i][j]=!!(state>>>31);out[j][i]=!out[i][j];}
 const raw=[], reconstructed=[], direct=[], pull=new Map(), add=(a,k,x)=>{a[k]=(a[k]??0)+x;};
 const shift=o=>{let d=0;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(out[o[b]][o[a]])d+=count[o[a]];return d;};
 const lap=(a,L)=>{const p=[];let w=0;for(let k=0;k<a.length+L-1;k++){w+=(a[k]??0)-(a[k-L]??0);p.push(w);}return p;};
 const masses=o=>{let w=0;const f=[];for(let j of o){if(j<r)f.push(w+1);w+=count[j];}return f;};
 perm(Array.from({length:n},(_,i)=>i),o=>{
  const slots=[], ord=[];
  for(let j=0;j<n;j++)(o[j]<r?ord:slots).push(o[j]<r?o[j]:[j,o[j]]);
  const b=[];for(let i=0;i<Math.floor(r/2);i++)b.push([ord[i],ord[r-1-i]].sort((x,y)=>x-y));
  if(r%2)b.push(ord[Math.floor(r/2)]);
  const key=JSON.stringify([slots,b]);if(!pull.has(key))pull.set(key,{o:o.slice(),sh:[]});
  const d=shift(o);pull.get(key).sh.push(d);
  const p=masses(o).reduce(lap,[1]);p.forEach((x,k)=>add(raw,k+d,x));
 });
 let low=Infinity,high=-Infinity; const minPair=Math.floor(r/2);
 for(let {o,sh} of pull.values()){
  const a=[];for(let j=0;j<n;j++)if(o[j]<r)a.push(j);
  const d=shift(o), L=masses(o), gaps=[];let l=d;
  for(let i=0;i<minPair;i++){
   const v=o.slice(),j=a[i],k=a[r-1-i];[v[j],v[k]]=[v[k],v[j]];
   const u=shift(v)-d;
   if(Math.abs(u)>4*(r-2*(i+1))+2+3*s)throw Error("orbit gap bound");
   l+=Math.min(0,u);gaps.push(Math.abs(u));
  }
  let shifts=[l];
  for(let u of gaps)shifts=shifts.concat(shifts.map(a=>a+u));
  if(shifts.sort((a,b)=>a-b).some((v,i)=>v!==sh.sort((a,b)=>a-b)[i]))throw Error("orbit shifts");
  const product=L.reduce(lap,[1]);for(let k of shifts)product.forEach((x,j)=>add(reconstructed,j+k,x));
  const c2=2*l+gaps.reduce((a,b)=>a+b,0)+product.length-1;
  // Compute the doubled center separately from the singleton-slot identity.
  const sing=o.filter(v=>v>=r);
  let center2=2*r*(r-1)+s*r;
  for(let i=0;i<sing.length;i++){
   const x=sing[i], xSlot=o.indexOf(x);
   for(let j=i+1;j<sing.length;j++)if(out[sing[j]][x])center2+=2;
   for(let v=0;v<r;v++){
    if(out[v][x])center2+=2;
    let p=+(o.indexOf(v)<xSlot);
    const at=a.indexOf(o.indexOf(v)), opp=a[r-1-at];
    if(opp!==o.indexOf(v))p=(p+ +(opp<xSlot))/2;
    center2+=3*(out[x][v]?1:-1)*p;
   }
  }
  if(c2!==center2)throw Error("exact center identity");
  low=Math.min(low,c2);high=Math.max(high,c2);
 }
 if(high-low>3*s*r+s*(s-1))throw Error("center span");
 const rem=count.slice(), word=[];
 function words(){
  if(word.length===2*r+s){
   let val=0;
   for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){
    let k=0, prev=-1;
    for(let x of word)if(x===a||x===b){if(prev>=0&&out[x][prev])val+=k;prev=x;k++;}
   }
   add(direct,val,1);return;
  }
  for(let i=0;i<n;i++)if(rem[i]){rem[i]--;word.push(i);words();word.pop();rem[i]++;}
 }
 words();
 const max=Math.max(raw.length,direct.length,reconstructed.length);
 for(let i=0;i<max;i++)if((raw[i]??0)!==(direct[i]??0)||(raw[i]??0)!==(reconstructed[i]??0))throw Error("enumerators differ");
 return {r,s,seed,orbits:pull.size,words:direct.reduce((x,y)=>x+y,0),centerSpan:(high-low)/2};
}
const a=[verify(2,2,173),verify(3,2,157),verify(3,3,367),verify(4,2,253)];
// Check elementary endpoint constants with exact rational arithmetic.
function assert(b){if(!b)throw Error("bound");}
assert(4n*157n**2n*49n>19n*50n**2n*100n); // y >= 5/2
assert(3n*4n*157n**2n>4n*19n*50n**2n); // alpha b^2 >= 4/3
const q=(n,d=1)=>[BigInt(n),BigInt(d)];
const plus=(a,b)=>[a[0]*b[1]+a[1]*b[0],a[1]*b[1]], times=(a,b)=>[a[0]*b[0],a[1]*b[1]];
const lt=(a,b)=>a[0]*b[1]<a[1]*b[0];
const U=plus(plus(q(65*129,18*64*64),q(65,6*64*64)),q(1,12*64*64));
const G=plus(plus(q(2*65*66,3*64*64),q(5,128)),q(25,2*128*128));
assert(lt(U,q(1,8))&&lt(plus(U,G),q(1)));
const terms=(x,N)=>{let t=q(1),s=t;for(let i=1;i<=N;i++){t=times(t,times(x,q(1,i)));s=plus(s,t);}return s;};
assert(lt(q(500),terms(q(25,4),15)));
assert(lt(q(19*436*27,100*20*2*500),q(23,200))); // mid tail
assert(lt(q(1,8),times(q(81,200),plus(q(125,192),q(-3125,10240)))));
assert(49n*129n**2n<50n*128n**2n); // (129/128)/sqrt(2) < 5/7
assert(1024000n*5n**128n<7n**128n);
assert(7000n*256n**4n*16n<32n**128n);
console.log(JSON.stringify(a));
