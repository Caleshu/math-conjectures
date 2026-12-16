'use strict';
// Replay: node ResearchNotes/check_sun_s1_9.js
// m=9, L=19. Class lifts are 1+9y1,...,8+9y8.
// Failure equations are sum(c_r y_r) = -sum(r c_r)/9 (mod 9).
// The packed prefilter uses two-bit base-3 digits; 0x15555 marks the low bits.
const p=3,m=9,L=19;
const K=8, a=Array(K).fill(0), c=Array(K).fill(0), rows=[]; let visited=0, canonical=0, full=0;
const mods=(x,k)=>((x%k)+k)%k;
const perms=[2,4,5,7,8].map(u=>a.map((_,i)=>((i+1)*u)%m-1));
function canonicalA(){for(const p of perms) {for(let j=0;j<K;j++){const d=a[p[j]]-a[j];if(d<0)return false;if(d>0)break;}}return true;}
function blocks(i,l,s,b){if(i===K){if(!l&&!(s%m)){
 const r=c.map(x=>x%3);r.push(mods(-s/m,3));let bits=0;for(let j=0;j<=K;j++)bits|=r[j]<<(2*j);
 rows.push({v:c.slice(),bits,r9:[...c.map(x=>x%9),mods(-s/m,9)],nz:b});}return;}
 for(let k=0;k<=l&&k<=8;k++){c[i]=k;blocks(i+1,l-k,s+k*(i+1),b+(k>0))}}
blocks(0,9,0,0);rows.sort((x,y)=>x.nz-y.nz);
const ones=0x15555;
function sub(a,b){const a1=a&ones,a2=(a>>1)&ones,b1=b&ones,b2=(b>>1)&ones,a0=ones^(a1|a2),b0=ones^(b1|b2);return (a1&b0)|(a2&b1)|(a0&b2)|(((a2&b0)|(a0&b1)|(a1&b2))<<1);}
function neg(a){return ((a&ones)<<1)|((a>>1)&ones);}
const P=new Int32Array(K);
function test(){
 P.fill(0);const matching=[];
 for(const row of rows){const v=row.v;if(v[0]>a[0]||v[1]>a[1]||v[2]>a[2]||v[3]>a[3]||v[4]>a[4]||v[5]>a[5]||v[6]>a[6]||v[7]>a[7])continue;
 let bits=row.bits;matching.push(row);
 for(let j=0;j<K&&bits;j++){const q=(bits>>(2*j))&3;if(!q)continue;
 if(!P[j]){P[j]=q===1?bits:neg(bits);bits=0;break;}
 bits=sub(bits,q===1?P[j]:neg(P[j]));}
 if(bits)return;
 }
 full++;
 const A=matching.map(z=>z.r9.slice());let i=0;
 for(let j=0;j<K;j++){let k=i;while(k<A.length&&A[k][j]%3===0)k++;if(k===A.length)continue;
 [A[i],A[k]]=[A[k],A[i]];
 const inv=[0,1,5,0,7,2,0,4,8][A[i][j]];
 for(let l=0;l<=K;l++)A[i][l]=A[i][l]*inv%9;
 for(let k=0;k<A.length;k++)if(k!==i&&A[k][j]){const t=A[k][j];for(let l=0;l<=K;l++)A[k][l]=mods(A[k][l]-t*A[i][l],9);}
 i++;}
 P.fill(0);
 for(let k=i;k<A.length;k++){if(A[k].some(v=>v%3))return;let bits=0;for(let j=0;j<=K;j++)bits|=(A[k][j]/3)<<(2*j);
 for(let j=0;j<K&&bits;j++){const q=(bits>>(2*j))&3;if(!q)continue;
 if(!P[j]){P[j]=q===1?bits:neg(bits);bits=0;break;}
 bits=sub(bits,q===1?P[j]:neg(P[j]));}
 if(bits)return;}
 throw new Error('A residue profile survives: '+JSON.stringify(a));
}
function gen(i,l,b0,b1,b2){if(b0>13||b1>13||b2>13||l<0||l>(K-i)*8)return;
 if(i===K){if(l)return;visited++;if(!canonicalA())return;canonical++;test();return;}
 for(let k=0;k<=8&&k<=l;k++){a[i]=k;gen(i+1,l-k,b0+((i+1)%3===0?k:0),b1+((i+1)%3===1?k:0),b2+((i+1)%3===2?k:0));}}
gen(0,L,0,0,0);console.log({rows:rows.length,visited,canonical,mod3Consistent:full,mod9Consistent:0});
