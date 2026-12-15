"""Independent arithmetic and incidence controls for uniform-20261215.md.

Uses only the standard library and check_middle.hull. No floating point,
optimiser, or SAT solver is needed. These checks are not a proof by search.
"""
from itertools import product, combinations
from collections import Counter
from random import Random
from check_middle import hull


def local_constants():
    # D=40 after scaling, e=1. Each difference below is affine in h and
    # the five rounding errors on h>=D times a box. Its minimum is at
    # h=D and a vertex of that box if the h slope is nonnegative.
    tests=0
    for l,r,j,i,k in product((0,1),(0,1),(-1,1),(-1,1),(-1,1)):
        def margins(h):
            D=40
            L=h+D-l
            R=h+D+r
            q=D//2+j
            u=3*h//2+5*D//8+i
            v=h//2+5*D//8+k
            strict=[q, L-(h+2), L-(q+h+2), u-R, 2*h+q-u, v-q, L-v,
                    2*h+q-u-(u-L)-4, (u-R)-(2*h-u)-4,
                    L-v-(v-q)-4, v-(R-v)-4]
            weak=[h-3-(u-L), h-3-(R-v)]
            return strict,weak
        s1,w1=margins(40)
        s2,w2=margins(42)
        assert min(s1)>0 and min(w1)>=0
        assert all(y>=x for x,y in zip(s1+w1,s2+w2))
        tests+=len(s1)+len(w1)
    # D>=500/3 and 1+4D/500<=D/40 follow after clearing denominators.
    assert 500-3*40>0 and 1*3*40+4*40<=500
    assert (6+5)*40<500
    assert 4*2*(2*500+1)==8008
    return tests


def rank_enumeration():
    # In a retained row let l be the raw step to the first maximum,
    # z<=e the number of deleted steps on this walk. If an early target
    # has step s, at most all r ranks minus those still to come can occur
    # through that target. This deliberately forgets all geometric facts
    # other than strict records and the lower bound on l.
    # e can be rounded down in (3) because all its left sides are integers.
    checks=0
    for n in range(6,87):
        r=n//2-1
        for e in range(1,n//6+1):
            for l in range(n-r-2*e,min(n-1,r+e)+1):
                for z in range(0,e+1):
                    if l-z>r:continue
                    for s in range(1,n//2-3*e+1):
                        assert s<l
                        # At most z deleted positions remain after s.
                        hi=r-max(1,l-s-z)
                        assert hi<=s+3*e
                        # Strict comparison for the smallest allowable
                        # opposite step unless beyond that walk.
                        assert s+4*e+1-e>hi
                        checks+=1
    return checks


def sub(a,b):
    return (a[0]-b[0],a[1]-b[1])


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def geometry(points,stats):
    n=len(points)
    P=points*2
    d=[[dot(sub(a,b),sub(a,b)) for b in P] for a in P]
    F=[{k for k in range(i+1,i+n) if d[i][k]==max(d[i][:n])}
       for i in range(n)]
    A={k%n for f in F for k in f}
    if len(A)>=3:
        for i in sorted(A):
            order=[j for j in range(i+1,i+n) if j%n in A]
            l,H=min(F[i]),max(F[i])
            assert all(j in F[i] for j in order if l<=j<=H)
            for j in order:
                if j<=l:assert d[i][j]>max(d[i][i:j])
                if j>=H:assert d[i][j]>max(d[i][j+1:i+n+1])
            stats['active rows']+=1
    # Test the signed vector certificate on *all* tuples, not just
    # gaps with active endpoints. Q only needs to beat y against L.
    for L in range(n):
        for R in range(L+1,L+n-3):
            v=sub(P[R],P[L])
            for t in range(R+1,L+n-2):
                a=sub(P[t],P[R])
                for Q in range(t+2,L+n):
                    for y in range(L+1,R+1):
                        if d[Q][L]<d[Q][y]:continue
                        for x in range(L,y):
                            if d[t][x]>d[t][y]:continue
                            for q in range(t+1,Q):
                                b=sub(P[q],P[L])
                                # a=A*b-C*v, checked without division.
                                den=det(v,b)
                                numA=det(v,a)
                                numC=det(b,a)
                                assert min(den,numA,numC)>0
                                assert all(den*a[k]==numA*b[k]-numC*v[k]
                                           for k in (0,1))
                                stats['angular certificates']+=1
                                stats['strictly internal pairs']+=int(L<x<y<R)
                                stats['distance ties']+=int(d[t][x]==d[t][y])
                                stats['vertex Q farthest witness']+=int(
                                    d[Q][L]==max(d[Q][:n]))


if __name__=='__main__':
    print('affine inequalities checked at box vertices and along ray',
          local_constants())
    print('abstract rank configurations checked',rank_enumeration())
    stats=Counter()
    grid=list(product(range(4),repeat=2))
    for n in range(3,9):
        for points in combinations(grid,n):
            H=hull(points)
            if len(H)==n:
                geometry(H,stats)
                stats['grid polygons']+=1
    rng=Random(982)
    for j in range(160):
        H=hull(sorted({(rng.randrange(100000),rng.randrange(100000))
                       for _ in range(45)}))
        # Add an exact shear or stretch to half the examples.
        if j%2:H=[(5*x+2*y,y) for x,y in H]
        geometry(H,stats)
        stats['random polygons']+=1
    # Deterministic exact coincidences. At t=(0,0) the interior pair
    # (-40,-80),(40,-80) is tied, and Q=(-9,-4) sees (-80,-60)
    # and (40,-80) at the same squared distance.
    for extra in ([],[(60,-70)]):
        for j in range(1,4):
            H=[(-80,-60),(-40,-80),(40,-80)]+extra+[
               (0,0),(-j,0),(-9,-4)]
            if len(hull(sorted(H)))==len(H):
                geometry(H,stats)
                stats['constructed tie polygons']+=1
    for name,c in sorted(stats.items()):print(name,c)
    assert stats['strictly internal pairs'] and stats['distance ties']
