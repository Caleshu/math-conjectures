"""Finite checks for tie-recovery-20261215.md. Python 3 standard library."""
from fractions import Fraction as F
from math import factorial,isqrt
from itertools import combinations
import random

def bounds():
    lower=lambda x:sum(x**i/factorial(i) for i in range(21))
    assert lower(F(36,7))>160
    t=F(60,7)
    assert lower(t)>80*(1+t+t*t/2)
    assert 162**28<2**206
    assert F(28,80)+F(3,14)<1
    for s in range(197,2600):
        c=(5*s+27)//28
        assert c-3*F(s,28)>3
        assert F(s,28)*144/s==F(36,7)
        assert F(5*s,84)*144/s==F(60,7)
    return 2403

def small_matchings():
    total=0
    for m in range(2,7):
        E=list(combinations(range(m),2))
        for subset in range(1<<len(E)):
            classes=[set() for _ in range(m)]
            edges=0
            for j,(a,b) in enumerate(E):
                if (subset>>j)&1:
                    group=classes[(a+b)%m]
                    assert not ({a,b}&group)
                    group.update((a,b))
                    edges+=1
            assert max(map(len,classes))*m>=2*edges
            total+=1
    return total

def det(A):
    n=len(A)
    if n==1: return A[0][0]
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in A[1:]])
               for j,x in enumerate(A[0]))
def cramer(A,b,p=0):
    d=det(A)
    assert (d%p if p else d)
    numer=[det([r[:j]+[v]+r[j+1:] for r,v in zip(A,b)]) for j in range(len(A))]
    if p: return tuple(c*pow(d,-1,p)%p for c in numer)
    return tuple(F(c,d) for c in numer)
def norm(y): return y[0]**2+y[1]**2
def pin(pairs):
    A=[[2*(x-y) for x,y in zip(a,b)] for a,b in pairs]
    return cramer(A,[norm(a)-norm(b) for a,b in pairs])
def target(pairs,p=0):
    A=[[-2*i[0],-2*i[1],1] for i,j in pairs]
    b=[norm(j)-2*(i[0]*j[0]+i[1]*j[1]) for i,j in pairs]
    x,y,q=cramer(A,b,p)
    assert (not ((norm((x,y))-q)%p) if p else norm((x,y))==q)
    return x,y

def rational():
    rng=random.Random(982)
    done=0
    while done<500:
        gen=lambda:(rng.randrange(-20,21),rng.randrange(-20,21))
        u=gen()
        known=[gen() for _ in range(3)]
        if u in known or det([[a,b,1] for a,b in known])==0: continue
        def rotate(o,x):
            return (o[0]-(x[1]-o[1]),o[1]+(x[0]-o[0]))
        pairs=[(p,rotate(u,p)) for p in known]
        a,b=(pairs[0][0],pairs[1][0])
        if det([[*q,1] for q in [u,a,b]])==0: continue
        assert pin(pairs[:2])==u
        assert target([(p,rotate(p,u)) for p in known])==u
        done+=1
    return done

def prime(x):
    return all(x%i for i in range(2,isqrt(x)+1))
def regular(n):
    # A reduction modulo a prime with a primitive n-th root and sqrt(-1).
    p=next(4*n*k+1 for k in range(1,200) if prime(4*n*k+1))
    i=next(x for x in range(1,p) if (x*x+1)%p==0)
    w=next(x for x in range(2,p) if pow(x,n,p)==1 and all(
        pow(x,n//q,p)!=1 for q in range(2,n+1) if n%q==0 and prime(q)))
    P=[]
    for j in range(n):
        x,y=pow(w,j,p),pow(w,-j,p)
        P.append(((x+y)*pow(2,-1,p)%p,(x-y)*pow(2*i,-1,p)%p))
    assert len(set(P))==n and all(norm(x)%p==1 for x in P)
    return p,P

def recovery():
    rng=random.Random(1234)
    first=second=0
    for n in (197,241,303,411,577):
        p,P=regular(n)
        for _ in range(3):
            known={i:P[i] for i in rng.sample(range(n),2*isqrt(n))}
            for j in range(2):
                new={}
                for u in range(n):
                    if u in known: continue
                    pairs=[]
                    for i in known:
                        v=(2*i-u)%n
                        if v in known: pairs.append((known[i],known[v]))
                        if len(pairs)==3: break
                    if len(pairs)==3: new[u]=target(pairs,p)
                if j: second+=len(new)
                else: first+=len(new)
                known.update(new)
            assert [known[i] for i in range(n)]==P
    assert second>0
    return first,second

if __name__=="__main__":
    print("bounds",bounds(),"subgraphs",small_matchings(),"rational pairs",rational())
    print("recovered in rounds",recovery())
