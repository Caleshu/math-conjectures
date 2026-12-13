#!/usr/bin/env python3
"""Exact verifier for Fractional.md. Run with Python 3.10 or newer.
Uses only integers and fractions. No optimization software is required.
Bits of a graph are ordered by increasing larger endpoint and then smaller endpoint.
"""
import math
from pathlib import Path
from itertools import combinations_with_replacement, permutations
from collections import Counter
from functools import lru_cache
from fractions import Fraction
import os,sys
from itertools import chain
from array import array
N=7
TF=False
EXT=1
POS=2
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
 for e in bits(F):
  i,j=E[e]
  if TF and nb[i]&nb[j]:return False,False
  nb[i]|=1<<j
  nb[j]|=1<<i
 S=1
 for _ in range(n):
  for j in bits(S):S|=nb[j]
 return True,S==(1<<n)-1
class BitPresence:
 def __init__(self):self.a=bytearray(1<<21)
 def __contains__(self,v):return self.a[v]
 def update(self,t):
  for x in t:self.a[x]=1
orbit=[{} for _ in range(N+1)]
orbit[7]=array("I",[0])*(1<<21)
maps7=[]
auts7=[]
nodes=[[] for _ in range(N+1)]
conn=[set() for _ in range(N+1)]
conn[7]=BitPresence()
at=[]
for n in range(1,N+1):
 perms=[perm(p) for p in permutations(range(n))]
 if n==7:
  maps7=[tuple(a.index(x) for x in range(21)) for a in perms]
 for F in (range(1<<side(n)) if n<6 else (f+(v<<side(n-1)) for f in nodes[n-1] for v in range(1<<(n-1)))):
  if (orbit[n][F] if n==7 else F in orbit[n]):continue
  valid,connected=graphs(n,F)
  if not valid:continue
  nodes[n].append(F)
  aut=[]
  itr={}
  for index,a in enumerate(perms):
   W=shift(F,a)
   if W==F:aut.append(a)
   if W not in itr:
    if n==7:itr[W]=index;continue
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
  if n==7:
   k=len(auts7)+1;auts7.append(idx)
   for W,ip in itr.items():orbit[7][W]=(k<<13)|ip
  else:
   for W,inv in itr.items():orbit[n][W]=(F,inv,idx)
 print(n,len(nodes[n]),len(at),file=sys.stderr)
def mom(n,F,e,f):
 if n==7:
  z=orbit[7][F]
  a=maps7[z&8191]
  return auts7[(z>>13)-1][a[e],a[f]]
 _,a,idx=orbit[n][F]
 return idx[a[e],a[f]]
def combine(u,v,w=1):
 for a,b in v.items():
  u[a]+=b*w
 return u
def canon(t):return tuple(sorted((i,v) for i,v in t.items() if v))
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

# Sum of the connected four-position moments for the two marked edges.
def objective():
 return Counter({i:Fraction(v,2) for i,v in pconn(2,1).items()})

@lru_cache(None)
def pconn(n,F):
 # Two labels 2,3 are left unrestricted, all other labels induce F.
 pts=[0,1]+list(range(4,n+2))
 m=perm(tuple(pts))
 proj=shift((1<<side(n))-1,m)
 req=shift(F,m)
 links=[edge(i,j) for i in pts for j in (2,3)]
 return Counter(mom(n+2,req|32|shift(U,links),0,5) for U in range(1,1<<len(links)))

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
    print("term",n,F,u,len(z),file=sys.stderr)
    for signs in [1,-1]:yield 1,[canon(combine(Counter(),D,signs))]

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
@lru_cache(None)
def tf(n,F):
 nb=[0]*n
 for i in bits(F):
  x,y=E[i]
  if nb[x]&nb[y]:return False
  nb[x]|=1<<y;nb[y]|=1<<x
 return True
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
   for d in range(POS):
    for limit in [6,7]:
     if b+d>limit:continue
     r=(limit-b-d)//2
     if limit==7:
      if b+2*r+d!=7 or not tf(b,B):continue
     Q=[q for q in rooted(b,B,r) if limit==6 or tf(q[0],q[1])]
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
 if cv(V)!=Fraction(5,4):raise ValueError("normalization")
 for d,t in B:
  f=[sum((a*V[i] for i,a in v if V[i]),Fraction()) for v in t]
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


def export(name):
 terms=list(conditional_vars())
 print('terms',len(terms),file=sys.stderr)
 W=objective()
 V=[c5(n,F) for n,F,x,y in at]
 with open(name,'w') as f:
  print(' '*70,file=f)
  print(*(float(W[i]) for i in range(len(at))),file=f)
  print(*(int(v!=0) for v in V),file=f)
  cnt=Counter()
  nz=0
  for d,t in face(chain(terms,blocks())):
   cnt[d]+=1
   print(d,file=f)
   for v in t:
    nz+=len(v)
    print(len(v),*(a for (i,j) in v for a in (i,float(j))),file=f)
  f.seek(0)
  print(len(at),sum(cnt.values()),len(terms),file=f,end=' ')
  print(cnt,'entries',sum(k*(k+1)//2*b for k,b in cnt.items()),'coeffs',nz,file=sys.stderr)
if __name__=="__main__":export("all7.sdp")
