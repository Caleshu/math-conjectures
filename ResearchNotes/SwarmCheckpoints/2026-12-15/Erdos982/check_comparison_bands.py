"""Exact checks for short-singleton and comparison-bands.
Run python3 -B check_comparison_bands.py
"""
from collections import Counter
from itertools import combinations,product
from check_middle import hull
from check_opposite_cuts import triangular,norm,sub
from random import Random

def step(n,i,j):return min((i-j)%n,(j-i)%n)
def positions(n,a,r):
    P=a-1
    Q=4*a
    L=r-a
    U=(r+n+2*a)//2
    V=(r+2*a)//2
    return P,Q,L,U,V
def setup(n,a,r):
    s,q,l,u,v=positions(n,a,r)
    tests=[(q,l),(q,r)]+[(i%n,j) for i in (u,v) for j in (s,q,l,r)]
    assert 0<=s<q<l<r<n
    assert step(n,q,l)-step(n,q,r)>=a
    for i,t in ((u,[s,r,l,q]),(v,[q,l,r,s])):
        assert all(step(n,i,z)-step(n,i,y)>=a for y,z in zip(t,t[1:]))
    return [(j-i)%n for i,j in tests]

def indices():
    cases=0
    rng=Random(9820)
    for n in list(range(3,164))+[235,301,402,699,1000,1947,2900]:
        for a in set(range(1,min(6,n//10+2)))|{n//10-1,n//10,n//20}:
            if a<1:continue
            ctr=Counter()
            for r in range((n+1)//2+5*a,n):
                for i,d in enumerate(setup(n,a,r)):ctr[i,d]+=1
                cases+=1
            assert all(c<=1+(i>=2) for (i,d),c in ctr.items())
            assert sum(abs(2*r-n)<10*a for r in range(1,n))<=10*a
    for n in (10**43,10**43+1,10**83+333):
        for a in (1,3,10**17,(n-3)//10):
            for r in ((n+1)//2+5*a,n-1,rng.randrange((n+1)//2+5*a,n)):
                setup(n,a,r)
                cases+=1
    print("position and gap tests",cases)

def polygon(V,hexagonal,C):
    n=len(V)
    D=V if hexagonal is None else [[norm(sub(x,y),hexagonal) for y in V] for x in V]
    m=n//2
    G=set()
    lag=Counter()
    dec=0
    missing=0
    B=0
    tiny_sole=False
    for p,R in enumerate(D):
        palette=set(R)-{0}
        dec+=m-len(palette)
        halves=[]
        for eps in (1,-1):
            last={}
            for k in range(1,m+1):
                x=(p+eps*k)%n
                v=R[x]
                if v in last:
                    h=last[v]
                    y=(p+eps*h)%n
                    pair=tuple(sorted((x,y)))
                    assert pair not in G
                    G.add(pair)
                    lag[k-h]+=1
                last[v]=k
            halves.append(set(last))
        lost=halves[0]^halves[1]
        missing+=len(lost)
        for k,v in enumerate(sorted(palette)[:2]):
            if R.count(v)==1 and step(n,p,R.index(v))<=(2 if k==0 else 4):
                tiny_sole=True
                if n>=18:assert v in lost
        d=[step(n,p,x) for x in range(n)]
        inv=Counter()
        for x in range(n):
            for y in range(n):
                if d[x]>d[y] and R[x]<=R[y]:
                    B+=1
                    inv[x]+=1
                    inv[y]+=1
        for x in range(n):
            for y in range(n):
                if d[x]>d[y] and R[x]<=R[y]:
                    assert inv[x]+inv[y]>=2*(d[x]-d[y])
    assert max(lag.values(),default=0)<=n
    assert len(G)==2*dec+missing
    assert len(G)-lag[1]-lag[2]==n-lag[1]+n-lag[2]+2*(dec-n)+missing
    assert B>=len(G)
    C["polygons"]+=1
    C["half-links"]+=len(G)
    C["long links"]+=len(G)-lag[1]-lag[2]
    C["inversions"]+=B
    if n>=18:
        C["large polygons"]+=1
        if not tiny_sole:
            assert all(D[i][i-1]==D[i][(i+1)%n] and D[i][i-2]==D[i][(i+2)%n] for i in range(n))
            assert max(len(set(r))-1 for r in D)>=m
            C["no short singleton"]+=1
def corpus():
    C=Counter()
    grid=list(product(range(4),repeat=2))
    for n in range(3,9):
        for X in combinations(grid,n):
            V=hull(list(X))
            if len(V)==n:polygon(V,False,C)
    for n in range(18,47):
        polygon([(i,i*i) for i in range(n)],False,C)
        if n%3==0:polygon(triangular(n//3),True,C)
    from math import lcm
    for k in range(6,17):
        v=[(1000000-j*j,2000*j+j*j,1000000+1000*j+j*j) for j in range(k)]
        den=lcm(*(d for a,b,d in v))
        pts=[(0,0)]
        for a,b,d in v:
            for u,t in [(a+b,-a),(a,b),(-b,a+b)]:
                pts.append(((u+t)*(den//d),t*(den//d)))
        V=hull(sorted(pts))
        assert len(V)==3*k+1
        polygon(V,True,C)
    # Exact ordinal tables for regular polygons by strict chord growth.
    for n in range(18,37):
        polygon([[step(n,p,q) for q in range(n)] for p in range(n)],None,C)
    assert C["long links"] and C["no short singleton"]>=19
    print(dict(C))

if __name__=="__main__":
    indices()
    corpus()
