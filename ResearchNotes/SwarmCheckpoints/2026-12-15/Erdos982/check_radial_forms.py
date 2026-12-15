"""Finite rational controls for radial-forms-20261215.md. Standard library."""
from itertools import combinations,product
from collections import Counter
from math import gcd
from fractions import Fraction as Q
from random import Random
stats=Counter()
rng=Random(982026)

def rank(A):
    A=[list(row) for row in A if any(row)]
    if not A:return 0
    i=0
    for j in range(len(A[0])):
        h=next((k for k in range(i,len(A)) if A[k][j]),None)
        if h is None:continue
        A[h],A[i]=A[i],A[h]
        for k in range(i+1,len(A)):
            if A[k][j]:
                v,w=A[k][j],A[i][j]
                t=gcd(v,w)
                A[k]=[(w//t)*b-(v//t)*a for a,b in zip(A[i],A[k])]
        i+=1
        if i==len(A):break
    return i

def form(p,x,y,a,b):
    # Cosines a/4,b/4. Use twice the symmetric coefficient matrix, up to scale.
    return [[4*(x[i]*x[j]-y[i]*y[j])-a*(p[i]*x[j]+x[i]*p[j])
             +b*(p[i]*y[j]+y[i]*p[j]) for j in range(len(p))] for i in range(len(p))]
def mul(x,y):
    # On the first layer take basis 1,sqrt(2),sqrt(3),sqrt(5),sqrt(7).
    # Products are reduced in a multiquadratic field.
    W=[0]*16
    rad=[1,2,3,5,7]
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            k=0 if not i else 1<<(i-1)
            l=0 if not j else 1<<(j-1)
            W[k^l]+=a*b*(rad[i] if i==j else 1)
    return tuple(W)

def ties():
    X=[]
    for j in range(1,5):
        for a,b in product(range(0,4),range(0,4)):
            if a+b:
                u=[0]*5;u[0]=a;u[j]=b
                if tuple(u) not in X:X.append(tuple(u))
    M={(p,x):mul(p,x) for p in X for x in X}
    rows=[]
    for p in X:
        bins={}
        for x,a in product(X,range(-3,4)):
            key=tuple(2*i-a*j for i,j in zip(M[x,x],M[p,x]))
            bins.setdefault(key,[]).append((x,a))
        for C in bins.values():
            for (x,a),(y,b) in combinations(C,2):
                U=form(p,x,y,a,b)
                k=rank(U);d=rank([p,x,y])
                assert k==0 or (k>=2 and k==d)
                if k:
                    rows.append(U)
                    assert a*a!=b*b
                    assert rank(U+[p,x,y])==k
                elif d>1:
                    assert a*a==b*b
                    if x!=y: assert min(rank([p,[u+t*v for u,v in zip(x,y)]]) for t in [-1,1])==1
                stats['tie rank '+str(k)]+=1
    assert rows
    return rows

def examples():
    # x=sqrt(5), y=(1+sqrt(21))/2. Then x*x-y*y+y=0.
    a,b,c=[1,0,0],[0,1,0],[0,0,1]
    assert rank(form(a,b,c,0,2))==3
    # Squared radius 2 cancels the two terms from y=2, cos=1/2.
    assert rank(form(a,b,[2,0,0],0,2))==2
    # Check the determinant criterion throughout a larger grid.
    for u,v in product(range(-80,81),repeat=2):
        M=form(a,b,c,u,v)
        D=sum((-1)**i*M[0][i]*(M[1][j]*M[2][k]-M[1][k]*M[2][j])
              for i,(j,k) in enumerate([(1,2),(0,2),(0,1)]))
        assert D==4*(u*u-v*v)
        stats['determinants']+=1

def test_sum(parts):
    n=len(parts[0])
    C=[[sum(P[i][j] for P in parts) for j in range(n)] for i in range(n)]
    ranks=[rank(P) for P in parts]
    assert min(ranks)>=2
    d=sum(ranks)-rank([r for P in parts for r in P])
    assert rank(C)>=sum(ranks)-2*d
    if rank(C)<=3:
        assert d>=len(parts)-1
        stats['low rank sums']+=1
    stats['summation maps']+=1

def arbitrary(rows):
    for _ in range(1600):
        parts=[]
        for j in range(rng.randint(2,5)):
            c=rng.choice([-3,-2,-1,1,2,3])
            parts.append([[c*z for z in r] for r in rng.choice(rows)])
        test_sum(parts)
    # Sharp rank losses: successive pair forms telescope to one pair.
    for l in range(2,10):
        parts=[]
        for j in range(l):
            U=[[0]*(l+1) for _ in range(l+1)]
            U[j][j]=1;U[j+1][j+1]=-1
            parts.append(U)
        test_sum(parts)

if __name__=='__main__':
    examples()
    A=ties()
    arbitrary(A)
    print(dict(sorted(stats.items())))
