"use strict";
const assert=require("node:assert/strict");
const directions=[[1,0],[0,1],[-1,0],[0,-1]];
let tilings=0;
let singleOrientation=0;
for(const order of [4,6]) {
  const point=(x,y)=>((x+order)%order)*order+(y+order)%order;
  const shift=(p,dx,dy)=>point(Math.floor(p/order)+dx,p%order+dy);
  const black=Array.from({length:order**2},(_,i)=>i)
    .filter(i=>(Math.floor(i/order)+i%order)%2===0);
  const step=Array(order**2).fill(-1);
  const incoming=Array(order**2).fill(-1);
  function visit(index) {
    if(index<black.length) {
      const b=black[index];
      for(let a=0;a<4;a++) {
        const w=shift(b,...directions[a]);
        if(incoming[w]!==-1)continue;
        incoming[w]=a;
        step[b]=a;
        visit(index+1);
        incoming[w]=-1;
      }
      return;
    }
    tilings++;
    let disagreements=0;
    let turns=0;
    let allHorizontal=true;
    let allVertical=true;
    for(const b of black) {
      const a=step[b];
      const [dx,dy]=directions[a];
      const adjacent=shift(b,1,1);
      const opposite=shift(b,-dx,-dy);
      const horizontal=a%2===0;
      allHorizontal&&=horizontal;
      allVertical&&=!horizontal;
      if(a%2!==step[adjacent]%2)disagreements++;
      const turned=a%2!==incoming[opposite]%2;
      assert.equal(turned,step[shift(b,-2*dx,-2*dy)]!==a);
      if(turned)turns++;
    }
    assert.ok(disagreements<=turns);
    if(turns===0) {
      assert.ok(allHorizontal||allVertical);
      singleOrientation++;
    }
  }
  visit(0);
}
console.log({tilings,singleOrientation});
