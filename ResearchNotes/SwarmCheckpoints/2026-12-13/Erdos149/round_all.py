#!/usr/bin/env python3
"""Convert a numerical point on the projected system into an exact certificate."""
from flags_all import *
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
def run():
 V=objective()
 scale=1<<45
 values=array('d')
 with open("session13.bin","rb") as f:values.fromfile(f,137095)
 K={j for j,(n,F,x,y) in enumerate(at) if j and c5(n,F)}
 cols=[]
 answer=[]
 scalar={}
 dims=[]
 S=Counter({j:-q*scale for j,q in V.items()})
 S[0]+=Fraction(5,4)*scale
 for d,t in face(chain(conditional_vars(),blocks())):
  dims.append(d)
  l=0
  for i in range(d):
   for j in range(i+1):
    cell=t[l];l+=1
    if d==1 and len(cell)==1 and cell[0][1]==1:scalar.setdefault(cell[0][0],len(cols))
    x=round(values[len(answer)]*scale/(1 if i==j else math.sqrt(2)))
    answer.append(x)
    keep=False
    for v,c in cell:
     S[v]-=x*(c if i==j else c*2)
     if v in K:keep=True
    cols.append(tuple((v,c if i==j else c*2) for v,c in cell) if keep else ())
 if len(values)!=len(answer):raise ValueError("size")
 print("cells",len(cols),"maximum face error",float(max(abs(S[i]) for i in K))/scale,flush=True)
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
 X=[v.numerator*(den//v.denominator) for v in answer]
 den*=scale
 print("denominator",den,"min scalar",min(X[i] for i in scalar.values())/den,flush=True)
 with open("general7.cert","w") as f:
  print(den,file=f)
  start=0
  for d in dims:
   u=d*(d+1)//2
   print(d,*X[start:start+u],file=f)
   start+=u
if __name__=='__main__':run()
