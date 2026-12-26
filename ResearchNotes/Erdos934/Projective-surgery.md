# Erdős #934: a shorter 54-edge construction and a local check at 56

## The 54-edge affine-plane example is a two-flag surgery on the projective plane

Use the incidence graph of PG(2,3), with 26 vertices and 52 edges. Choose two flags P∈L and Q∈M with P∉M and Q∉L. Delete the incidence edges P–L and Q–M and add a single vertex adjacent to P,Q,L,M. This gives 27 vertices, all of degree four, and 54 edges. This is a simpler presentation of the existing affine-plane extension, not an additional isomorphism class.

For two surviving incidence edges, the two point endpoints were at distance at most two through their common line and the two line endpoints were likewise through their common point. If both paths were broken by the deletions, a point endpoint must be P or Q and a line endpoint must be L or M. These cannot belong to the same surviving edge: the original two flags were deleted and the other cross incidences do not hold. Thus the new vertex gives a length-two path between endpoints of the two edges. For a new edge through P or Q, compare its point endpoint to the point endpoint of any old edge. If the old two-step path is broken then that old point either lies on the deleted line at the chosen endpoint or is the other special point; in either case the new vertex is within two. Dually this handles new edges through L or M. Two new edges meet. So all edge pairs qualify. The line diameter is exactly three by the usual line-graph radius-two ball bound of 25 at degree four.

To identify it with the known affine-plane presentation, take PQ as the line at infinity. The added vertices of that presentation are the infinity line, its four points, and the new vertex. They induce the 4-cycle infinity line–P–new vertex–Q with two leaves at the infinity line. The two exceptional affine lines L and M attach to the new vertex. Every survivor on its original parallel class attaches to its point at infinity. All noncross flag choices are projectively equivalent: P,Q,L∩M form an ordered noncollinear triple, and PGL(3,3) is transitive on these triples.

## What simple local modifications cannot do

- Fixing one flag by the flag-transitivity of PG(2,3), the verifier finds exactly 27 choices of a disjoint second flag that work for the one-new-vertex surgery. These are the 27 noncross choices (nine points off L, and three lines through each point not containing P). No successful 56-edge graph was obtained by adding two new vertices to PG(2,3) and restoring degree four solely with edges touching the new vertices: the complete check covers either adjacent new vertices and three deleted old edges, or nonadjacent new vertices and four deleted old edges. It tried 540,117 assignments, allowing repetitions. This does not rule out surgery that also adds edges between old vertices.
- For the known 56-edge eight-cycle construction, none of the 2,744 tested two-edge reconnecting patterns produced a different qualifying graph; some patterns are rejected for repeated edges. Also none of 129,096 exact three-edge reconnecting patterns produced one. The latter search removes three distinct edges and matches their six endpoint stubs, treating repeated vertices as distinct stubs and discarding loops, duplicate/existing edges, or re-addition of a removed edge. Re-addition would give a smaller switch already covered. This is local rigidity of this witness, not uniqueness at 56.

## Rerun

Copy the JavaScript to witness.js and run node witness.js. Expect 27 successful second flags, 540117 tested two-new-vertex assignments and no hit, 2744 two-edge patterns with no hit, and 129096 exact three-edge patterns with no hit. All adjacency and distance tests use bitsets on at most 28 vertices.

```js

function pg(){
 let P=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)if((a||b||c)===1)P.push([a,b,c]);
 let E=[];
 for(let i=0;i<13;i++)for(let j=0;j<13;j++)if(P[i].reduce((a,v,k)=>a+v*P[j][k],0)%3===0)E.push([i,j+13]);
 return E;
}
function val(n,E){
 let M=new Int32Array(n);for(let [i,j]of E){if(i===j||M[i]>>j&1)return null;M[i]|=1<<j;M[j]|=1<<i;}
 let R=M.map((m,i)=>{let r=m|(1<<i);for(let z=m;z;z&=z-1)r|=M[31-Math.clz32(z&-z)];return r});
 let h=[0,0,0];for(let i=0;i<E.length;i++){let [a,b]=E[i],p=M[a]|M[b]|(1<<a)|(1<<b),s=R[a]|R[b];
 for(let j=i+1;j<E.length;j++){let [x,y]=E[j],q=(1<<x)|(1<<y);if(!(s&q))return null;h[(a===x||a===y||b===x||b===y)?0:(p&q)?1:2]++;}}
 return h;
}
function one(){
 let E=pg(),out=[];
 for(let j=1;j<E.length;j++){let p=[...E[0],...E[j]];if(new Set(p).size!==4)continue;
 let g=E.filter((_,i)=>i!==0&&i!==j).concat(p.map(a=>[a,26])),h=val(27,g);
 if(h)out.push({removed:[E[0],E[j]],h,g});}
 return out;
}
function two(){
 let E=pg(),N=E.length, out=[], C=0;
 function test(a,b,c,d,bridge){
  let p=[...E[a],...E[b],...E[c],...(bridge?[]:E[d])],base=E.filter((_,i)=>i!==a&&i!==b&&i!==c&&(bridge||i!==d));
  if(new Set(p).size<p.length-2)return;
  const A=bridge?3:4, size=p.length;
  for(let mask=1;mask<1<<size;mask+=2){
    let x=[],y=[];for(let k=0;k<size;k++)(mask>>k&1?x:y).push(p[k]);
    if(x.length!==A || new Set(x).size!==A || new Set(y).size!==A)continue;
    let g=base.concat(x.map(i=>[i,26]),y.map(i=>[i,27]),bridge?[[26,27]]:[]);C++;
    let h=val(28,g);if(h){out.push({removed:[E[a],E[b],E[c],bridge?null:E[d]],x,y,h,g});if(out.length>=15)return true}
  }
 }
 for(let b=1;b<N;b++)for(let c=b+1;c<N;c++){if(test(0,b,c,0,true))return {C,out};for(let d=c+1;d<N;d++)if(test(0,b,c,d,false))return {C,out};}
 return {C,out};
}

function cycle56(){
 let E=[];
 for(let j=0;j<8;j++)E.push([j,(j+1)%8],[j,8+2*(j%4)],[j,9+2*(j%4)]);
 for(let p=0;p<2;p++)for(let u=0;u<2;u++)for(let v=0;v<2;v++){
 let a=16+4*p+2*u+v,k=p+2*(u^v);
 E.push([a,8+2*p+u],[a,12+2*p+v],[a,24+k],[a,24+(k+1)%4]);}
 return E;
}
function sw(E,n){
 let out=[],count=0, keys=new Set;
 const s=(a,b)=>a<b?[a,b]:[b,a];
 for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){
 let [a,b]=E[i], [c,d]=E[j];if(new Set([a,b,c,d]).size!==4)continue;
 let base=E.filter((_,k)=>k!==i&&k!==j);
 for(let [x,y] of [[c,d],[d,c]]){
 let g=base.concat([[a,x],[b,y]]);count++;
 let h=val(n,g);
 if(h){let key=g.map(e=>s(...e).join(',')).sort().join(';');if(!keys.has(key)){keys.add(key);out.push({rem:[E[i],E[j]],add:[[a,x],[b,y]],h,g});}}
 }}
 return {count,out};
}

function tri(E,n){
 let h0=val(n,E),count=0,degenerate=0,out=[],key=new Set();
 function k(a,b){return Math.min(a,b)*n+Math.max(a,b)}
 for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)for(let l=j+1;l<E.length;l++){
  let P=[...E[i],...E[j],...E[l]], rem=new Set([k(...E[i]),k(...E[j]),k(...E[l])]);
  let base=E.filter((_,u)=>u!==i&&u!==j&&u!==l), old=new Set(base.map(e=>k(...e)));
  function visit(left,newE){
   if(!left.length){count++;let g=base.concat(newE),h=val(n,g);
    if(h){let t=g.map(e=>k(...e)).sort((a,b)=>a-b).join(',');if(!key.has(t)){key.add(t);out.push({rem:[E[i],E[j],E[l]],add:newE,h,g})}}return;}
   let x=left[0];for(let f=1;f<left.length;f++){let y=left[f],z=k(x,y);
    if(x===y||rem.has(z)||old.has(z)||newE.some(e=>k(...e)===z)){degenerate++;continue;}
    visit(left.filter((_,i)=>i!==0&&i!==f),newE.concat([[x,y]]));
   }
  }visit(P,[]);
 }
 return {h0,count,degenerate,out};
}
console.log('one',one().length);
const t=two();console.log('two hubs',t.C,t.out.length);
const d=sw(cycle56(),28);console.log('two edges',d.count,d.out.length);
const e=tri(cycle56(),28);console.log('three edges',e.count,e.out.length);
```

The one-subdivision 53-edge projective-plane example is credited to [Cambie et al.](https://arxiv.org/html/2103.11898). This presentation is the same 54-edge graph as in the original affine-plane construction above. The exact checks were independently rerun; no global uniqueness claim or priority claim is made. AI-assisted research, not external peer review.
