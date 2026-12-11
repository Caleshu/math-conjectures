# Exact equidistribution criterion for the tournamented major index and inversion number

**Theorem.** Let T be any finite tournament, and a its nonnegative multiplicities. Delete the zero-multiplicity vertices. The two generating polynomials of Bressoud and Goulden are equal **if and only if every directed triangle has multiplicities (1,1,1)**. Equivalently, every repeated letter must be a singleton strongly connected component. More precisely, on a uniformly random word let M be the tournamented major index and I the tournamented inversion number. Set N=sum a_i, D=sum_{i<j} a_i a_j, f(t)=t(t−1)(2t+5), and V_0=(f(N)−sum_i f(a_i))/72. Then

- E I = E M = D/2.
- Var(I)=V_0−(2/3) sum_{directed triangles ijk} a_i a_j a_k.
- Var(M)=V_0−2 sum_{directed triangles ijk} a_i a_j a_k/(a_i+a_j+a_k).

In particular Var(M)≥Var(I), with strict inequality precisely when a repeated letter lies in a directed triangle. For rock-paper-scissors with m occurrences of each letter, Var(I)=m²/4 whereas Var(M)=2m³/3−5m²/12. This is a theorem about equidistribution, **not** a resolution of major-index unimodality. Both statistics follow the convention in [Bressoud and Goulden (1985), Section 3](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=14); their paper gives the ordinary transitive specialization and a nontransitive example, not the classification in the pages checked. Initial exact-phrase and literature searches did not find the criterion or variance formulas. Priority remains unverified.

## Proof

### Inversion variance

Assign independent continuous uniform priorities to all labeled occurrences and read the labels in increasing priority order. This produces uniformly random multiset words. For arc i→j count each pair of occurrences with j before i. Each indicator has mean 1/2. Indicators on disjoint occurrences are independent. For two distinct letter-pair contributions that meet at letter i, only terms sharing the exact occurrence of i correlate. When the two arrows point both toward i or both away from i, the common token must be first in both comparisons or last in both; the covariance is 1/3−1/4=1/12. When the arrows are mixed it is 1/6−1/4=−1/12. Thus the covariance of those two letter-pair totals is their sign product times a_i a_j a_k/12.

Compare with a transitive tournament of the same multiplicities. Individual letter-pair variances and the disjoint covariances are orientation-independent. On a triple of letters the sum of the three sign products (one per common letter) is +1 in a transitive triple, −3 in a directed triangle. Therefore every directed triangle reduces the full variance by 2·4 a_i a_j a_k/12. In a transitive tournament both polynomial distributions are the Gaussian multinomial; taking the second derivative of the log of its moment generating function (at q=e^t, t=0) gives Var=1/12 times the difference of sums of j²−1 over j=1,…,N and j=1,…,a_i. This equals V_0.

### Major-index variance

List letters by last occurrence in the word, latest first. Its law is size-biased sampling without replacement with weights a_i: scan independent continuous token priorities in reverse; for any remaining colors the order by highest remaining priority has the same law as ordering independent E_i~Exp(a_i) increasingly (apply −log to each color's maximum uniform priority, equivalently the minimum of a_i independent exponential clocks). The law is independent of T.

By [Theorem 3.2, p. 216](https://uwaterloo.ca/math/sites/default/files/uploads/documents/bresgtams1985.pdf#page=15), conditional on an order pi, the major-index distribution is a monomial shift plus the distribution encoded by a product of Gaussian binomials that depends only on pi and a. Hence the expected conditional variance is orientation-independent. Explicitly the shift is the sum of a_j over pairs i before j with i→j, and the degree of the Gaussian product is sum of (a_i−1)a_j over all i before j. A Gaussian binomial is reciprocal, hence its mean degree is half its degree. Fix any index order i<j, put s_{ij}=+1 if i→j and −1 otherwise, and set Z_{ij}=(a_i+a_j) 1(E_i<E_j)−a_i. Then
E(M | pi) = D/2 + (1/2) sum_{i<j} s_{ij} Z_{ij}.
Each Z has mean zero because P(E_i<E_j)=a_i/(a_i+a_j), so E M=D/2. Allow both index orders with Z_{ji}=−Z_{ij}, s_{ji}=−s_{ij}.

Disjoint Z variables are independent, and for common first index i,
Cov(Z_{ij},Z_{ik})=(a_i+a_j)(a_i+a_k)[a_i/(a_i+a_j+a_k)−a_i²/((a_i+a_j)(a_i+a_k))]
=a_i a_j a_k/(a_i+a_j+a_k).
The signs at the three common indices have sum +1 for transitive triples and −3 for cycles, exactly as above. The law of total variance therefore reduces Var(M), compared with a transitive tournament, by (1/4)·2·4 a_i a_j a_k/(a_i+a_j+a_k) per cyclic triple. This proves the formulas and the necessary direction of equidistribution.

### Equality of variances is sufficient

The strongly connected components of a tournament form a total order of blocks with all arcs in one direction between blocks. A vertex in a nontrivial strongly connected component is on a directed triangle: if there were no arc from its out-neighbors to its in-neighbors in that component, no vertex in its out-neighborhood could reach it, since the in-neighborhood also dominates the vertex. Conversely all directed triangles lie within one component. Hence under the triangle criterion all nontrivial components have all multiplicities one. On such components the two statistics agree pointwise since each two-letter subword has length two. On singleton components both are zero.

We need both polynomials to factor over an ordinal sum A→B with the same Gaussian shuffle factor [N choose N_A]_q. For I this is the ordinary inversion polynomial of the A/B shuffle, independent of the two internal words. For M, use the subset recurrence from Theorem 3.2. For a set S of letters, choose its latest-last-occurrence letter v and multiply the polynomial for S without v by q raised to the total multiplicity of the out-neighbors of v in S, and by [N_S−1 choose a_v−1]_q. Sum over v. This directly follows by grouping the last-occurrence orders in the conditional Gaussian product. Apply the recurrence by induction on the number of letters; an empty component is immediate. If the latest-last-occurrence letter v lies in A, its term has the extra shift N_B, and
[N−1 choose a_v−1]_q [N−a_v choose N_B]_q
= [N−1 choose N_B]_q [N_A−1 choose a_v−1]_q.
The analogous terms for v in B carry [N−1 choose N_A]_q without extra shift. Sum over v then apply q-Pascal:
q^{N_B}[N−1 choose N_B]_q + [N−1 choose N_A]_q = [N choose N_A]_q.
This gives the same shuffle factor for M. Apply the factorization across all strongly connected components to complete the sufficient direction.

## Checks and potential use

The BigInt test below checks both complete polynomials via independent algorithmic routes (count-vector recurrence for I; last-occurrence subset recurrence for M) and compares both exact means and variances, and the equality criterion. It exhausts all labeled tournaments on three, four, and five letters for selected multiplicity vectors. Counts: 4,448 cases, including 1,682 equal and 2,766 distinct polynomials. The formal proof is independent of this finite replay. An independent direct enumeration of 5,040 words of multiplicities (2,1,2,1,2), computing both statistics on each two-letter subword, also matched both polynomials coefficient by coefficient. The [recent inversion unimodality disproof](https://itsdavis.com/solved-conjectures/results/bressoud-goulden-unimodality/proof/) is separate. For the original major-index unimodality question, the variance gap tells why nearby inversion counterexamples are poor candidates without addressing the shape of the major-index distribution.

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



function inv(a,W) {
 const n=a.length,step=[1];for(let i=0;i<n;i++)step.push(step[i]*(a[i]+1));
 const d=Array(step[n]);d[0]=[1n];
 for(let s=1;s<d.length;s++){
   const b=a.map((v,i)=>Math.floor(s/step[i])%(v+1));
   const F=[];for(let v=0;v<n;v++)if(b[v]){
     let off=0;for(let j=0;j<n;j++)if(W[v]>>j&1)off+=b[j];
     const f=d[s-step[v]];for(let i=0;i<f.length;i++)F[i+off]=(F[i+off]??0n)+f[i];
   }
   d[s]=Array.from(F,x=>x??0n);
 }return d.at(-1);
}
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
const rat=(a,b)=>{const g=gcd(a,b);return[a/g,b/g]};
const sum=(a,b)=>rat(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
function vn(f,D){
 const c=f.reduce((s,x)=>s+x,0n);
 return rat(f.reduce((s,x,i)=>s+x*(2n*BigInt(i)-D)**2n,0n),4n*c);
}
const fact=z=>z*(z-1n)*(2n*z+5n);
let total=0, same=0, differ=0;
for(const [n, A] of [[3,[[1,1,1],[2,2,1],[7,4,5],[1,1,9]]],[4,[[1,1,1,1],[2,1,1,1],[3,2,1,1],[3,4,2,1],[2,2,2,2]]],[5,[[1,1,1,1,1],[2,1,1,1,1],[2,1,3,1,1],[2,3,2,2,1]]]]) {
 const cap=1<<(n*(n-1)/2);
 for(let m=0;m<cap;m++){
   const W=Array(n).fill(0);for(let i=0,k=0;i<n;i++)for(let j=i+1;j<n;j++,k++)if(m>>k&1)W[i]|=1<<j;else W[j]|=1<<i;
   for(const a of A) {
     const ax=a.map(BigInt), N=ax.reduce((s,x)=>s+x), D=ax.reduce((s,x,i)=>s+x*ax.slice(i+1).reduce((s,y)=>s+y,0n),0n);
     const M=maj(a,W,true), I=inv(a,W), base=rat(fact(N)-ax.reduce((s,x)=>s+fact(x),0n),72n);
     let V=base,U=base,non=false;
     for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
       const cycle = (W[i]>>j&1)===(W[j]>>k&1)&&(W[i]>>j&1)!==(W[i]>>k&1);
       if(cycle){const b=ax[i]*ax[j]*ax[k],S=ax[i]+ax[j]+ax[k];V=sum(V,rat(-2n*b,S));U=sum(U,rat(-2n*b,3n));non ||= S>3n;}
     }
     for(const [f,t] of [[M,V],[I,U]]) {
       if(String(vn(f,D))!==String(t))throw Error('variance mismatch');
       if(f.reduce((s,x,i)=>s+x*(2n*BigInt(i)-D),0n)!==0n)throw Error('mean mismatch');
     }
     const g=M.some((x,i)=>x!==(I[i]??0n));if(g!==non)throw Error('criterion mismatch');
     total++;if(g)differ++;else same++;
   }
 }
}
console.log({total,same,differ});

```
