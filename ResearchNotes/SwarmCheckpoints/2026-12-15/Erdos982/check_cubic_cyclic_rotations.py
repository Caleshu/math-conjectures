"""Independent exact controls for cubic-cyclic-rotations-20261215.md."""
from fractions import Fraction as F
from itertools import permutations,product,combinations
from math import gcd,comb
import sympy as S

def valuation(x,p):
    if not x: return 10**6
    if isinstance(x,F): return valuation(x.numerator,p)-valuation(x.denominator,p)
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k

def signs():
    X,Y,Z=S.symbols("X Y Z")
    for s,t in product((-1,1),repeat=2):
        assert S.expand(X+s*S.I*Y-s*t*(Z+t*S.I*Y)-(X-s*t*Z))==0
    count=0
    for heights in product(range(8),repeat=3):
        H=sorted(heights)
        typ=H[0]==H[2] or H[1]==0
        allowed=True
        for a,b in product((-1,1),repeat=2):
            slopes=(a*heights[0],b*heights[1],a*b*heights[2])
            for powers in [(0,1,3),(0,2,9),(3,5,7)]:
                vals=[sum(x*y for x,y in zip(powers,z)) for z in permutations(slopes)]
                unique=vals.count(min(vals))==1
                assert unique==(len(set(slopes))==3)
                if unique:allowed=False
                count+=1
        assert allowed==typ
    return count

def logfloor(n,p):
    k=0
    while n>=p: n//=p;k+=1
    return k
def poly_checks():
    X,Y=S.symbols("X Y")
    count=0
    for p in [2,3,5,7]:
        for b in range(1,8):
            for e in [p,2*p,3*p]:
                if b%p==0:continue
                P=lambda x:(1+x)**b*S.cancel(((1+x)**e-1)/(e*x))
                Q=lambda x:S.cancel(((1+x)**b-1)/(b*x))
                A=S.Poly(S.cancel((P(X)*Q(Y)-P(Y)*Q(X))/(X-Y)),X,Y)
                assert A.coeff_monomial(1)==F(b+e,2)
                assert A.coeff_monomial(X)==A.coeff_monomial(Y)
                for (i,j),c in A.terms():
                    assert valuation(F(int(c.p),int(c.q)),p)>=-logfloor(i+j+2,p)
                count+=1
        for j in range(1,2001):
            if p>=5:assert F(2*j,3)>logfloor(j+2,p)
            if p==3 and j>=2:assert j>logfloor(j+2,p)
            if p==2:assert j+1>=logfloor(j+2,p)
    return count

def lifting():
    count=0
    for p in [2,3,5,7,11,13]:
        for z in range(2,30):
            if z%p==0:continue
            order=next(j for j in range(1,p) if (pow(z,j,p)-1)%p==0)
            H={}
            for m in range(1,121):
                v=valuation(z**m-1,p)
                assert bool(v)==(m%order==0)
                if v:
                    r=valuation(m,p)
                    assert H.setdefault(r,v)==v
                    h=valuation(z**(m*p)-1,p)
                    assert h>v
                    if (p-1)*v>1: assert h==v+1
                    count+=1
    return count

def exceptional():
    # Powers of 1+sign*pi^l in Q[pi] with pi^e=p by direct binomial reduction.
    def change(p,e,l,m,sign):
        a=[0]*e
        for k in range(1,m+1):
            q,j=divmod(k*l,e)
            a[j]+=comb(m,k)*(sign**k)*(p**q)
        return a
    def val(a,p):
        return min(valuation(x,p)+F(j,len(a)) for j,x in enumerate(a))
    for m in range(1,65):
        c=change(2,3,2,m,1)
        assert val(c,2)==(F(2,3) if m%2 else F(1,3)+valuation(m,2))
        a=change(3,3,1,m,1);b=change(3,3,1,m,-1)
        if valuation(m,3)==1:
            assert val(a,3)==val(b,3)==1 and val([x+y for x,y in zip(a,b)],3)>1
    assert val(change(3,6,1,3,1),3)==F(1,2)
    assert val(change(3,6,1,9,1),3)>=F(3,2)
    for d in range(1,7):
        h=F(d,6)
        if h<=F(1,3):assert h in (F(1,6),F(1,3))
    return 64

def single():
    count=0
    for b in range(1,101):
        for d,e in combinations([x for x in range(1,b+1) if b%x==0],2):
            if e%d: assert b>=6
    for q in range(2,15):
        for b in range(6,18):
            a=q**b
            f=a*2
            n=a+b+f
            D={j-i:(i,n-j) for i,j in combinations([0,a,a+b,n],2)}
            assert all(x+y==n-j for j,(x,y) in D.items())
            assert 2*(q**b-b)>=116 and n*n>16*q
            count+=1
    return count

if __name__=="__main__":
    print("signs and slopes",signs(),"binomial lifts",lifting(),flush=True)
    print("ramified examples",exceptional(),"one nonzero slope",single(),flush=True)
    print("divided differences",poly_checks())
