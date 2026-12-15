"""Exact checks for angular-odd-fibres-20261215.md, Sections 2 and 3.
All computations are finite combinatorics or rational arithmetic.
Run with python3 -B check_odd_shapes.py.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm, gcd
def canonical(N,K):
    return min(tuple(sorted((sign*(q-p))%N for q in K)) for p in K for sign in (1,-1))
def five():
    for N in range(5,17):
        for s in combinations(range(1,N),4):
            K=(0,*s)
            if gcd(*K,N)>1 or canonical(N,K)!=K:continue
            if all(any(q!=p and 2*(p-q)%N and (2*p-q)%N in K for q in K) for p in K):yield N,K
def small_shapes():
    # One representative for each possible displacement up to rotation and reflection.
    yield from five()
    for k in range(7,17,2):
        for d,v in ((0,1),(1,0),(0,2),(1,1),(2,0)):
            N=k+d-v
            if N>=15:continue
            for u in ([0] if d+v==1 else range(0 if d==1 else 1,N//2+1)):
                J=set(range(0,2*N,2))
                if d>=1:J.remove(0)
                if d==2:J.remove(2*u)
                if v>=1:J.add(2*u+1)
                if v==2:J.add(1)
                assert len(J)==k
                yield 2*N,tuple(sorted(J))

def parameters():
    counts=[0,0]
    for k in range(7,41,2):
        for u in range((k+1)//2,k+1):
            v=k-u
            if v==1 or (v==0 and k in (7,9)):continue
            for r in range((k+1)//2,k+1):
                # Bound for the size of F-F.
                limit=(u*u+v*v-(k+2 if r<k else 4))//(k-4)
                if r>limit or (v==0 and r<u):continue
                counts[0]+=1
                assert 2*limit<3*r or (v>0 and 2*limit<5*((u+1)//2) and r<u)
                for N in range(max(r,u),(limit if 2*limit<3*r else 2*(limit-max((u+1)//2,r-v)))+1):
                    if N%2 and r<u:continue
                    if N%2==0 and (not v or r<(u+1)//2+(v+1)//2):continue
                    d,e=N-u,min(v,N-v)
                    if r*(d+e-2)+(k-r)>d*d+e*e:continue
                    counts[1]+=1
                    if (k,u,N)==(9,6,6):
                        # The three odd rays cannot have pairs at each even axis.
                        for C in combinations(range(1,12,2),3):
                            assert any(not any(q!=t and (q+t-2*p)%12==0 for q,t in combinations(C,2)) for p in (0,2,4))
                        continue
                    assert d+e<=2,(k,u,r,N)
    print("Parameter checks",counts)
def orbit(x):
    S=set()
    while x not in S:
        S.update([x,-x%1])
        x=2*x%1
    return frozenset(S)
orbs=set()
for j in range(1,8):
    for n in (2**j-1,2**j+1):
        for i in range(1,n):orbs.add(orbit(Q(i,n)))
orbs=sorted(orbs,key=lambda a:(len(a),min(a)))
def supports(maxsize,start=0,used=frozenset([Q(0)])):
    if len(used)>=7:yield used
    for i in range(start,len(orbs)):
        if len(used)+len(orbs[i])>maxsize:break
        yield from supports(maxsize,i+1,used|orbs[i])
def check(A,N,k):
    for p in A:
        if sum((2*p-x)%N in A for x in A)<k-2:return False
    return True

def odd_supports():
    counts={7:[0,0],9:[0,0]}
    for D in supports(15):
        N=lcm(*[x.denominator for x in D])
        F=set(int(x*N) for x in D)
        for k in (7,9):
            for S in combinations(F-{0},k-1):
                A={0,*S}
                counts[k][0]+=1
                if not check(A,N,k):continue
                if {(x-y)%N for x in A for y in A}!=F:continue
                assert N in (k,k+2)
                counts[k][1]+=1
    print("Odd supports",counts)

if __name__=="__main__":
    parameters()
    odd_supports()
    assert len(list(five()))==17
    print("Small representative sets",len(list(small_shapes())))
