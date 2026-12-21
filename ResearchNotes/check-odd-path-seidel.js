function fast(n){
  const m=(n-1)/2;
  let x=Array(m).fill(0),seen=new Map(),states=[];
  while(!seen.has(x.join(""))){
    seen.set(x.join(""),states.length);
    states.push(x);
    const g=x.reduce((a,b)=>a^b,0),y=[];
    y[0]=x[0]^(x[0]&((m&1)^g^(x[1]||0)))^1^g;
    for(let i=1;i<m;i++)y[i]=(g&x[i])^((1^x[i])&(x[i-1]^(x[i+1]||0)));
    x=y;
  }
  const tau=seen.get(x.join(""));
  return {tau,p:states.length-tau,states};
}
function direct(n){
  let a=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Number(Math.abs(i-j)===1)));
  const m=(n-1)/2;
  const seen=new Map();let step=0,states=[];
  for(;;){
    const key=a.map(row=>row.join("")).join("");
    if(seen.has(key))return {tau:seen.get(key),p:step-seen.get(key),states};
    seen.set(key,step++);
    states.push(Array.from({length:m},(_,i)=>a[i][m]^Number(i===m-1)));
    const sel=a.map(row=>+(row.reduce((x,y)=>x+y,0)%4===2));
    a=a.map((row,i)=>row.map((b,j)=>b^sel[i]^sel[j]));
  }
}
const samples=[];
for(let n=3;n<=91;n+=2){
 const a=fast(n),b=direct(n);
 if(JSON.stringify(a)!==JSON.stringify(b))throw Error("adjacency disagreement n="+n);
 for(let t=1;t<=(n-1)/2;t++){
   if(a.states[t][t-1]!==1||a.states[t].slice(t).some(Boolean))throw Error("front disagreement n="+n+" t="+t);
 }
 if([7,9,17,19,25,27,67,73,81,91].includes(n))samples.push([n,a.tau,a.p]);
}
console.log(JSON.stringify(samples));


let checked=0;
for(let m=1;m<=14;m++)for(let u=0;u<2**m;u++){
 const x=Array.from({length:m},(_,i)=>(u>>i)&1),g=x.reduce((a,b)=>a^b,0),y=[];
 y[0]=x[0]^(x[0]&((m&1)^g^(x[1]||0)))^1^g;
 for(let i=1;i<m;i++)y[i]=(g&x[i])^((1^x[i])&(x[i-1]^(x[i+1]||0)));
 const fixed=x.every((v,i)=>v===y[i]);
 const criterion=!!(g&&x[m-1]&&!x.join("").includes("00")&&(!x[0]||(x[1]||0)===(1^(m&1))));
 if(fixed!==criterion)throw Error("fixed-state disagreement m="+m+" mask="+u);
 checked++;
}
console.log({fixedStatesChecked:checked});
