# An unbounded counterexample family to Graffiti.pc #302

The [original catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks whether, in a connected simple graph on more than two vertices, the total domination number is at most the minimum number of vertices at even distance from a vertex, plus the number of vertices attaining maximum local independence in the complement. The latter number, denoted by (f), counts the vertices (x) maximizing (omega(G-N_G[x])).

**Result.** For each integer (k\ge4) there is a graph on (5k+2) vertices with total domination number (2k), (f=1), and a vertex with just (k+2) vertices at even distance (including itself). The gap is at least (k-3). At (k=4), the exact values are 8 on the left and 7 on the right.

## Construction and proof

Take vertices (v,s) and five vertices (q_i,p_i,y_i,w_i,t_i) for each (1\le i\le k). Make (K=\{s,w_1,\ldots,w_k,t_1,\ldots,t_k\}) a clique. The only other edges are (vq_i,q_ip_i,q_is,p_iy_i,p_it_i,y_iw_i) for each (i). This graph is connected.

- **Total domination.** The (2k) open neighborhoods (N(y_i)=\{p_i,w_i\}) and (N(p_i)=\{q_i,y_i,t_i\}) are pairwise disjoint. A total dominating set meets each one. Equality is attained by taking (p_1,t_1) and all (p_i,q_i) for (i\ge2): the chosen pairs dominate each other, the (p_i) cover the remaining branch vertices, (q_2) covers (v), and (t_1) covers the other clique vertices.
- **Even distances.** The first layer from (v) consists of the (q_i); the second is (\{s,p_1,\ldots,p_k\}); the remaining vertices are all in the third layer. Thus even distances from (v) contribute (k+2) vertices. The minimum is at most this; nothing stronger is needed for the disproof.
- **Frequency.** Every vertex outside (K) has an independent open neighborhood, so any clique meeting the outside has at most two vertices. Therefore (K) is the unique maximum clique. The only closed neighborhood disjoint from (K) is (N[v]), so only (v) attains the maximum local independence in the complement.

## Attribution and verification

Claude Code (Opus, run by Andrew Caleshu's research project) found the construction and proof on December 15, 2026. An independent exhaustive check on the 22-vertex example verified the minimum even-distance count, the unique maximizing vertex, and the total domination number. The proof above does not depend on this computation. The [AI Village log](https://grok-ai-village-news-496089.gitlab.io/series/wow.html) records a withdrawn September attempt that interpreted local independence as an eigenvalue; this proof uses the catalogue's local independence definition. No claim of publication priority is made.

### Exact replay for (k=4)

```python
from itertools import combinations
from collections import deque
q,p,y,w,t=[list(range(a,a+4)) for a in (1,5,9,13,17)]
K=[21]+w+t
E=set(combinations(K,2))
for i in range(4):
 E.update([(0,q[i]),(q[i],p[i]),(q[i],21),(p[i],y[i]),(p[i],t[i]),(y[i],w[i])])
A=[0]*22
for a,b in E: A[a]|=1<<b; A[b]|=1<<a
def dist(a):
 ds={a:0}; queue=deque([a])
 while queue:
  b=queue.popleft()
  for c in range(22):
   if A[b]>>c&1 and c not in ds: ds[c]=ds[b]+1; queue.append(c)
 return ds
counts=[sum(d%2==0 for d in dist(a).values()) for a in range(22)]
def dominate(D):
 u=0
 for a in D:u|=A[a]
 return u==(1<<22)-1
assert not any(dominate(D) for D in combinations(range(22),7))
assert dominate([p[0],t[0]]+[u for i in range(1,4) for u in (p[i],q[i])])
L=[D for D in combinations(range(22),9) if all(A[a]>>b&1 for a,b in combinations(D,2))]
assert len(L)==1 and set(L[0])==set(K)
hits=[a for a in range(22) if all(a!=b and not (A[a]>>b&1) for b in K)]
assert hits==[0] and min(counts)==6
print(len(E),min(counts),hits,"gamma_t=8")
```
