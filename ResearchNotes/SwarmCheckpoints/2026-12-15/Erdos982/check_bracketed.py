"""Checks for bracketed-20261215.md on strictly convex integer sets."""
from itertools import combinations
from collections import Counter
import random
from check_crossing_ties import splits
def det(a,b,c):return (a[0]-c[0])*(b[1]-c[1])-(a[1]-c[1])*(b[0]-c[0])
def hull(X):
    def path(V):
        W=[]
        for p in V:
            while len(W)>=2 and det(W[-2],W[-1],p)<=0:W.pop()
            W.append(p)
        return W[:-1]
    Y=sorted(set(X))
    return tuple(path(Y)+path(Y[::-1]))
def components(X,d,p,q):
    left=set(X)
    c=0
    while left:
        todo=[left.pop()];c+=1
        while todo:
            i=todo.pop()
            for j in list(left):
                if d[p][i]==d[p][j] or d[q][i]==d[q][j]:
                    left.remove(j);todo.append(j)
    return c
stats=Counter()
def check(P):
    n=len(P)
    if n<3:return
    X=list(range(n))
    assert all(det(*s)>0 for s in combinations(P,3))
    d=[[sum((x-y)**2 for x,y in zip(a,b)) for b in P] for a in P]
    B={i for i in X if all(d[p][i]<max(d[p]) for p in X)}
    E=n*(n-1)//2
    quota=0
    L=S=T=extras=loss=bonus=leaves=0
    for x in X:
        seq=X[x+1:]+X[:x]
        U={y for y in seq if any(d[y][z]>d[x][y]+d[x][z] for z in seq)}
        if x in B:quota+=len(U)
        used=set()
        profiles=[]
        for i,p in enumerate(seq):
            row=X[p+1:]+X[:p]
            v=d[p][x]
            A={y for y in seq if d[p][y]==v}
            Y,Z=set(seq[:i])&A,set(seq[i+1:])&A
            profiles.append((len(Y),len(Z)))
            leaves+=not Y
            j=row.index(x)
            if any(d[p][y]>=v for y in row[:j]) and any(d[p][y]>=v for y in row[j+1:]):
                assert A<=U-used and (x in B or v==max(d[p]))
                used|=A
                stats['bracketed pairs']+=len(A)==1
        for i,q in enumerate(seq):
            assert sum(a for a,b in profiles[:i])+sum(b for a,b in profiles[i+1:])<=sum(v>d[q][x] for v in d[q])
        row=tuple(d[x][j] for j in seq)
        tally=Counter(row)
        T+=len(tally)
        loss+=splits(row)-len(tally)
        for v,k in tally.items():
            if v==max(row):continue
            if k==1:S+=1;continue
            i=row.index(v);j=n-2-row[::-1].index(v)
            a=int(any(w>=v for w in row[:i]))+int(any(w>=v for w in row[j+1:]))
            L+=k-2
            extras+=(k-2)*(k-3+a)
        q=seq[0]
        c=components(seq[1:],d,x,q)
        e=int(splits(row[1:])==splits(row)-1)
        qr=tuple(d[q][j] for j in seq[1:]+[x])
        f=int(splits(qr[:-1])==splits(qr)-1)
        bonus+=c-1+e+f
    assert leaves==T and L+loss+extras<=quota
    assert 6*(E-T)+2*(S+len(B)+extras)+bonus<=2*quota
    stats['sets']+=1
    stats['crossing refinements']+=loss
    stats['nonmaximum middles']+=L
if __name__=='__main__':
    rng=random.Random(982)
    # All subsets of two asymmetric lattice polygons, then small random hulls.
    for P in [[(0,0),(1,-1),(4,-2),(7,-1),(8,0),(7,3),(6,4),(3,5),(0,4),(-1,2)],
              [(2,0),(4,1),(5,3),(4,5),(3,6),(0,5),(-1,4),(-1,1)]]:
        H=hull(P)
        for k in range(3,len(H)+1):
            for Q in combinations(H,k):check(Q)
    for _ in range(1600):
        check(hull([(rng.randrange(10),rng.randrange(10)) for j in range(20)]))
    from fractions import Fraction as Q
    from math import lcm
    for mask in range(256):
        pts=[(Q(0),Q(0))]
        for j in range(8):
            s=Q(j+1,5)
            r=Q(1000+(mask>>j&1),1000)
            pts.append((r*(1-s*s)/(1+s*s),r*2*s/(1+s*s)))
        m=lcm(*(v.denominator for p in pts for v in p))
        H=hull([(int(x*m),int(y*m)) for x,y in pts])
        assert len(H)==9
        check(H)
    print(stats)
