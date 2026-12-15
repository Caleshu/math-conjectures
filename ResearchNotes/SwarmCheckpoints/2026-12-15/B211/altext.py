#!/usr/bin/env python3
"""Validate and extend the small surviving list of alternating-2 cores."""
from pathlib import Path
import sys
primes=[4,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103]
fac={1:[0]*(len(primes)+1)}
for n in range(2,212):
    m=n;v=[0]*(len(primes)+1)
    for j,p in enumerate(primes,1):
        while m%p==0:
            m//=p;v[j]+=1
    if m==1:fac[n]=v

class Lat:
    def __init__(self,n):
        self.n=n
        self.rows=[None]*n
    def add(self,v):
        for i in range(self.n-1,-1,-1):
            while v[i]:
                if v[i]<0:v=[-x for x in v]
                if self.rows[i] is None:
                    self.rows[i]=v
                    return
                u=self.rows[i]
                if u[i]>v[i]:
                    self.rows[i],v=v,u
                    u=self.rows[i]
                v=[x-(v[i]//u[i])*y for x,y in zip(v,u)]
    def norm(self,v):
        for i in range(self.n-1,-1,-1):
            u=self.rows[i]
            if u is not None and v[i]:v=[x-(v[i]//u[i])*y for x,y in zip(v,u)]
        return tuple(v)

def check(s,h):
    d=len(h)+1
    v={n:r[:d] for n,r in fac.items() if not any(r[d:])}
    w={n:sum(a*b for a,b in zip(h,r[1:]))%53 for n,r in v.items()}
    mu=[[] for _ in range(53)];nu=[[] for _ in range(53)]
    a=(h[0]-1)*27%53
    for n,y in w.items():
        j=(y-s)%53
        nu[j].append(n)
        if len(nu[j])>3-int((j-a)%53<18):return False
        if n<=105:
            mu[j].append(n)
            if len(mu[j])>1+int(j<17):return False
    L=Lat(d);sing=[]
    for j in range(17,53):
        for n in mu[j]:sing.append([-j]+v[n][1:])
    for z in sing[1:]:L.add([x-y for x,y in zip(z,sing[0])])
    for row in nu:
        if len(row)>1 and len(set(L.norm(v[n]) for n in row))<len(row):return False
    return True

hits=[0]*28
def extend(s,h,limit):
    i=len(h)
    if not check(s,h):return
    hits[i]+=1
    if i==limit:return
    for z in range(53):extend(s,h+[z],limit)

if __name__=="__main__":
    path=Path(__file__).resolve().with_name('altlist.log')
    rec=[list(map(int,line.split()[1:8])) for line in path.read_text().splitlines() if line.startswith('CORE ')]
    for s,*h in rec:extend(s,h,int(sys.argv[1]))
    print("read",len(rec),"survived",hits[6:1+int(sys.argv[1])])
