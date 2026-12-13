#!/usr/bin/env python3
"""Certify the eight ways to delete one edge per interface of C5[2]."""
from itertools import product
from functools import lru_cache
E=[(2*i+j,2*((i+1)%5)+k) for i in range(5) for j,k in product(range(2),repeat=2)]
def instance(Q,n=10):
 D=[{y for e in Q if x in e for y in e if x!=y} for x in range(n)]
 J=[sum(1<<i for i,f in enumerate(Q) if (D[x]|D[y]).isdisjoint(f)) for x,y in Q]
 P=[4-len(N) for N in D]
 L=[20-3*(P[x]+P[y])-sum(P[z] for z in D[x]|D[y]) for x,y in Q]
 h=[sum(not D[i].isdisjoint(e) for e in Q) for i in range(n)]
 return J,L,min([h[i] for i in range(n) if P[i]]+[100])
def bits(S):
 while S:
  v=S&-S
  yield v.bit_length()-1
  S-=v

def test(J,L,limit=30000):
 n=len(L)
 count=0
 @lru_cache(None)
 def f(S):
  nonlocal count
  count+=1
  if count>limit:raise TimeoutError
  w=S.bit_count()
  t=(n-w)//2
  nodes=sorted(bits(S),key=lambda i:L[i])
  if not w:return True
  if L[nodes[0]]<=t:return False
  if all(L[v]>=i+t+1 for i,v in enumerate(nodes)):return True
  for i,v in enumerate(nodes):
   if L[v]>=i+t+1:continue
   # hall failure at a set of size s only if all its members have L<=s-1+t
   s=i+1
   X=sum(1<<u for u in nodes if L[u]<s+t)
   if X.bit_count()<s:continue
   # Search for a Hall obstruction of size s using lazy pair checks.
   def bad(A,z):
    if not z:return True
    while A.bit_count()>=z:
     u=(A&-A).bit_length()-1
     A^=1<<u
     W=A
     for j in bits(A&J[u]):
      if L[u]+L[j]>=s+2*t and f(S^(1<<u)^(1<<j)):
       W^=1<<j
     if bad(W,z-1):return True
    return False
   if bad(X,s):return False
  return True
 try:return f((1<<n)-1),count
 except TimeoutError:return None,count

for b in product((0,1),repeat=5):
 if any(b>t[i:]+t[:i] for t in (b,b[::-1]) for i in range(5)):continue
 M=[(2*i+(1-b[i]),2*((i+1)%5)) for i in range(5)]
 Q=[e for e in E if e not in M]
 J,L,h=instance(Q)
 result,states=test(J,L,5000)
 print(b,"h",h,"states",states,"ok",result)
 if h<5 or not result:raise RuntimeError("uncertified case")
