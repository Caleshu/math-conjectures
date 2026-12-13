#!/usr/bin/env python3
"""Necessary-condition dynamic program. See Critical.md for the proof."""
from functools import lru_cache

def lo(k,n):
 if n<k:return 999999
 if n==k:return 999999 if k>10 else k*(k-1)//2
 if n==k+1:return 999999
 if n>=2*k-1:return ((k+1)*(k-2)*n-k*(k-3)+2*k-3)//(2*k-2)
 if k>=13:return 999999
 p=n-k
 if p>4 or (k==12 and p!=4):return 999999
 if k==12:return 110
 U=max(k-p-p//2,0)
 return ((k-1)*n+p*U+1)//2

@lru_cache(None)
def cap(n,k,s,b):
 best=-1
 for mask in range(1,32):
  supp=[i for i in range(5) if mask>>i&1]
  if min(supp)*s>b:continue
  upper=n
  total=0
  prev=0
  for j in supp:
   w=7 if j==4 else 10
   vv=max(supp)+k-1
   def bound(t):
    if t==1:return w
    if t==0:return 0
    return t*(vv+w+1)//2
   if s*j>b:
    upper=min(upper,bound(s-1))
    q=b//j
    upper=min(upper,q+((s+q)*(k-1)+2*b)//2)
   upper=min([upper]+[k-1+i+bound(s-2)+(i>=j) for i in supp if i+(s-1)*j>b])
   if j==min(supp) and upper<n:break
   if j>0:total+=upper*(j-prev)
   prev=j
   upper-=1
  else:best=max(best,((k-1)*n+total)//2)
 return best

def dp(start,show=True):
 states={n:12*n for n in range(41,start+1)}
 stops=[]
 for k in range(21,9,-1):
  nxt={}
  if show:print('k',k,states)
  for n,e in states.items():
   if e<lo(k,n):continue
   if n<=k+14 and e*2>=n*(n-11):stops.append((k,n,e,'alpha2'))
   if k==10:stops.append((k,n,e,'clique'));continue
   s=max(3,(2*n+k+12)//(k+13))
   for b in range(s*4+1):
    E=min(e,cap(n,k,s,b))
    if E<lo(k,n):continue
    for j in range(k-1,n-s+1):
     r=n-j
     total=r*(k-1)+b
     lost=max(total-r*(r-1)//2+s*(s-1)//2,(total+j+1)//2,s*(k-1)+b)
     upper=min(E-lost,(k+2)*j//2,(j*(k+3)-total+r*(r-1)-s*(s-1))//2,j*(j-1)//2)
     if upper>=lo(k-1,j):nxt[j]=max(nxt.get(j,0),upper)
  states=nxt
  if not states:break
 if show:print('stops',stops)
 return stops
if __name__=="__main__":
 if dp(55):raise RuntimeError("unresolved state")
 print("No surviving states through order 55")
