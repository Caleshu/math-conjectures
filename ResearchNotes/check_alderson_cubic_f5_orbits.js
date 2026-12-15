// Replay: node check_alderson_cubic_f5_orbits.js
// Independently reimplemented from the Astra orbit/translation reduction.
// Exact F5 arithmetic. Bit masks represent the available 25 slope vectors.

const P=[0,1,2,3,4], mod=x=>(x%5+5)%5, inv=[0,1,3,2,4]; 
function rr(m){m=m.map(a=>a.map(mod));let k=0;for(let j=0;j<m[0].length&&k<m.length;j++){let i=m.findIndex((a,i)=>i>=k&&a[j]);if(i<0)continue;[m[i],m[k]]=[m[k],m[i]];m[k]=m[k].map(x=>mod(x*inv[m[k][j]]));for(i=0;i<m.length;i++)if(i!==k){let t=m[i][j];m[i]=m[i].map((x,z)=>mod(x-t*m[k][z]))}k++}return m.slice(0,k)}
const R=[];for(let i=0;i<625;i++){let a=P.map((_,j)=>Math.floor(i/5**j)%5).slice(0,4);if(a.find(Boolean)===1)R.push(a)}
function reps(k){const M=new Map();const put=A=>{const m=rr(A);M.set(m.join(';'),m)};for(let i=0;i<R.length;i++){if(k===1)put([R[i]]);else for(let j=0;j<i;j++)put([R[i],R[j]])}const initial=M.size, out=[];for(const [key,A] of M){out.push(A);M.delete(key);const q=[A];while(q.length){let W=q.pop();for(let t=0;t<3;t++){const H=rr(W.map(([a,b,c,d])=>t===0?[d,c,b,a]:t===1?[3*a,4*b,2*c,d]:[a,3*a+b,3*a+2*b+c,a+b+c+d]));if(M.delete(H.join(';')))q.push(H)}}}if(initial!==[0,156,806][k]||out.length!==[0,5,16][k])throw Error('orbits');return out}
const V=P.flatMap(x=>P.map(y=>[x,y])), D=[...P.map(j=>[1,j]),[0,1]];
const pairs=D.map(([u,v])=>V.flatMap(([x,y],i)=>[1,2].map(t=>[i,5*mod(x+t*u)+mod(y+t*v),inv[t]])));
const Aproj=V.flatMap(([a,c])=>V.map(([b,d])=>D.map(([u,v])=>5*mod(u*a+v*b)+mod(u*c+v*d))));
function evalp([a,b,c,d],[e,f,g],[x,y]){return mod(a*x*x*x+b*x*x*y+c*x*y*y+d*y*y*y+e*x*x+f*x*y+g*y*y)}
let report=[];for(let k of [1,2]){let n=0;for(let C of reps(k)){if(k===1)C=[...C,[0,0,0,0]];const tx=rr([C.flatMap(([a,b,c,d])=>[3*a,2*b,c]),C.flatMap(([a,b,c,d])=>[b,2*c,3*d])]);let J=new Set(tx.map(a=>a.findIndex(Boolean)));const Q=Array(6).fill(0);function go(i){if(i<6){for(let p of (J.has(i)?[0]:P)){Q[i]=p;go(i+1)}return}n++;const f=V.map(w=>[evalp(C[0],Q.slice(0,3),w),evalp(C[1],Q.slice(3),w)]);const S=pairs.map(ls=>{let s=0;for(let [i,j,t] of ls)s|=1<<(5*mod(t*(f[j][0]-f[i][0]))+mod(t*(f[j][1]-f[i][1])));return s});if(!Aproj.some(a=>a.every((z,j)=>S[j]&(1<<z))))throw Error(JSON.stringify({C,Q}));}go(0)}report.push(n);}if (report[0] !== 5625 || report[1] !== 10000) throw Error('representative counts');
console.log('Passed: rank one = ' + report[0] + ', rank two = ' + report[1] + ', total = ' + (report[0]+report[1]));