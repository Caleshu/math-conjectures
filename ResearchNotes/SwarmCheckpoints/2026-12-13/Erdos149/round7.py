#!/usr/bin/env python3
"""Exploratory exact rounding for the projected SDP. Generation only."""
import os
os.environ.update(ORDER="7",POS="2",EXT="2",FREE="all",TRIANGLE_FREE="1",VECLIB_MAXIMUM_THREADS="1")
from flags4 import *
import math,io,subprocess,time
from pathlib import Path
def numerical(B,V):
 stream=io.StringIO()
 print(len(at),len(B),file=stream)
 print(*(float(V[i]) for i in range(len(at))),file=stream)
 for d,t in B:
  print(d,file=stream)
  for v in t:print(len(v),*(a for (i,j) in v for a in (i,float(j))),file=stream)
 v=subprocess.run(["./interior","650",".01","1.5","2","0","0.000001"],input=stream.getvalue().encode(),stdout=subprocess.PIPE,check=True).stdout
 return list(map(float,v.split()))
def sparse_add(u,v,b):
 for i,t in v.items():
  z=u.get(i,0)+b*t
  if z:u[i]=z
  elif i in u:del u[i]
def choose(cols,K):
 A={}
 for j in sorted(range(len(cols)),key=lambda j:len(cols[j])):
  x={i:Fraction(v) for i,v in cols[j] if i in K}
  if not x:continue
  y={j:Fraction(1)}
  while x:
   u=max(x)
   if u not in A:
    s=x[u]
    A[u]=({k:v/s for k,v in x.items()},{k:v/s for k,v in y.items()})
    break
   p,q=A[u]
   f=-x[u]
   sparse_add(x,p,f);sparse_add(y,q,f)
  if len(A)==len(K):break
 if len(A)!=len(K):raise ValueError(("rank",len(A),len(K)))
 print('basis',len(A),'fill',sum(len(g)+len(h) for g,h in A.values()),'norm',max(float(abs(q)) for x,y in A.values() for q in y.values()),flush=True)
 return A
def project(B,V,values,scale):
 K={j for j,(n,F,x,y) in enumerate(at) if j and c5(n,F)}
 cols=[]
 answer=[]
 scalar={}
 for d,t in B:
  l=0
  for i in range(d):
   for j in range(i+1):
    cell=t[l];l+=1
    if d==1 and len(cell)==1 and cell[0][1]==1:scalar[cell[0][0]]=len(cols)
    cols.append(tuple((v,c if i==j else c*2) for v,c in cell))
    answer.append(round(values[len(answer)]*scale/(1 if i==j else math.sqrt(2))))
 if len(values)!=len(answer):raise ValueError("size")
 S=Counter({j:-q*scale for j,q in V.items()})
 S[0]+=Fraction(5,4)*scale
 for x,c in zip(answer,cols):
  for j,q in c:S[j]-=x*q
 print("cells",len(cols),"maximum error",float(max(map(abs,S.values())))/scale,flush=True)
 A=choose(cols,K)
 t={i:S[i] for i in K if S[i]}
 change={}
 while t:
  i=max(t)
  a,b=A[i]
  k=t[i]
  sparse_add(t,a,-k)
  sparse_add(change,b,k)
 for j,v in change.items():
  answer[j]+=v
  for i,q in cols[j]:S[i]-=q*v
 for i,z in S.items():
  if z:
   if not i or i in K:raise ValueError(("residual",i,z))
   answer[scalar[i]]+=z
   change[scalar[i]]=z
 print("corrected",len(change),"maximum correction",float(max(map(abs,change.values())))/scale,flush=True)
 den=math.lcm(*(v.denominator for v in answer))
 return den*scale,[v.numerator*(den//v.denominator) for v in answer]
def run():
 V=objective()
 B=list(face(list(variables())+list(blocks())))
 values=numerical(B,V)
 den,X=project(B,V,values,1<<44)
 print("denominator",den,flush=True)
 with open("triangle7.cert","w") as f:
  print(den,file=f)
  start=0
  for d,t in B:
   print(d,*X[start:start+len(t)],file=f)
   start+=len(t)
if __name__=='__main__':run()
