"""Exact checks for cycle-projections-20261215.md. Standard library."""
from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from random import Random
from math import isqrt
from check_relation_spans import rank,sub,plus
from check_middle import hull
from check_crossing_ties import positive_turn

stats=Counter()

def basis(edges):
    # Edges are labelled by target.  Return a spanning-forest cycle basis
    # (as signed target weights) and number of components.
    F=defaultdict(list);V=set();cycles=[]
    for i,u,v in edges:
        V.update((u,v))
        stack=[(u,{})];seen=set()
        while stack:
            a,w=stack.pop()
            if a in seen:continue
            seen.add(a)
            if a==v:
                cycles.append(dict([(i,1),*w.items()]))
                break
            for b,j in F[a]:
                z=w.copy();z[j]=(-1)**(len(w)+1)
                stack.append((b,z))
        else:
            F[u].append((v,i));F[v].append((u,i))
    return cycles,len(V)-len(edges)+len(cycles)

def two(D,p,q,S):
    return basis([(i,('p',D[p][i]),('q',D[q][i])) for i in S])

def rank_tests(D,P,p,q,t,h):
    n=len(P)
    S=[u for u in range(n) if u not in (p,q)]
    W,c=two(D,p,q,S)
    E1=sum(v==D[p][q] for v in D[p])==1
    E2=sum(v==D[q][p] for v in D[q])==1
    assert len(W)==n-len(set(D[p]))-len(set(D[q]))+E1+E2+c
    # Lifted height zero after translating sphere downward.  P is a
    # regular polygon in formal cyclotomic coordinates.
    X=[sub(P[i],P[S[0]]) for i in S[1:]]
    dim=rank(X);k=len(S)-1-dim
    eps=any(D[p][i]==D[q][i] and
            rank(X+[plus(sub(P[p],P[i]),sub(P[q],P[i]))])>dim for i in S)
    assert h>=len(W)-k+eps
    U=set(D[p])|set(D[q])
    _,ct=basis([(i,D[p][i],D[q][i]) for i in range(n)])
    assert t-h<=len(U)-ct
    stats['ranks']+=1

@lru_cache(None)
def cycl(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d:continue
        b=cycl(d)
        q=[0]*(len(a)-len(b)+1)
        for i in reversed(range(len(q))):
            q[i]=a[i+len(b)-1]
            for j,v in enumerate(b):a[i+j]-=q[i]*v
        assert not any(a)
        a=q
    return a

def regular():
    for n in range(3,22):
        c=cycl(n);t=len(c)-1
        P=[];v=[1]+[0]*(t-1)
        for _ in range(n):
            P.append(v)
            v=[a-b*v[-1] for a,b in zip([0]+v[:-1],c)]
        assert v==P[0] and rank([sub(a,P[0]) for a in P[1:]])==t
        D=[[min(abs(i-j),n-abs(i-j)) for j in range(n)] for i in range(n)]
        for j in range(1,n//2+1):
            # The perpendicular to a chord in Q(zeta_n) has dimension
            # phi(n)/2, since division by the chord gives the - eigenspace.
            rank_tests(D,P,0,j,t,t//2)

def polygon(P,d):
    n=len(P)
    def mul(v,w):return v[0]*w[0]+d*v[1]*w[1]
    def cr(v,w):return v[0]*w[1]-v[1]*w[0]
    D=[[mul(sub(a,b),sub(a,b)) for b in P] for a in P]
    for p,q in product(range(n),repeat=2):
        if p==q:continue
        link=sub(P[q],P[p])
        S=[(q+i)%n for i in range(1,(p-q)%n)]
        if S:
            a,b=sub(P[S[0]],P[q]),sub(P[p],P[S[-1]])
            # Compare cotangents.  sqrt(d) cancels in the denominators.
            def good(x):
                if cr(a,b)>=0:return True
                v,w=sub(P[p],P[x]),sub(P[q],P[x])
                return Q(mul(v,w),abs(cr(v,w)))<=Q(mul(a,b),cr(a,b))
            W,c=two(D,p,q,[x for x in S if good(x)])
            assert not W
            for j,x in enumerate(S):
                if any(D[q][x]==D[q][y] for y in S[:j]) and any(
                         D[p][x]==D[p][z] for z in S[j+1:]):
                    assert not good(x)
                    stats['marked turns']+=1
            stats['arc tests']+=1
        if p<q:
            W,c=two(D,p,q,[i for i in range(n) if i!=p and i!=q])
            for w in W:
                F=[sum(t*row[i] for i,t in w.items()) for row in D]
                H=[cr(link,sub(v,P[p])) for v in P]
                j=next(i for i in range(n) if H[i])
                assert all(f*H[j]==h*F[j] for f,h in zip(F,H))
                stats['signed tests']+=1
    stats['grid polygons']+=1

def signed_four():
    # Reconstruct near-circular incidence grids and bound all heights
    # with outward integer rounding.  The signed distance test uses
    # squared Euclidean norms, independent of orientation of a cycle.
    N=10**32; e=Q(1,10000)
    for a,b in ((2,2),(3,3),(3,4),(4,4)):
        C={}
        for i,j in product(range(a),range(b)):
            r=1+e*i/40;s=1+e*j/5
            x=(e*e+r*r-s*s)/(2*e)
            y2=r*r-x*x
            assert y2>0 and (x-e)**2+y2==s*s
            ylo=isqrt(y2.numerator*N*N//y2.denominator)
            C[i,j]=(x,Q(ylo,N),Q(ylo+1,N))
        P=[(Q(0),Q(0),Q(0)),(e,Q(0),Q(0))]+sorted(C.values(),reverse=True)
        assert all(positive_turn(*T) for T in combinations(P,3))
        def distance(A,B):
            x=(A[0]-B[0])**2
            r=A[1]-B[2];s=A[2]-B[1]
            return x+(0 if r<=0<=s else min(r*r,s*s)),x+max(r*r,s*s)
        for (i,k),(j,l) in product(combinations(range(a),2),combinations(range(b),2)):
            for X in C.values():
                assert distance(X,C[i,j])[1]+distance(X,C[k,l])[1]<(
                        distance(X,C[i,l])[0]+distance(X,C[k,j])[0])
                stats['strict rectangle comparisons']+=1

if __name__=='__main__':
    regular()
    rng=Random(98220);grid=list(product(range(-4,5),repeat=2))
    for i in range(1100):
        P=hull(sorted(rng.sample(grid,rng.randrange(5,37))))
        if len(P)>=3:polygon(P,[1,3][i%2])
    for u in range(2,12):
        for v in range(1,u):
            h=u*u+v*v
            for c in (1,3,h):
                P=[(0,0),(c,0),(2*c,h),(0,h),(-2*u*v,u*u-v*v)]
                assert len(hull(sorted(P)))==5
                polygon(P,1)
    signed_four()
    assert stats['marked turns'] and stats['signed tests']
    print(dict(stats))
