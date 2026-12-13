#!/usr/bin/env python3
"""Rational-function Hamiltonian identity and sign-obstruction audit."""
from itertools import permutations, combinations, product
from fractions import Fraction as Q
from math import comb, factorial, prod
from functools import cache
from random import Random
if not __debug__:
    raise SystemExit("Use Python without -O")

def tour(n,mask):
    row=[0]*n
    for k,(i,j) in enumerate(combinations(range(n),2)):
        if mask>>k&1: i,j=j,i
        row[i]|=1<<j
    return row

def paths(T,a):
    n=len(T)
    for p in permutations(range(n)):
        if not all(T[i]>>j&1 for i,j in zip(p,p[1:])): continue
        spans=[]
        b=0
        for u,v in combinations(range(n),2):
            i,j=p[u],p[v]
            if T[j]>>i&1:
                g=sum(a[k] for k in p[u+1:v])
                spans.append((a[i],g,g+a[i]+a[j]))
                b+=Q(a[i]-a[j],2)
        assert b==sum(Q(a[i]*(n-1-T[i].bit_count()-k),2) for k,i in enumerate(p))
        yield spans,b

def check(T,a):
    N=sum(a)
    D=sum(x*y for x,y in combinations(a,2))
    # q is chosen so every coefficient fits in one digit.
    q=factorial(N)+1
    fac=[1]
    for j in range(1,N+1): fac.append(fac[-1]*((q**j-1)//(q-1)))
    @cache
    def f(s):
        if not s:return 1
        n=sum(v for j,v in enumerate(a) if s>>j&1)
        val=0
        for i,x in enumerate(a):
            if s>>i&1:
                d=sum(y for j,y in enumerate(a) if (s&T[i])>>j&1)
                val+=q**d*(fac[n-1]//(fac[x-1]*fac[n-x]))*f(s^(1<<i))
        return val
    val=f((1<<len(a))-1)
    mass=mean=loss=skew=e=0
    for spans,b in paths(T,a):
        u=prod(Q(g,L) for a0,g,L in spans)
        beta=sum(L**2-g**2 for a0,g,L in spans)
        mass+=u
        mean+=u*b
        loss+=u*(Q(beta,12)-b*b)
        skew+=u*(b**3-b*beta/4)
        e+=prod(Q(q**a0*(1-q**g),1-q**L) for a0,g,L in spans)
    assert mass==1 and mean==0
    assert val==e*(fac[N]//prod(fac[x] for x in a))
    W=[]
    for j in range(D+1):
        val,r=divmod(val,q)
        W.append(r)
    assert val==0
    var=Q(N**3-sum(x**3 for x in a),36)+Q(D,12)
    assert (var-loss)*4*sum(W)==sum((2*j-D)**2*x for j,x in enumerate(W))
    assert skew*8*sum(W)==sum((2*j-D)**3*x for j,x in enumerate(W))

def diff(n,b):
    m=comb(n,2)//2-sum(b)
    if m<0:return []
    p=[1]+[0]*m
    mult=[0,2-n]+[1]*(n-1)
    for d,count in enumerate(b,2):
        mult[d-1]+=count
        mult[d+1]-=count
    for j,c in enumerate(mult):
        for _ in range(max(0,c)):
            for k in range(m,j-1,-1):p[k]-=p[k-j]
        for _ in range(max(0,-c)):
            for k in range(j,m+1):p[k]+=p[k-j]
    return p

def audit():
    rng=Random(1263)
    count=0
    for a in [(1,1,1),(2,1,1,1),(1,2,3,4),(3,4,5,1),(1,)*5,(2,2,1,3,1),(1,2,1,2,1,2),(1,3,1,1,1,1,1)]:
        n=len(a)
        for mask in (range(1<<comb(n,2)) if n<=4 else [rng.getrandbits(comb(n,2)) for _ in range(60)]):
            check(tour(n,mask),a)
            count+=1
    print("Path identities and first three moments",count)
    for n in range(2,6):
        bad=[]
        for b in product(*(range(n-d+1) for d in range(2,n))):
            p=diff(n,b)
            if min(p,default=0)<0:bad.append((b,p))
        assert not bad if n<5 else len(bad)==2
        print("individual path obstructions",n,bad)
    T=(54,44,24,49,34,4)
    costs=[sum(T[j]>>i&1 for i,j in combinations(p,2)) for p in permutations(range(6))]
    assert min(costs)==costs[0]==3
    assert diff(6,(0,3,0,0))==[1,4,6,3,-1]
    print("optimal path example",costs.count(3),"minimum orders")
    print("PASS")
if __name__=="__main__":audit()
