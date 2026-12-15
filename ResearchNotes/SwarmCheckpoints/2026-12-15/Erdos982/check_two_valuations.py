"""Exact controls for two-valuations-20261215.md."""
from collections import Counter,defaultdict
from itertools import combinations,product
from random import Random
rng=Random(98234)
stats=Counter()

def components(S,a):
    amin=min(a[x,y] for x,y in combinations(S,2))
    d={}
    for x in S:
        D=tuple(y for y in S if y==x or a[x,y]>amin)
        d[D]=set(D)
    assert len(d)>1 and sum(map(len,d))==len(S)
    return sorted(d.values(),key=len,reverse=True)

def recursive(S,a,b):
    R=components(S,a);C=components(S,b)
    if len(R[0])<len(C[0]):R,C=C,R
    n=len(S)
    if 2*len(C[0])<=n:
        return 2*max(n*n-sum(len(X)**2 for X in H) for H in (R,C))
    stats['majority steps']+=1
    R,C=R[0],C[0]
    w,x,y,z=len(R&C),len(R-C),len(C-R),n-len(R|C)
    assert 2*(w*z+x*y)-(y+z)**2==(y-z)**2+2*(w-z)*z+2*(x-y)*y>=0
    return recursive(tuple(sorted(R)),a,b)+2*(len(R)*(n-len(R))+w*z+x*y)

def check(S,a,b,L=None):
    if L is None:L={t:a[t]+b[t] for t in a}
    T=U=0
    for p in S:
        D=defaultdict(Counter)
        tab={}
        for x in S:
            if p==x:continue
            t=L[p,x]
            c=a[p,x]+b[p,x]
            assert tab.setdefault(t,c)==c
            D[t][a[p,x]]+=1
        T+=sum(max(g.values()) for g in D.values())
        U+=len(D)
    n=len(S)
    assert 2*T>=recursive(S,a,b)>=n*n
    stats['inputs']+=1
    return T,U

def evaluate(S,f):
    out={}
    for x,y in combinations(S,2):
        out[x,y]=out[y,x]=f(x,y)
    return out

def binary():
    for k in range(1,9):
        S=range(2**k)
        a=evaluate(S,lambda x,y:k-(x^y).bit_length())
        b=evaluate(S,lambda x,y:((x^y)&-(x^y)).bit_length()-1)
        T,_=check(S,a,b)
        assert 2*T==len(S)**2
        stats['sharp binary']+=1

def tree(S):
    a={}
    def visit(V,k):
        if len(V)<2:return
        V=list(V);rng.shuffle(V)
        c=rng.randrange(1,len(V))
        U,V=V[:c],V[c:]
        for x in U:
            for y in V:a[x,y]=a[y,x]=k
        visit(U,k+rng.randrange(1,4));visit(V,k+rng.randrange(1,4))
    visit(S,0)
    return a

def gaussian():
    for u,v in ((2,1),(3,2),(4,1)):
        p=u*u+v*v
        def valuation(x,y):
            r=0
            while (u*x+v*y)%p==0 and (u*y-v*x)%p==0:
                x,y=(u*x+v*y)//p,(u*y-v*x)//p
                r+=1
            return r
        for it in range(220):
            S=rng.sample(list(product(range(-6,7),repeat=2)),rng.randrange(3,24))
            a=evaluate(S,lambda z,w:valuation(z[0]-w[0],z[1]-w[1]))
            b=evaluate(S,lambda z,w:valuation(z[0]-w[0],w[1]-z[1]))
            L=evaluate(S,lambda z,w:(z[0]-w[0])**2+(z[1]-w[1])**2)
            for e,d in L.items():
                k=0
                while d%p==0:k+=1;d//=p
                assert k==a[e]+b[e]
            T,U=check(S,a,b,L)
            stats['Gaussian corrections']+=T-U
            stats['Gaussian savings kept']+=len(S)*(len(S)-1)-T

if __name__=='__main__':
    binary()
    gaussian()
    for _ in range(850):
        S=range(rng.randrange(2,28))
        check(S,tree(S),tree(S))
    assert stats['majority steps']>0 and stats['Gaussian savings kept']>0
    print(dict(stats))
