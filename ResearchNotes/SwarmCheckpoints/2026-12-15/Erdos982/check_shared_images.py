"""Cyclic order and arithmetic controls for shared-images-20261215.md."""
from itertools import permutations,product,combinations
from fractions import Fraction as F
from collections import Counter,defaultdict

def sign(a,b,c):
    d=(b-a)*(c-b)*(c-a)
    return (d>0)-(d<0)

def first(p,q,x,y,z,X,Y,Z):
    # Necessary orientation relations for two common inputs, derived
    # directly by applying similarities with multipliers u and 1-u.
    if not all(sign(*t)>0 for t in ((p,x,y),(q,x,z),(p,X,Y),(q,X,Z))):return False
    if sign(p,x,X)!=sign(p,y,Y) or sign(q,x,X)!=sign(q,z,Z):return False
    if sign(x,p,q)!=sign(x,y,z) or sign(X,p,q)!=sign(X,Y,Z):return False
    # z -> y and Z -> Y are the two parallel directed copies.
    if sign(y,z,Y)!=sign(y,z,Z) or sign(Y,Z,y)!=-sign(y,z,Y):return False
    return True

def orders(blocks):
    # Each block is an allowed coincidence.  Fix the first block at 0.
    for vals in permutations(range(1,len(blocks))):
        t={i:3*j for block,j in zip(blocks,(0,)+vals) for i in block}
        yield [t[k] for k in range(len(t))]

def partitions(L,allows):
    if not L:
        yield []
        return
    i=L[0]
    for rest in partitions(L[1:],allows):
        yield [[i]]+rest
    for j in L[1:]:
        if (i,j) in allows:
            for rest in partitions([k for k in L[1:] if k!=j],allows):
                yield [[i,j]]+rest

def completions(p,q,y,z,Y,Z):
    # A common input is allowed to coincide with an output at
    # the other input. Every gap can accommodate both possible orders.
    V=sorted({t+j for t in (p,q,y,z,Y,Z) for j in range(3)})
    for x,X in permutations(V,2):
        if first(p,q,x,y,z,X,Y,Z):
            yield x,X

def opposite():
    possible=0
    for blocks in partitions(list(range(6)),{(0,3),(0,5),(1,2),(1,4)}):
        for p,q,y,z,Y,Z in orders(blocks):
            for x,X in completions(p,q,y,z,Y,Z):
                possible+=1
                assert sign(p,q,x)*sign(p,q,X)==-1
    assert possible
    print(possible,'admissible completions, all on opposite arcs')

def grid():
    # 0,1,2,3 are p,r,q,s. 4,5,6,7 are y,Y,z,Z.
    # Inverse incidence precludes y,Y=p,r and z,Z=q,s.
    allowed=set(product([0,1],[6,7]))|set(product([2,3],[4,5]))
    count=0
    for blocks in partitions(list(range(8)),allowed):
        for p,r,q,s,y,Y,z,Z in orders(blocks):
            if sign(p,q,r)!=sign(p,q,s) or sign(r,s,p)!=-sign(p,q,r):continue
            if sign(y,z,Y)!=sign(y,z,Z) or sign(Y,Z,y)!=-sign(y,z,Y):continue
            if sign(p,r,y)*sign(p,r,Y)!=-1 or sign(q,s,z)*sign(q,s,Z)!=-1:continue
            count+=1
            # Independent insertions are a relaxation.
            assert not (any(completions(p,q,y,z,Y,Z)) and any(completions(r,s,y,z,Y,Z)))
    print(count,'orders after inverse conditions, no simultaneous completion')
    assert count>0

def numeric():
    f=lambda t:t**3-t*t-2*t+1
    assert f(-2)<0<f(-1) and f(0)>0>f(1) and f(F(9,5))<0<f(2)
    # The derivative of 2r^2-3r-1 is positive here.
    assert 2*F(9,5)**2-3*F(9,5)-1>0
    count=0
    for i in range(180,201):
        r=F(i,100)
        if f(r)<=0:continue
        for j in range(17):
            d=r-1+(2-r)*j/16
            for k in range(17):
                a=(1-d)*k/16;b=a+d
                assert (1-a)/r**2+b/r<=d/r**2+1/r<d
                assert 1-d+1/r<d
                count+=1
    print(count,'exact diameter calculations')

def examples():
    # Rational multipliers and integer point sets, complex notation
    # only for convenience. Use pairs of integers for all operations.
    cases=[(12,6,9,-6,0,1,1),(16,-6,8,11,3,4,5),(2,18,16,-9,4,3,5)]
    for a,b,c,d,v,w,t in cases:
        P=[(0,0),(20*t,0)]
        for x,y in ((a,b),(c,d)):
            P.extend([(x*t,y*t),(x*v-y*w,y*v+x*w),
                    (x*v-y*w+20*(t-v),y*v+x*w-20*w)])
        def cross(A,B,C):
            return (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
        def side(L):
            out=[]
            for z in L:
                while len(out)>1 and cross(out[-2],out[-1],z)<=0:out.pop()
                out.append(z)
            return out[:-1]
        H=side(sorted(P))+side(sorted(P,reverse=True))
        assert len(H)==8 and all(cross(*T)>0 for T in combinations(H,3))
        A=defaultdict(set)
        for j,(x,y) in enumerate(P):
            for k,(a,b) in enumerate(P):
                if j==k:continue
                u=t*x+v*(a-x)-w*(b-y);s=t*y+v*(b-y)+w*(a-x)
                if u%t==s%t==0 and (u//t,s//t) in P:A[j].add(k)
        assert A[0]&A[1]=={2,5}
        classes=Counter();sat=Counter()
        for j,k in combinations(range(8),2):
            common=A[j]&A[k]
            assert len(common)<=2
            diff=P[k][0]-P[j][0],P[k][1]-P[j][1]
            vec=max(diff,tuple(-v for v in diff))
            classes[vec]+=1
            if len(common)==2:
                sat[vec]+=1
                a,b=common
                assert cross(P[j],P[k],P[a])*cross(P[j],P[k],P[b])<0
        assert max(sat.values())==1 and max(classes.values())==2
        assert sum(sat.values())<=sum(v==2 for v in classes.values())
    print(len(cases),'strictly convex octagons attaining overlap two')

if __name__=='__main__':
    opposite()
    grid()
    numeric()
    examples()
