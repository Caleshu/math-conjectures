
P=[i for i in range(2,106) if all(i%j for j in range(2,i))]
def h(n):
    z=r=0
    for p in P:
        while n%p==0:
            r^=w[p]//53;z=(z+w[p])%53;n//=p
    return (r,z) if n==1 else None
from collections import defaultdict
def v(n):
    a=[0]*27
    for i,p in enumerate(P):
        while n%p==0:
            n//=p;a[i]+=1
    return a
def combine(row):return [sum(z) for z in zip(*[v(n) for n in row])]
def diff(x,y):return [a-b for a,b in zip(v(x),v(y))]
def null(matrix,p):
    a=[[x%p for x in row] for row in matrix]
    piv=[]
    for j in range(len(a[0])):
        b=next((k for k in range(len(piv),len(a)) if a[k][j]),None)
        if b is None:continue
        i=len(piv);a[i],a[b]=a[b],a[i]
        u=pow(a[i][j],-1,p)
        a[i]=[x*u%p for x in a[i]]
        for k in range(len(a)):
            if k!=i and a[k][j]:
                a[k]=[(x-y*a[k][j])%p for x,y in zip(a[k],a[i])]
        piv.append(j)
    vals=[]
    for j in range(len(a[0])):
        if j in piv:continue
        z=[0]*len(a[0]);z[j]=1
        for i,k in enumerate(piv):z[k]=-a[i][j]%p
        vals.append(z)
    return vals
import sys,collections
from math import gcd
from functools import lru_cache
v=lru_cache(None)(v)
diff=lru_cache(None)(diff)
def residual(rows,e):
    bas={}
    for row in rows:
        x=row
        while True:
            j=next((k for k,a in enumerate(x) if a),None)
            if j is None:break
            if j not in bas:bas[j]=x;break
            y=bas[j]
            a,b=x[j],y[j]
            if a%b==0:
                x=[i-(a//b)*r for i,r in zip(x,y)]
            else:
                bas[j]=x
                x=[i-(b//a)*r for i,r in zip(y,x)]
    ix=1
    for j in range(27):
        if j not in bas: ix=0;break
        ix*=abs(bas[j][j])
    ev=[]
    for z in e:
        x=z[:]
        for j in range(27):
            if x[j]!=0 and j in bas:
                y=bas[j]
                x=[i-(x[j]//y[j])*r for i,r in zip(x,y)]
        ev.append(any(x))
    return ix,tuple(ev)
terms=[]
for n in range(1,212):
    a=n
    for p in P:
        while a%p==0:a//=p
    if a==1:terms.append((n,[i for i,x in enumerate(v(n)) for k in range(x)]))
summary=collections.Counter()
seen=set()
for line in sys.stdin:
    if not line[0].isdigit():continue
    c,*W=map(int,line.split())
    W=tuple(W)
    if W in seen:continue
    seen.add(W)
    g=defaultdict(list)
    for n,q in terms:g[sum(W[i] for i in q)%53].append(n)
    d=[diff(n,x) for i,row in g.items() if i!=c for n in row[:1] for x in row[1:]]
    e=[diff(n,x) for n in g[c][:1] for x in g[c][1:]]
    ix,ev=residual(d,e)
    summary[ix,ev]+=1
    if any(ev) and summary[ix,ev]<4:print(ix,ev,c,g[c],W)
print(summary)
