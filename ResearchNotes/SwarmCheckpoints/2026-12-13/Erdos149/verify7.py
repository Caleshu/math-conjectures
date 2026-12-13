#!/usr/bin/env python3
"""Exact check of the order-seven triangle-free certificate."""
import os
os.environ.update(ORDER="7",POS="2",EXT="2",FREE="all",TRIANGLE_FREE="1")
from flags4 import *
import math
from pathlib import Path
def ensure(x,reason):
 if not x:raise ArithmeticError(reason)
def checkpd(d,X,scale):
 # Produce an integer lower-triangular matrix whose Gram matrix can be
 # subtracted leaving a strictly diagonally dominant positive matrix.
 ensure(len(X)==d*(d+1)//2,"packed triangle")
 if d==1:
  ensure(X[0]>0,"nonpositive scalar")
  return
 L=[[0]*d for i in range(d)]
 M=1<<32
 slack=scale*M//10000000
 for i in range(d):
  for j in range(i+1):
   w=M*entry(X,i,j)-sum(L[i][k]*L[j][k] for k in range(j))
   if i==j:
    ensure(w>slack,"pivot")
    L[i][i]=math.isqrt(w-slack)
   else:
    L[i][j]=w//L[j][j]
 for i in range(d):
  def residual(j):
   return M*entry(X,i,j)-sum(L[i][k]*L[j][k] for k in range(min(i,j)+1))
  ensure(residual(i)>sum(abs(residual(j)) for j in range(d) if j!=i),"diagonal dominance")
def run():
 V=objective()
 B=list(face(list(variables())+list(blocks())))
 count=0
 with open(Path(__file__).with_name("triangle7.cert")) as f:
  scale=int(f.readline())
  ensure(scale>0,"denominator")
  C=Counter({j:q*scale for j,q in V.items()})
  C[0]-=Fraction(5,4)*scale
  for d,t in B:
   order,*Q=map(int,f.readline().split())
   ensure(order==d,"order")
   checkpd(d,Q,scale)
   ix=0
   for i in range(d):
    for j in range(i+1):
     w=Q[ix]*(1 if i==j else 2)
     for u,v in t[ix]:C[u]+=w*v
     ix+=1
   count+=ix
  ensure(not f.read().strip(),"extra data")
 ensure(not any(C.values()),"moment coefficients")
 print("Verified",len(B),"positive definite blocks,",count,"entries and",len(at),"moment identities")
 print("Denominator",scale)
if __name__=="__main__":run()
