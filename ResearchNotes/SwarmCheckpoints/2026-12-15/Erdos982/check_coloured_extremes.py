"""Independent exact controls for coloured-extremes-20261215.md. Standard Python."""
from fractions import Fraction as Q
from math import isqrt
from itertools import combinations, product
from random import Random
from collections import Counter

rng=Random(9820024)
stats=Counter()

def partitions(n,word=(0,)):
    if len(word)==n:
        if max(word)>0: yield word
        return
    for v in range(max(word)+2):
        yield from partitions(n,word+(v,))

def rank(rows):
    piv={}
    for r in rows:
        while r:
            j=r.bit_length()
            if j in piv: r^=piv[j]
            else:
                piv[j]=r
                break
    return len(piv)

def gf2(n,d):
    # reduced echelon bases for all d-spaces over F_2
    for J in combinations(range(n),d):
        rows=[1<<j for j in J]
        free=[(i,k) for i,j in enumerate(J) for k in range(j+1,n) if k not in J]
        for mask in range(1<<len(free)):
            R=rows[:]
            for a,(i,k) in enumerate(free):
                if mask>>a&1: R[i]^=1<<k
            yield R

def circulation_constraints(L,U):
    # rows in the dual of F_2^n at the different values of each pin
    return [[sum((1<<j) for j,(a,b) in enumerate(zip(lo,hi)) if z==a or z==b)
             for z in set(lo+hi)] for lo,hi in zip(L,U)]

def restrictions(M,R):
    s=len(R)
    constraints=[]
    total=0
    for i,rows in enumerate(M):
        ev=sum((r>>i&1)<<k for k,r in enumerate(R))
        if not ev: continue
        part=[]
        for row in rows:
            w=sum(((r&row).bit_count()%2)<<k for k,r in enumerate(R))
            part.append(sum((((ev>>j)&(w>>k))^((ev>>k)&(w>>j)))%2<<a
                            for a,(j,k) in enumerate(combinations(range(s),2))))
        total+=rank(part)
        constraints+=part
    actual=rank(constraints)
    # Linear rank of all the equations itself satisfies the stronger bound.
    assert total>=actual>=2*s-3,(M,R,actual)
    stats['subspaces']+=1
    stats['tight rank']+=int(actual==2*s-3)

def check(L,U,exhaust=False):
    n=len(L)
    assert all(L[i][j]<U[i][j] for i in range(n) for j in range(n))
    M=circulation_constraints(L,U)
    for d in range(2,n+1):
        if exhaust:
            for R in gf2(n,d): restrictions(M,R)
        else:
            R=[]
            while len(R)<d:
                z=rng.randrange(1,1<<n)
                if rank(R+[z])>len(R): R.append(z)
            restrictions(M,R)
    for col in partitions(n):
        single=[0,0]
        for i in range(n):
            S=[j for j in range(n) if col[j]!=col[i]]
            # Check on the original set of both mirrors, without reducing extrema.
            W=[L[i][j] for j in S]+[U[i][j] for j in S]
            single[0]+=W.count(min(W))==1
            single[1]+=W.count(max(W))==1
        assert max(single)>=1,(L,U,col)
        stats['colourings']+=1
        stats['all nearest tied']+=single[0]==0
        stats['all farthest tied']+=single[1]==0
    stats['tables']+=1

def table(P):
    # x and t/sqrt(3) are rational.
    assert all(x>0 for x,y in P)
    assert all(u<v for (_,u),(_,v) in zip(P,P[1:]))
    assert all((b-a)*(w-v)>(c-b)*(v-u)
               for (a,u),(b,v),(c,w) in zip(P,P[1:],P[2:]))
    return tuple([[(x+s*b)**2+3*(y-v)**2 for b,v in P] for x,y in P] for s in [-1,1])

def triangles():
    # Rotate an equilateral triangle. One angle from the horizontal can approach pi/3.
    for j in range(1,43):
        q=Q(j,300)
        c=(1-3*q*q)/(1+3*q*q)
        s=2*q/(1+3*q*q)
        d=(c+3*s)/2
        t=(c-s)/2
        assert c>d>0 and t>s>0
        assert c*c+3*s*s==d*d+3*t*t==(c-d)**2+3*(s+t)**2==1
        for k in [1,3,11,31]:
            r=c+Q(k,11)
            a,b=r-c,r-d
            # two more vertices arbitrarily near the axis on almost maximal secants
            f=Q(499,500)
            P=[(a*(1-f),-s-f*f*a*s/c),(a,-s),(r,0),(b,t),(b*(1-f),t+f*f*b*t/d)]
            L,U=table(P)
            assert L[1][2]==L[2][3]==L[1][3]==1
            assert all(U[3][z]<U[3][2] for z in [0,1,3,4])
            assert all(U[2][z]<4*r*r for z in [0,1,3,4])
            stats['central triangles']+=1
            if j%7==0: check(L,U)
            # Insert an interior point on the perpendicular bisector of AB.
            x=min(Q(1,20),s/3)
            y=-x*(c-d)/(3*(s+t))
            assert (x+c)**2+3*(y+s)**2==(x+d)**2+3*(y-t)**2>1
            assert -x*t<d*y  # Z, X, B would violate strict concavity
            stats['nonconvex bisector inserts']+=1
            P[0]=(a*(1-f),-s-f*a*s/(3*c))
            P.insert(2,(r+s/10,-s/2))
            L,U=table(P)
            assert L[2][1]!=L[2][4]
            assert U[4][2]>U[4][3]>max(U[4][z] for z in [0,1,4,5])
            stats['convex inserts']+=1
            if j%7==0: check(L,U)

def caps():
    # Exact outward intervals on x via integer square roots, exact heights.
    # An odd equilateral polygon of 2p+1 sides on a monotone convex arm.
    for p in range(2,23):
        B=10**16
        den=p*(p+1)
        step=[isqrt((den*den-j*j)*B*B) for j in range(1,p+1)]
        # horizontal components sqrt(den^2-j^2), rising by j at each step
        assert all(u>v+1 for u,v in zip(step,step[1:]))
        H=[j*(j+1)//2 for j in range(p+1)]
        assert 2*H[-1]==den
        left=[((den*B+sum(step[:j]),den*B+sum(step[:j])+j),H[j])
              for j in range(p+1)]
        P=left+[(x,den-t) for x,t in left[-2::-1]]
        # mirror-arm pairs at equal depth have the same colour except the endpoints
        col=list(range(p+1))+list(range(p-1,0,-1))+[p+1]
        for i,((a,b),h) in enumerate(P):
            scores={}
            for j,((c,d),g) in enumerate(P):
                if col[i]==col[j]: continue
                low=max(0,c-b,a-d)**2+(B*(h-g))**2
                high=max(abs(d-a),abs(c-b))**2+(B*(h-g))**2
                if (i-j)%len(P) in [1,2*p]:
                    assert low<=(den*B)**2<=high
                else: assert low>(den*B)**2
                scores[j]=((a+c)**2+(B*(h-g))**2,(b+d)**2+(B*(h-g))**2)
            if i==p+1:
                assert scores[p][0]>max(hi for j,(lo,hi) in scores.items() if j!=p)
        stats['long nearest cycles']+=1

def main():
    for n in range(4,19):
        for b in [0,1]:
            if (n-b)%2: continue
            # angular indices measured in half-steps about a vertical reflection axis
            S=list(range(1 if not b else 2,n,2))
            L=[[abs(i-j) for j in S] for i in S]
            U=[[min(i+j,2*n-i-j) for j in S] for i in S]
            if len(S)<=8: check(L,U,len(S)<=6)
    for R in range(4,12):
        P=[(R*R-j*j,j) for j in range(1-R,R)]
        for m in range(3,7):
            for _ in range(5):
                check(*table(sorted(rng.sample(P,m),key=lambda p:p[1])))
    # All cross farthest neighbours tied, with three distinct colours.
    check(*table([(1,-Q(1,2)),(Q(3,2),0),(1,Q(1,2))]),True)
    triangles()
    caps()
    assert stats['all farthest tied'] and stats['all nearest tied']
    print(dict(sorted(stats.items())))
if __name__=='__main__': main()
