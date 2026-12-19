// Exact certificate for all 541 length-five order patterns on compositions.
// Run with Node.js, no dependencies.
const text=console.log;

function match(m,a,b,c,d,e){
 let A=m[a]&-m[a];if(!A)return 0;
 let B=m[b]&(-2*A);B&=-B;if(!B)return 0;
 let C=m[c]&(-2*B);C&=-C;if(!C)return 0;
 let D=m[d]&(-2*C);D&=-D;if(!D)return 0;
 let E=m[e]&(-2*D);E&=-E;if(!E)return 0;
 if(m[e]&(-2*E))return 2;
 if(m[d]&(E-1)&(-2*D))return 2;
 if(m[c]&(D-1)&(-2*C))return 2;
 if(m[b]&(C-1)&(-2*B))return 2;
 if(m[a]&(B-1)&(-2*A))return 2;
 return 1;
}
function run(s,groups){
 const P=groups.flat(), counts=new Uint32Array(P.length), req=P.map(p=>{let v=[...p].map(x=>+x-1),n=Math.max(...v)+1,r=Array(n).fill(0);v.forEach(i=>r[i]++);return{v,n,r}});
 const a=[], b=[], M=new Int32Array(8), w=new Int8Array(31), O=new Uint8Array(2*P.length);
 function inventory(n){
   if(n<5)return;
   const T=[],C=[];
   function choose(j,k,rank){
    if(k){
      for(let h=j;h<=a.length-k;h++){C.push(h);choose(h+1,k-1,rank);C.pop()}
      return;
    }
    for(let i=0;i<req.length;i++){
      const p=req[i];if(p.n!==rank||p.r.some((r,k)=>r>b[C[k]]))continue;
      const [aa,bb,cc,dd,ee]=p.v.map(x=>C[x]);T.push(i,aa,bb,cc,dd,ee);
    }
   }
   for(let k=1;k<=Math.min(a.length,5);k++)choose(0,k,k);
   if(!T.length)return;
   function perm(j){
     if(j===n){
       let pal=true;for(let k=0;k<Math.floor(n/2);k++)if(w[k]!==w[n-1-k]){if(w[k]>w[n-1-k])return;pal=false;break}
       for(let k=0;k<T.length;k+=6){
         const i=T[k]*2,a=T[k+1],b=T[k+2],c=T[k+3],d=T[k+4],e=T[k+5];
         if(O[i]<2)O[i]+=match(M,a,b,c,d,e);
         if(!pal&&O[i+1]<2)O[i+1]+=match(M,e,d,c,b,a);
       }
       for(let k=0;k<P.length;k++){let i=2*k;counts[k]+=(O[i]===1)+(O[i+1]===1);O[i]=O[i+1]=0;}
       return;
     }
     const bit=1<<j;
     for(let i=0;i<a.length;i++)if(b[i]&&(j!==n-1||i>=w[0])){b[i]--;M[i]^=bit;w[j]=i;perm(j+1);M[i]^=bit;b[i]++;}
   }
   perm(0);
 }
 function part(rest,j,n){
    if(!rest){inventory(n);return;}
    for(let v=j;v<=rest;v++){
      if(a.at(-1)===v){b[b.length-1]++;part(rest-v,v,n+1);b[b.length-1]--;}
      else {a.push(v);b.push(1);part(rest-v,v,n+1);b.pop();a.pop();}
    }
 }
 part(s,1,0);
 const D=new Map(P.map((p,i)=>[p,counts[i]]));
 return [groups.flatMap(g=>{const Q=new Map();for(let p of g){let v=D.get(p);if(!Q.has(v))Q.set(v,[]);Q.get(v).push(p);}return [...Q.values()].filter(x=>x.length>1);}),Object.fromEntries(D)];
}
const canonical=p=>{const q=[...p].reverse().join("");return p<q?p:q};
const merge=new Map([["11211","11121"],["12322","12232"],["22122","21222"],["22123","21223"]]);
let all=new Set(), patterns=0;
for(let k=0;k<3125;k++){
 let a=[],z=k,mask=0;
 for(let j=0;j<5;j++){const d=z%5;z=Math.floor(z/5);a.push(d+1);mask|=1<<d;}
 if((mask&(mask+1))===0){patterns++;const p=canonical(a.join(""));all.add(merge.get(p)??p);}
}
if(patterns!==541||all.size!==273)throw Error("expected 273 candidate classes");
let groups=[[...all].sort()];
const separated=[];
for(let s=5;s<=25;s++){
 let [G,D]=run(s,groups);
 groups=G;
 const signatureCount=273-groups.reduce((z,g)=>z+g.length-1,0);
 separated.push(signatureCount);
 if(s>=18)text({s,signatureCount,unresolved:groups.length});
 if(s===25){
   const expected={12345:63403,32154:63405,24134:72646,24314:72647,34124:81588,34214:81587};
   if(Object.entries(expected).some(([p,n])=>D[p]!==n))throw Error("final witness counts differ");
   text({lastCounts:D,separated});
 }
}
if(groups.length)throw Error("unresolved");

