// Enumerate unicyclic graphs up to isomorphism and check the extrema table.
const text=console.log;

const rooted=[[],["()"]];
for(let n=2;n<=11;n++){
 let options=rooted.flat().sort(), list=[];
 function collect(left,i,pre){
  if(!left){list.push("("+pre+")");return;}
  for(let j=i;j<options.length;j++){let t=options[j],k=t.length/2;if(k<=left)collect(left-k,j,pre+t);}
 }
 collect(n-1,0,"");rooted[n]=list;
}
function poly(T,n){
 let E=Array(n).fill(0),c=T.length,j=c;
 function edge(i,j){E[i]|=1<<j;E[j]|=1<<i}
 for(let i=0;i<c;i++){
  edge(i,(i+1)%c);
  let st=[i];
  for(let k=1;k<T[i].length-1;k++) {
   if(T[i][k]==="("){edge(st.at(-1),j);st.push(j++);}
   else st.pop();
  }
 }
 let p=E.filter(x=>(x&(x-1))===0).length;
 const P=Array(n+1).fill(0),full=(1<<n)-1,pop=x=>{let s=0;for(;x;x&=x-1)s++;return s};
 for(let b=1;b<=full;b++){
  let z=b&-b;
  while(true){let u=z;
   for(let r=z;r;r&=r-1)u|=E[31-Math.clz32(r&-r)]&b;
   if(u===z)break;z=u;}
  if(z!==b)continue;
  while(true){let u=z;
   for(let r=z;r;r&=r-1){let w=E[31-Math.clz32(r&-r)]&~z;if((w&(w-1))===0)u|=w;}
   if(u===z)break;z=u;}
  if(z===full)P[pop(b)]++;
 }
 return [p,P];
}
for(let n=3;n<=11;n++){
 let groups=Array.from({length:n},()=>[]),tot=0;
 function check(a){
   let k=a.join(" ");
   for(let rot=0;rot<a.length;rot++){
    let b=a.slice(rot).concat(a.slice(0,rot));
    if(b.join(" ")<k||b.reverse().join(" ")<k)return;
   }
   let [p,P]=poly(a,n);groups[p].push(P);tot++;
 }
 function cycle(left,remaining,a){
  if(!remaining){if(!left)check(a);return;}
  for(let i=1;i<=left-remaining+1;i++)for(let t of rooted[i])cycle(left-i,remaining-1,[...a,t]);
 }
 for(let c=3;c<=n;c++)cycle(n,c,[]);
 const ge=(u,v)=>u.every((a,i)=>a>=v[i]), result=[];
 for(let p=0;p<groups.length;p++)if(groups[p].length){
  const g=groups[p],lo=+g.some(u=>g.every(v=>ge(v,u))),hi=+g.some(u=>g.every(v=>ge(u,v)));
  if(lo!==(p<=1?1:0)||hi!==(p===0||p===1&&n<=6?1:0))throw Error([n,p,lo,hi]);
  result.push([p,g.length,lo,hi]);
 }
 text([n,tot,result]);
}
