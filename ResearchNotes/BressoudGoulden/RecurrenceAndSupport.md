# Tournamented major-index unimodality: source, exact recurrence, and support theorem

Disproof target: Does the tournamented major-index polynomial have a coefficient sequence that first weakly increases and then weakly decreases for every tournament and every vector of multiplicities? [Bressoud–Goulden 1985, p. 216, Theorem 3.2](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15). [Yassine Smara's December 3 proof](https://itsdavis.com/solved-conjectures/results/bressoud-goulden-unimodality/proof/) disproves the combined claim for the *inversion number*; its major-index polynomial is unimodal. [Issue #1263](https://github.com/1337isnot1337/solved-conjectures/issues/1263) is explicitly the major-index-only problem. The existing reciprocity counterexample is not a unimodality counterexample. Smara's Remark 7 gives exact previously tested ranges; skip repeating those as the main work.

## A recurrence indexed only by subsets of letters

A tournament is an orientation of every pair of distinct vertices. For each pair of letters, delete all other letters and add k whenever the letter at position k+1 beats that at position k in this subword. Sum across all pairs. Ignore zero multiplicities. For a subset S of positive-multiplicity letters, let F_S(q) count multiset words with precisely these letters with their specified multiplicities a_i, weighted by q raised to the tournamented major index. Let A_S=sum_{i in S} a_i and d(v,S)=sum_{j in S\{v}, v beats j} a_j. Then

F_empty=1, and F_S(q)=sum_{v in S} q^{d(v,S)} GaussianBinomial(A_S−1,a_v−1;q) F_{S\{v}}(q).

Derivation: In Theorem 3.2 order the labels by last occurrence, latest first. Conditioned on an order pi=(v_1,...,v_m), its contribution is a monomial q^{sum_j d(v_j,{v_j,...,v_m})} times a product of Gaussian binomials, one for each suffix. The factorial form in the theorem splits into factors [A−1 choose a_v−1]_q because (q)_A / (q)_{A−a_v} / (q)_{a_v}, multiplied by (1−q^{a_v})/(1−q^A), is exactly (q)_{A−1}/((q)_{A−a_v}(q)_{a_v−1}). Summing the suffix orders gives the recurrence. This bypasses both words and the n! last-occurrence orders.

Independent exact audit: direct enumeration for all 64 labeled four-letter tournaments and each of (1,1,1,1), (1,2,1,3), (2,1,3,2), (2,2,2,2) matched all coefficients moving over 297,216 words (256 instances). The published five-letter inversion counterexample has major-index coefficients from degree 2 through 20: 2, 8, 20, 40, 68, 102, 138, 170, 192, 200, 192, 170, 138, 102, 68, 40, 20, 8, 2. A seeded exact scan of 6,000 instances with 3–9 letters and biased toward a few repeated types found no dip; it was not exhaustive. Some trials overlap prior ranges. Do not enlarge random scan indefinitely; look for structural families.

## All coefficients between the first and last nonzero terms are positive

This does not prove unimodality and is not a priority claim. For a fixed last-occurrence order the Gaussian product has positive coefficients throughout an interval; its degree is the sum over ordered pairs i before j of (a_i−1)a_j. Compare adjacent entries x,y with x beating y, the former listed first in pi. Relative to the other order, the lower endpoint is bigger by a_y and the upper endpoint is bigger by a_x. The degree of the earlier-starting interval contains the term (a_y−1)a_x, at least a_y−1. So the intervals overlap or are adjacent. The graph on all orders under adjacent transpositions is connected; hence the union has no missing exponent. A counterexample needs a positive dip, not an internal zero.

Two useful reductions. For common multiplicity m all the Gaussian factors are independent of the order, leaving their product times the unweighted tournament inversion polynomial evaluated at q^m. For a directed triangle with counts a,b,c and A=a+b+c, the recurrence reduces to the q-multinomial divided by (1−q^A), times q^a+q^b+q^c−q^{a+b}−q^{a+c}−q^{b+c}; it follows that this class is reciprocal about degree ab+ac+bc (not a claim of general reciprocity). These give structured test families, although the authors already did a substantial low-order search.

## Runnable subset recurrence and exact scan

```js

const qc=new Map();
function qb(n,k,exact){
 if(k<0||k>n)return [];
 k=Math.min(k,n-k); if(!k)return exact?[1n]:[1];
 const key=String(exact)+','+n+','+k;
 if(qc.has(key))return qc.get(key);
 const A=qb(n-1,k,exact), B=qb(n-1,k-1,exact),d=n-k;
 const f=exact?Array(Math.max(A.length,d+B.length)).fill(0n):new Float64Array(Math.max(A.length,d+B.length));
 for(let i=0;i<A.length;i++)f[i]+=A[i];
 for(let i=0;i<B.length;i++)f[i+d]+=B[i];
 qc.set(key,f);return f;
}
function maj(a,W,exact=false){
 const n=a.length,T=1<<n;
 const sum=new Int32Array(T),degree=new Int32Array(T),dp=Array(T),pos=new Int32Array(T);
 a.forEach((_,i)=>pos[1<<i]=i);
 dp[0]=exact?[1n]:[1];
 for(let s=1;s<T;s++){
  const v=s&-s,t=s^v,i=pos[v];sum[s]=sum[t]+a[i];degree[s]=degree[t]+a[i]*sum[t];
  const f=exact?Array(degree[s]+1).fill(0n):new Float64Array(degree[s]+1);
  for(let row=s;row;row&=row-1){
   const k=row&-row,j=pos[k],r=s^k,A=dp[r],B=qb(sum[s]-1,a[j]-1,exact),d=sum[W[j]&r];
   for(let u=0;u<A.length;u++) if(A[u]) for(let b=0;b<B.length;b++)f[d+u+b]+=A[u]*B[b];
  }
  dp[s]=f;
 }return dp[T-1];
}
function dip(f,approx=false){
let falling=false;for(let i=1;i<f.length;i++)if(!approx||Math.abs(f[i]-f[i-1])>1e-10*Math.max(1,f[i],f[i-1])){
 if(f[i]<f[i-1])falling=true;
 if(falling&&f[i]>f[i-1])return i;
}return -1;
}


let s=0x12f3424;function R(m){s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)%m;}
let count=0;for(let i=0;i<6000;i++){
 const n=3+(i%7),a=Array(n).fill(1);
 const e=(i%4===0?1+(R(18)):R(10));
 for(let k=0;k<e;k++) {const j=i%3===0?n-1:(i%3===1?n-1-R(2):R(n));a[j]++;}
 const W=Array(n).fill(0);
 for(let j=0;j<n;j++)for(let k=j+1;k<n;k++){if(R(2))W[j]|=1<<k;else W[k]|=1<<j;}
 const f=maj(a,W,true);count++;
 if(dip(f)>=0){console.log({a,W,g:f.map(String),index:dip(f),count});return;}
}
console.log({count,found:false});
```

## Ordinal-sum reduction

If every letter of L beats every letter of R, with total multiplicities A,B, the polynomial is exactly GaussianBinomial(A+B,A;q)·F_L(q)·F_R(q). Apply the last-occurrence recurrence and induction on subsets. For choosing a last L letter of multiplicity a, the ratio of the full Gaussian factor times the smaller interleaving factor to that letter's internal Gaussian factor is [A+B−1 choose B], independent of a, and the cross monomial is q^B. For choosing a last R letter the ratio is [A+B−1 choose A] and the cross monomial is absent. The sum is [A+B choose A] by q-Pascal. The condensation of a tournament is a total order, so this factors along strongly connected components. A product of symmetric unimodal coefficient sequences is symmetric unimodal, so simple block sums of such components cannot produce a counterexample; no inference of unimodality when component polynomials are asymmetric. This is a structural reduction, not a resolution or novelty claim.
