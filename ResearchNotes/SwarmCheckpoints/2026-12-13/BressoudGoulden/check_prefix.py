#!/usr/bin/env python3
"""Exact fixed-prefix obstruction and two independent audits. No packages required."""
from collections import Counter
from itertools import combinations, permutations
from math import comb
from functools import cache
from fractions import Fraction
if not __debug__:
    raise SystemExit("Run without -O")

def convolution(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            out[i+j]+=x*y
    return tuple(out)

def plus(p,q):
    v=list(p)+[0]*max(0,len(q)-len(p))
    for j,x in enumerate(q):
        v[j]+=x
    return tuple(v)

@cache
def gaussian(h,w):
    if not h or not w: return (1,)
    # Pascal recurrence, first direction.
    return plus(gaussian(h,w-1),(0,)*w+gaussian(h-1,w))

@cache
def rectangle(h,w):
    # Independent audit. Position sum of a subset of size h.
    if h>w: return rectangle(w,h)
    base=h*(h-1)//2
    d=[0]*(h*w+1)
    for s in combinations(range(h+w),h):
        d[sum(s)-base]+=1
    return tuple(d)

def tournament(r,mask):
    T=[0]*r
    for k,(i,j) in enumerate(combinations(range(r),2)):
        if mask>>k & 1: i,j=j,i
        T[i]|=1<<j
    return tuple(T)

def unimodal(p):
    m=p.index(max(p))
    return list(p[:m+1])==sorted(p[:m+1]) and list(p[m:])==sorted(p[m:],reverse=True)

def parts(n,r,u):
    if r==0:
        if n==0: yield ()
        return
    for i in range(min(u,n-r+1),(n+r-1)//r-1,-1):
        for a in parts(n-i,r-1,i): yield (i,)+a

def prefix(T,a,c):
    """Gaussian order sum on a specified prefix set. Omit cross and suffix."""
    @cache
    def f(s):
        if s==0: return (1,)
        total=sum(x for i,x in enumerate(a) if s>>i & 1)
        p=()
        for i,x in enumerate(a):
            if s>>i & 1:
                shift=sum(y for j,y in enumerate(a) if (T[i]&s)>>j & 1)
                p=plus(p,(0,)*shift+convolution(gaussian(x-1,c+total-x),f(s^(1<<i))))
        return p
    return f((1<<len(a))-1)

def order_audit(T,a,c):
    p=()
    for pi in permutations(range(len(a))):
        z=(1,)
        shift=0
        for k,i in enumerate(pi):
            shift+=sum(a[j] for j in pi[k+1:] if T[i]>>j & 1)
            z=convolution(z,rectangle(a[i]-1,c+sum(a[j] for j in pi[k+1:])))
        p=plus(p,(0,)*shift+z)
    return p

def all_words(a):
    r=list(a)
    w=[]
    def extend():
        if not any(r):
            yield tuple(w)
            return
        for i,x in enumerate(r):
            if x:
                w.append(i)
                r[i]-=1
                yield from extend()
                r[i]+=1
                w.pop()
    yield from extend()

def direct(T,a):
    """Compute the published major statistic on actual words, including the last-order event."""
    p=Counter()
    u=Counter()
    n=len(a)
    for w in all_words(a):
        last=[-1]*n
        for k,i in enumerate(w): last[i]=k
        val=0
        for i,j in combinations(range(n),2):
            s=[x for x in w if x in (i,j)]
            val+=sum(k for k in range(1,len(s)) if T[s[k]]>>s[k-1] & 1)
        p[val]+=1
        if last[-1]==min(last): u[val]+=1
    return tuple(p[i] for i in range(max(p)+1)),tuple(u[i] for i in range(max(u)+1))

def check_moments(T,a,p):
    N=sum(a)
    D=sum(a[i]*a[j] for i,j in combinations(range(len(a)),2))
    V=Fraction(N**3-sum(x**3 for x in a),36)+Fraction(D,12)
    for i,j,k in combinations(range(len(a)),3):
        if (T[i]>>j)&1==(T[j]>>k)&1==(T[k]>>i)&1:
            V-=Fraction(2*a[i]*a[j]*a[k],a[i]+a[j]+a[k])
    assert sum((2*i-D)*x for i,x in enumerate(p))==0
    assert sum((2*i-D)**2*x for i,x in enumerate(p))==4*V*sum(p)

def check_sizes(Nmax,pairs_only):
    checked=0
    failures=[]
    for n in range(2,Nmax+1):
        for c in range(1,n):
            for r in ([2] if pairs_only else range(1,n-c+1)):
                for a in parts(n-c,r,n-c):
                    for mask in range(1<<comb(r,2)):
                        T=tournament(r,mask)
                        p=prefix(T,a,c)
                        assert p==order_audit(T,a,c)
                        checked+=1
                        if not unimodal(p): failures.append((a,c,T))
    return checked, failures

def main():
    checks,failures=check_sizes(6,False)
    assert failures==[]
    print("All proper prefix kernels through total size 6",checks,"failures",len(failures))
    checks,failures=check_sizes(16,True)
    assert failures==[((10,1),5,(2,0)),((10,1),5,(0,1))]
    print("Two-letter prefix kernels through total size 16",checks,"failures",failures)
    for T,a,start,expect in [
        ((2,4,1,7),(4,1,1,1),5,(11,10,11)),
        ((2,0,3),(10,1,5),25,(315,314,315))]:
        p,u=direct(T,a)
        assert p==prefix(T,a,0) and unimodal(p)
        assert u==prefix(T[:-1],a[:-1],a[-1])==order_audit(T[:-1],a[:-1],a[-1])
        assert u[start:start+3]==expect and not unimodal(u)
        assert unimodal(convolution(u,(1,1)))
        check_moments(T,a,p)
        print("Original words",a,"total",sum(p),"conditioned",sum(u),"dip at",start,expect,"full unimodal")
    for k in range(1,101):
        m=4*k
        p=prefix((2,4,1),(m,1,1),1)
        written=plus(plus((0,)+convolution((1,1),gaussian(m-1,3)),
                   (0,)+convolution((1,)+(0,)*(m-1)+(1,),gaussian(m-1,2))),
                   (0,)*m+convolution((1,1),gaussian(m-1,1)))
        assert p==written==((0,)+p[:0:-1])
        assert p[6*k-1]==p[6*k]+1==p[6*k+1]
        assert unimodal(convolution(p,(1,1)))
    print("Infinite obstruction formula and adjacent smoothing tested for k=1..100")
    print("PASS")
if __name__=="__main__": main()
