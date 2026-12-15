"""Exact calculations for three-forms-20261215.md, no external packages."""
from itertools import combinations,product
from collections import defaultdict
from math import gcd
from random import Random
from check_relation_spans import rank,sub,plus

def det3(M):
    a,b,c=M
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
def cross(x,y):
    return tuple(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3))

B=[(1,0,0),(0,1,0),(0,0,1)]
zero=(0,0,0)
rng=Random(9823)
def gcd3(x):return gcd(*[abs(a) for a in x])

def cubic(A,B0):
    # f(X) = X^3 - A X - B0.  J is the trace form.
    assert 4*A**3-27*B0**2>0 and B0
    assert all(t**3!=A*t+B0 for t in range(-abs(B0),abs(B0)+1))
    def mul(x,y):
        a,b,c=x;d,e,f=y
        h=b*f+c*e;k=c*f
        return a*d+B0*h,a*e+b*d+A*h+B0*k,a*f+c*d+b*e+A*k
    def J(x):return 3*x[0]+2*A*x[2]
    def H(x):return -J(mul(x,B[1]))
    def val(x):return H(x),J(x)
    def n(x):return val(mul(x,x))
    j=[[J(mul(x,y)) for x in B] for y in B]
    h=[[H(mul(x,y)) for x in B] for y in B]
    assert det3(j)==4*A**3-27*B0**2
    for t in range(-5,6):
        assert det3([[a+t*b for a,b in zip(x,y)] for x,y in zip(h,j)])==det3(j)*(t**3-A*t-B0)
    c=cross(j[0],h[0])
    assert c!=zero and val(c)==(0,0)
    grid=[x for x in product(range(-4,5),repeat=3) if x>zero]
    pairs=eq=orth=tied=0
    groups=defaultdict(list)
    for x in grid:
        groups[n(x)].append(x)
        v=cross([J(mul(x,k)) for k in B],[H(mul(x,k)) for k in B])
        v=tuple(y//gcd3(v) for y in v)
        assert cross(mul(x,v),c)==zero and val(mul(x,v))==(0,0)
        # A doubled base with endpoints +/-x and pins r*v,s*v.
        r,s=rng.choice(((1,-1),(2,-1),(3,-2)))
        P=[x,sub(zero,x),tuple(r*z for z in v),tuple(s*z for z in v)]
        ties=[]
        for p in range(4):
            for u,w in combinations([i for i in range(4) if i!=p],2):
                if n(sub(P[u],P[p]))==n(sub(P[w],P[p])):ties.append((p,u,w))
        expected=[(2,0,1),(3,0,1)]
        if r+s==0:expected=[(0,2,3),(1,2,3)]+expected
        assert ties==expected
        tied+=len(ties)
        for y in rng.sample(grid,8):
            if cross(x,y)==zero:continue
            assert rank([n(x),val(mul(x,y)),n(y)])==2
            assert (n(x)==n(y))==(cross(mul(sub(x,y),plus(x,y)),c)==zero)
            pairs+=1
        orth+=1
    if A==3:assert max(map(len,groups.values()))>=3
    for L in groups.values():
        for u,v in combinations(L,2):
            assert cross(u,v)!=zero
            eq+=1
        for u,v,w in combinations(L,3):
            assert det3([u,v,w])!=0
    print('cubic',A,B0,pairs,'planes,',eq,'equal pairs,',orth,'kites,',tied,'ties')
    return eq

def quadratic():
    controls=0
    for D in [2,3,5,6,7,10,11,13]:
        for a,b in product(range(-4,5),repeat=2):
            if a==b==0:continue
            assert b*b*D-a*a==-(a*a-b*b*D)!=0
            def mult(p,q):
                u,v=p;c,d=q
                return u*c+D*v*d,u*d+v*c
            for x,y in product(range(-3,4),repeat=2):
                z=(x,y)
                assert mult((a,b),mult(z,z))[1]==b*(x*x+D*y*y)+2*a*x*y
                controls+=1
    print('quadratic',controls,'controls')

if __name__=='__main__':
    assert sum(cubic(a,b) for a,b in [(3,1),(4,-1),(5,1),(7,2),(9,-1)])>0
    quadratic()
