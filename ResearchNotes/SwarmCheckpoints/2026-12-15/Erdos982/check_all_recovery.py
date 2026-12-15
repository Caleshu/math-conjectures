"""Finite independent controls for all-jacobian and all-recovery. Standard library."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import combinations,permutations,product
from random import Random
from math import factorial, gcd, isqrt
from check_middle import hull
from check_tie_recovery import regular,target,det,norm

stats=Counter()
rng=Random(9820025)

def algebra():
    # Bounds on the two interpolation weights in the Gram estimate.
    for m in range(2,71):
        t=Q(2,m)
        for a in range(21):
            for b in range(21-a):
                i,j,k=Q(a,20),Q(b,20),Q(20-a-b,20)
                y=j+k
                expr=t*((m-1)*i*y+2*j*k)
                assert expr<=(2-t)*y*(1-y)+t*y*y/2<=Q(1,2)
                stats['row inequalities']+=1
    for r in range(1,100):
        assert sum((Q(1) if j<=4 else j-Q(3,2)) for j in range(1,r+1))==max(r,Q(r*(r-2),2))
    lower=lambda x:sum(x**j/factorial(j) for j in range(25))
    assert lower(Q(11))>500*(1+11+Q(121,2))
    assert lower(Q(1600,96))>1000
    assert Q(192,500)+Q(10,40)<1
    for k in range(64,5000):
        assert Q(k,3)+7<=Q(k,2)
        if k>1600:
            assert Q(k,144)-Q(k,192)>2
            assert Q(k,96)>Q(k,192)
        else: assert k*k<=40**2*k
        stats['stage sizes']+=1
    # Rational comparisons with sqrt(2), log(2) and e.
    q=Q(707107,10**6)
    assert 2*q*q>1 and 42/(1-q)<144 and 84/(1-q)**2<980
    log2lo=sum(Q(2,3**(2*j+1)*(2*j+1)) for j in range(5))
    assert 16*2*q/(log2lo**2*lower(Q(2)))<7
    assert 864+7*(980+216*7)<19000
    for L in range(1,81):
        for _ in range(30):
            size=[rng.randrange(1,1<<j) for j in reversed(range(1,L+1))]
            # Simulate delayed independent equations with an arbitrary deficit.
            delayed=0
            N=[]
            for j,a in enumerate(size,1):
                x=min(a+delayed,rng.randrange(432*j+1))
                N.append(a+delayed-x)
                delayed=x
            assert all(sum(N[i:])<=sum(size[i:])+432*i for i in range(L))
            assert sum((i+1)*(a-b) for i,(a,b) in enumerate(zip(N,size)))<=216*L*(L-1)
            stats['prefix degree checks']+=1

def dirkey(x,y):
    assert x or y
    d=gcd(x,y)*(1 if x>0 or (x==0 and y>0) else -1)
    return x//d,y//d

def records(P):
    n=len(P);rows=[];A=[0]*n
    for i,(x,y) in enumerate(P):
        parts=defaultdict(list)
        for u,(a,b) in enumerate(P):
            if i!=u:parts[(x-a)**2+(y-b)**2].append(u)
        A[i]=n-1-len(parts)
        for C in parts.values():
            for j,k in combinations(C,2):
                key={}
                for u,v,w in [(i,k,j),(j,j,i),(k,i,k)]:
                    key[u]=dirkey(P[v][0]-P[w][0],P[v][1]-P[w][1])
                rows.append((Q(2,len(C)),key))
    return A,rows

def spread(n,rows,R):
    occ=[Counter() for _ in range(n)]
    for w,key in rows:
        if all(i in R for i in key):
            for i,d in key.items(): occ[i][d]+=w
    return [sum(f.values())-max(f.values(),default=0) for f in occ]

def arbitrary(P):
    n=len(P)
    A,rows=records(P)
    b=spread(n,rows,set(range(n)))
    # Count for arbitrary pin counts A, without assuming (1).
    for k in range(1,n+1):
        for I in combinations(range(n),k):
            assert sum(A[i]-b[i] for i in I)<=Q(k*(n-k),2)+k
            stats['subsets']+=1
    for _ in range(8):
        R=set(range(n));paid=Q(0)
        for j,u in enumerate(rng.sample(range(n),n),1):
            b0=spread(n,rows,R)[u]
            paid+=A[u]-b0-2-Q(n-j,2)
            assert paid<=0
            R.remove(u)
            stats['deletion prefixes']+=1
    stats['exact polygons']+=1

def distorted(n):
    # n even regular points at odd residues of the 2n-grid. Insert axial u,v.
    # u=(1,0), v=(1-2cos(pi/(2n)),0). A pair at the far end ties with v at u.
    p,Z=regular(4*n)
    u,v=n,n+1
    P=[Z[2+4*j] for j in range(n)]+[(1,0),((1-2*Z[1][0])%p,0)]
    assert len(set(P))==n+2
    def dist(a,b):
        return norm(tuple(x-y for x,y in zip(P[a],P[b])))%p
    parts=defaultdict(list)
    for j in range(n+2):
        if j!=u: parts[dist(u,j)].append(j)
    assert len(parts)==n//2 and sorted(map(len,parts.values()))==[2]*(n//2-1)+[3]
    assert set(parts[dist(u,v)])=={n//2-1,n//2,v}
    assert Q(4,3)<Q(n,12)
    # On a selected subsystem there are no target constraints at u.
    # Once u is peeled the ordinary regular triples still support all n columns.
    for i in range(n):
        assert all(dist(i,(i+j)%n)==dist(i,(i-j)%n) for j in range(1,n//2))
        pins=[j for j in range(n) if i!=j and (j-i)%n!=n//2]
        # Distinct target directions at i, as the points lie on a nonsingular conic.
        assert len(pins)-1>=Q(n,12)
    # Reconstruct on increasing sets of retained pins. The test uses finite
    # reductions of exact trigonometric equalities, not additional real ties.
    known={}
    for i in range(n):
        if rng.random()<0.24: known[i]=P[i]
    for r in [1,2]:
        new={}
        for i in range(n):
            if i in known: continue
            pairs=[]
            for j in known:
                k=(2*j-i)%n
                if k in known and j!=k: pairs.append((known[j],known[k]))
                if len(pairs)==3:break
            if len(pairs)==3:
                new[i]=target(pairs,p)
                assert new[i]==P[i]
        stats['round '+str(r)]+=len(new)
        known.update(new)
    assert len(known)==n
    # Two nonparallel bases at u recover u from the fixed v and the regular points.
    eq=[(0,n-1),(n//2-1,v)]
    assert all(dist(u,a)==dist(u,b) for a,b in eq)
    L=[[P[a][j]-P[b][j] for j in [0,1]] for a,b in eq]
    assert det(L)%p!=0
    stats['axial insertions']+=1

def costs():
    # Explicit probability vectors for weighted lines and all interval splits.
    for size in range(2,7):
        for g in product(range(1,6), repeat=size):
            total=sum(g);peak=max(g);b=total-peak
            if 2*peak<=total:prob=[Q(2*x,total) for x in g]
            else:prob=[Q(1) if x==peak else Q(x,b) for x in g]
            cost=sum(z*z/x for z,x in zip(prob,g))
            assert sum(prob)==2 and max(prob)<=1
            assert cost<=min(Q(4,total)+Q(1,b),Q(4,b))
            stats['direction weights']+=1
            # Use b as the off-line threshold in the matching step.
            i=next((j for j,x in enumerate(g) if 2*x>=b),None)
            if i is None:
                j=next(k for k in range(1,size+1) if 2*sum(g[:k])>=b)
                p=sum(g[:j])
            else:p=g[i]
            assert 2*min(p,total-p)>=b

def main():
    algebra()
    costs()
    for _ in range(115):
        Q0=sorted(set((rng.randrange(-11,12),rng.randrange(-11,12)) for _ in range(24)))
        P=hull(Q0)
        if 3<=len(P)<=10: arbitrary(P)
    arbitrary([(2,0),(1,1),(0,2),(-1,1),(-2,0),(-1,-1),(0,-2),(1,-1)][::2])
    arbitrary([(3,1),(1,3),(-1,3),(-3,1),(-3,-1),(-1,-3),(1,-3),(3,-1)])
    for n in [100,114,128,136,158,184,222,252]:
        distorted(n)
    assert stats['round 2']>0
    print(dict(sorted(stats.items())))
if __name__=='__main__':main()
