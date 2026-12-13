#!/usr/bin/env python3
"""Exploratory local moment relaxation for a recursive fractional cover.
Graph bits are ordered by increasing larger vertex, then smaller vertex.
The default is the triangle-free problem on up to six vertices.
"""
import os,sys
from itertools import combinations,combinations_with_replacement, permutations
from collections import Counter
from functools import lru_cache
from fractions import Fraction
N=int(os.environ.get("ORDER",6))
TF=int(os.environ.get("TRIANGLE_FREE",1))
PEN=Fraction(os.environ.get("CURVE","1/2"))
EXT=int(os.environ.get("EXT",1))
POS=int(os.environ.get("POS",1))
def side(n):return n*(n-1)//2
def edge(x,y):
 if x>y:x,y=y,x
 return side(y)+x
E=[(i,j) for j in range(N) for i in range(j)]
def bits(w):
 while w:
  b=w&-w
  yield b.bit_length()-1
  w-=b
def on(n,F,a,b):return (F>>edge(a,b))&1
def perm(p):return tuple(edge(p[x],p[y]) for x,y in E[:side(len(p))])
def shift(F,a):return sum(1<<a[i] for i in bits(F))
def graphs(n,F):
 nb=[0]*n
 ok=True
 for e in bits(F):
  i,j=E[e]
  if TF and nb[i]&nb[j]:return False,False
  nb[i]|=1<<j
  nb[j]|=1<<i
 S=1
 for _ in range(n):
  for j in bits(S):S|=nb[j]
 return True,S==(1<<n)-1
orbit=[{} for _ in range(N+1)]
nodes=[[] for _ in range(N+1)]
conn=[set() for _ in range(N+1)]
ids={}
at=[]
for n in range(1,N+1):
 perms=[perm(p) for p in permutations(range(n))]
 for F in (range(1<<side(n)) if n<6 else (f+(v<<side(n-1)) for f in nodes[n-1] for v in range(1<<(n-1)))):
  if F in orbit[n]:continue
  valid,connected=graphs(n,F)
  if not valid:continue
  nodes[n].append(F)
  aut=[]
  itr={}
  for a in perms:
   W=shift(F,a)
   if W==F:aut.append(a)
   if W not in itr:
    inv=[0]*len(a)
    for i,j in enumerate(a):inv[j]=i
    itr[W]=tuple(inv)
  idx={}
  if connected:
   conn[n].update(itr)
   for x,y in combinations_with_replacement(bits(F),2):
    if (x,y) not in idx:
     z=len(at)
     at.append((n,F,x,y))
     for a in aut:
      p,q=a[x],a[y]
      idx[min(p,q),max(p,q)]=idx[max(p,q),min(p,q)]=z
  for W,inv in itr.items():
   orbit[n][W]=(F,inv,idx)
 if n>=2:print("order",n,"connected",len(conn[n]),"moments",len(at),file=sys.stderr)
def mom(n,F,e,f):
 _,a,idx=orbit[n][F]
 return idx[a[e],a[f]]
@lru_cache(None)
def extend(z,i):
 n,F,e,f=at[z]
 return Counter(mom(n+1,H,e,f) for t in range(1,1<<n) if t>>i&1 and (H:=F+(t<<side(n))) in conn[n+1])

def combine(u,v,w=1):
 for a,b in v.items():
  u[a]+=b*w
 return u
def canon(t):return tuple(sorted((i,v) for i,v in t.items() if v))
def deficiency(u,i):
 t=Counter(u)
 for z,k in u.items():combine(t,extend(z,i),-k)
 return t
# General product of fixed-root missing-degree terms.
def raw(n,F,x,y,missing):
 if not missing:return Counter({mom(n,F,x,y):1})
 d=raw(n,F,x,y,missing[:-1])
 i=missing[-1]
 for p in range(1,1<<n):
  if not p>>i&1:continue
  G=F+(p<<side(n))
  if G in conn[n+1]:combine(d,raw(n+1,G,x,y,missing[:-1]),-1)
 return d

def oldobjective():
 # Return the coefficient of the averaged obstruction (before the diagonal cost).
 ans=Counter()
 for F in conn[4]:
  if F&33!=33:continue
  combine(ans,raw(4,F,0,5,()),Fraction(1,2))
  combine(ans,raw(4,F,0,5,(0,)))
  if PEN:combine(ans,raw(4,F,0,5,(0,0)),PEN)
 for F in conn[5]:
  if F&63!=33:continue
  p=F>>6
  if not p&1 or not p&12:continue
  combine(ans,raw(5,F,0,5,()),-1)
  if PEN:
   combine(ans,raw(5,F,0,5,(0,)),-2*PEN)
   for q in range(1,1<<5):
    if q&1 and q&12 and (G:=F+(q<<10)) in conn[6]:
     combine(ans,raw(6,G,0,5,()),-PEN)
 return ans


def pattern(n,add):
 mask=33+sum(1<<edge(x,y) for x,y in add)
 return Counter(mom(n,F,0,5) for F in conn[n] if F&mask==mask)
A=pattern(4,[])
M=pattern(5,[(0,4)])
L=pattern(6,[(0,4),(0,5)])
R=pattern(6,[(0,4),(1,5)])
W=pattern(6,[(0,4),(4,5)])
Ts=[M,L,R,W]
FREE=os.environ.get("FREE","0123")
def objective():
 O=combine(Counter(),A,Fraction(1,2))
 if FREE=="orig":
  V=oldobjective()
  combine(O,A,1+PEN)
  combine(O,M,-1-2*PEN)
  combine(O,L,PEN)
  if canon(O)!=canon(V):
    raise RuntimeError(("inconsistent",canon(O),canon(V)))
 return O
@lru_cache(None)
def pconn(n,F):
 # Two last labels 2,3 are left unrestricted, all other labels induce F.
 pts=[0,1]+list(range(4,n+2))
 m=perm(tuple(pts))
 proj=shift((1<<side(n))-1,m)
 req=shift(F,m)
 return Counter(mom(n+2,H,0,5) for H in conn[n+2] if H&32 and H&proj==req)

def conditional_vars():
 seen=set()
 for n in range(2,N-2):
  for F in sorted(conn[n]):
   if not F&1:continue
   for u in range(n):
    D=pconn(n,F).copy()
    for t in range(1,1<<n):
     if t>>u&1 and (G:=F+(t<<side(n))) in conn[n+1]:
      combine(D,pconn(n+1,G),-1)
    z=canon(D)
    if not z or z in seen:continue
    seen.add(z)
    print("induction term",n,F,u,"size",len(z),file=sys.stderr)
    for signs in [1,-1]:yield 1,[canon(combine(Counter(),D,signs))]

def variables():
 if FREE=="orig":return
 if FREE=="all":yield from conditional_vars();return
 for j in FREE:
  b=combine(Counter(Ts[int(j)]),A,-1)
  for signs in [1,-1]:
   yield 1,[canon(combine(Counter(),b,signs))]

def rooted(b,B,r):
 for j in range(r+1):
  n=b+j
  swap=[perm(list(range(b))+list(p)) for p in permutations(range(b,n))][1:]
  for extra in range(1<<(side(n)-side(b))):
   F=B+(extra<<side(b))
   if F not in conn[n]:continue
   for e in bits(F):
    if any((shift(F,t),t[e])<(F,e) for t in swap):continue
    yield n,F,e
def cell(b,r,t,missing=()):
 n,F,e=r
 m,G,f=t
 a=perm(tuple(range(b))+tuple(range(n,n+m-b)))
 R=F|shift(G,a)
 H=n+m-b
 cross=[edge(i,j) for i in range(b,n) for j in range(n,H)]
 ans=Counter()
 for p in range(1<<len(cross)):
  W=R|shift(p,cross)
  if W in conn[H]:combine(ans,raw(H,W,e,a[f],missing))
 return canon(ans)
def blocks():
 # All moments are nonnegative. A maximum-degree constraint can be multiplied
 # by any price product and optionally by more such constraints.
 seen=set()
 for z,(n,F,x,y) in enumerate(at):
  yield (1,[((z,1),)])
  if EXT:
   for d in range(1,min(EXT,N-n)+1):
    for M in combinations_with_replacement(range(n),d):
     v=canon(raw(n,F,x,y,M))
     if v and v not in seen:
      seen.add(v)
      yield (1,[v])
 if POS==0:return
 for b in range(1,N+1):
  for B in nodes[b]:
   for r in range(0,min(3,(N-b)//2)+1):
    # For the largest allowed private order, smaller orders are included.
    for d in range(0,min(POS-1,N-b-2*r)+1):
     if r<min(3,(N-b-d)//2):continue
     Q=list(rooted(b,B,r))
     if len(Q)<2:continue
     for M in combinations_with_replacement(range(b),d):
      B0=[]
      for i,x in enumerate(Q):
       for y in Q[:i+1]:B0.append(cell(b,x,y,M))
      yield (len(Q),B0)

@lru_cache(None)
def c5(n,F):
 u,v=E[next(bits(F))]
 def walk(free,t):
  if not free:return 1
  i=max(free,key=lambda j:sum(on(n,F,j,z) for z in t))
  if not any(on(n,F,i,z) for z in t):raise ValueError('disconnected')
  s=0
  for x in range(5):
   if all(((x-y)%5 in (1,4))==bool(on(n,F,i,z)) for z,y in t.items()):
    s+=walk(free-{i},{**t,i:x})
  return s
 return Fraction(walk(set(range(n))-{u,v},{u:0,v:1}),1<<(n-2))
def cv(V):
 return sum(a*V[i] for i,a in objective().items())
def entry(t,i,j):
 if i<j:i,j=j,i
 return t[i*(i+1)//2+j]
def kernel(m):
 # Columns spanning the kernel from exact row reduction.
 d=len(m)
 pivot=[]
 free=list(range(d))
 while free:
  p=max(free,key=lambda x:m[x][x])
  t=m[p][p]
  if t<0:raise ArithmeticError("negative c5 block")
  if t==0:
   if any(m[i][j] for i in free for j in free):raise ArithmeticError("indefinite")
   break
  free.remove(p)
  pivot.append(p)
  for j in range(d):m[p][j]/=t
  nz=[(j,m[p][j]) for j in range(d) if m[p][j]]
  for i in range(d):
   if i!=p and m[i][p]:
    w=m[i][p]
    for j,z in nz:m[i][j]-=w*z
 return [[(i,1)]+[(p,-m[p][i]) for p in pivot if m[p][i]] for i in free]
def face(B):
 V=[c5(n,F) for n,F,x,y in at]
 print("positive mass",sum(x>0 for x in V),"objective",cv(V),file=sys.stderr)
 if cv(V)!=Fraction(5,4):raise ValueError("normalization")
 for d,t in B:
  f=[sum((a*V[i] for i,a in v),Fraction()) for v in t]
  if not any(f):yield d,t;continue
  a=kernel([[entry(f,i,j) for j in range(d)] for i in range(d)])
  if not a:continue
  tt=[]
  for i,v in enumerate(a):
   for w in a[:i+1]:
    if len(v)==len(w)==1:tt.append(entry(t,v[0][0],w[0][0]));continue
    s=Counter()
    for p,c in v:
     for q,z in w:
      for r,val in entry(t,p,q):
       s[r]+=val*c*z
    tt.append(canon(s))
  yield len(a),tt

def main():
 V=objective()
 B=list(face(list(variables())+list(blocks())))
 print("blocks",Counter(d for d,x in B),"cells",sum(len(t) for k,t in B),"nonzeros",sum(len(c) for k,t in B for c in t),file=sys.stderr)
 print(len(at),len(B))
 print(*(float(V[i]) for i in range(len(at))))
 for d,t in B:
  print(d)
  for v in t:print(len(v),*(a for (i,j) in v for a in (i,float(j))))
if __name__=='__main__':main()
