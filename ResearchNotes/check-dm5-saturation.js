"use strict";
const assert=require("node:assert/strict");

const D=["ap","pq","qb","ar","rs","sb"];
const blocks={H:[...D,"ab"],E:[...D,"ua","ub","ux","uy","xy"],L:[...D,"ua","ub","uc","ud","cx","dx","cy","dy"],R:["ab","bx","xc","cy","yd","dz","za","ua","ub","uc","ud"],T:["ab","bc","ca","de","ef","fd","ax","xd","by","ye","cz","zf"],K:["ab","ac","ad","bc","bd","cd"]};
function union(names){let v=[],e=[];names.forEach((name,i)=>{let vs=[...new Set(blocks[name].join("").split(""))];v.push(...vs.map(x=>i+":"+x));e.push(...blocks[name].map(x=>[i+":"+x[0],i+":"+x[1]]));});let a=new Map(v.map(x=>[x,new Set()]));for(let [x,y] of e){a.get(x).add(y);a.get(y).add(x)}return a}
function path5(a){let d=new Map([...a].map(([x,y])=>[x,y.size]));function rec(p){if(p.length==5)return p;for(let w of a.get(p.at(-1)))if(!p.includes(w)&&d.get(w)>=d.get(p.at(-1))){let q=rec([...p,w]);if(q)return q}return null}for(let x of a.keys()){let p=rec([x]);if(p)return p}return null}
function checks(names){let a=union(names),p=path5(a);assert(!p,"already has DM5 "+names+" "+p);const v=[...a.keys()];let tested=0;for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++){let x=v[i],y=v[j];if(a.get(x).has(y))continue;tested++;a.get(x).add(y);a.get(y).add(x);let w=path5(a);assert(w,"nonedge fails "+names+" "+x+" "+y);a.get(x).delete(y);a.get(y).delete(x)}return {blocks:names,n:a.size,e:[...a.values()].reduce((s,a)=>s+a.size,0)/2,checked:tested}}
let r=[];for(let names of [["H"],["E"],["R"],["T"],["L"],["K"],["H","H"],["H","R"],["H","T"],["H","K"],["H","L"]])r.push(checks(names)); console.log(r);

let sum=r.reduce((a,x)=>a+x.checked,0);assert.equal(sum,473);
let min=Infinity, count=0;const V=["0","1","2","3","4"], all=[];
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)all.push([V[i],V[j]]);
for(let mask=0;mask<1024;mask++){
  let a=new Map(V.map(v=>[v,new Set()])),m=0;
  for(let k=0;k<10;k++)if(mask&(1<<k)){const [u,v]=all[k];a.get(u).add(v);a.get(v).add(u);m++;}
  if(m>min || path5(a))continue;
  let good=true;
  for(const [u,v] of all)if(!a.get(u).has(v)){
    a.get(u).add(v);a.get(v).add(u);if(!path5(a))good=false;
    a.get(u).delete(v);a.get(v).delete(u);
    if(!good)break;
  }
  if(good){if(m<min){min=m;count=0;}count++;}
}
assert.equal(min,9);assert.equal(count,10);
console.log("All 473 nonedge insertions verified; order five: minimum 9, 10 labelled extremizers.");
