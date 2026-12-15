"""Check the longer-chord inequalities in both directions on exact tables."""
from collections import defaultdict,Counter
from fractions import Fraction
from itertools import combinations
import sys
import check_top_two
from check_middle import hull
stats=Counter()

def actual(D):
    n=len(D)
    lens=sorted({v for row in D for v in row if v},reverse=True)
    rank={d:i for i,d in enumerate(lens,1)}
    E=Counter(); V=defaultdict(set); H=Counter()
    images=defaultdict(list)
    for i in range(n):
        for j in range(n):
            if i==j:continue
            r=D[i][j]
            k=rank[r]
            V[k].add(i)
            if i>j:continue
            E[k]+=1
            O=lambda a,b: [h%n for h in range(a+1,a+(b-a)%n)]
            A=[q for q in O(i,j) if D[j][q]==r]
            B=[y for y in O(j,i) if D[i][y]==r]
            if A and B:
                assert len(A)+len(B)<=k
                for q in A:assert all(D[q][x]<D[q][y] for x,y in zip(B,B[1:]))
                for y in B:assert all(D[q][y]<D[t][y] for q,t in zip(A,A[1:]))
            for q in A:
                for y in B:
                    assert D[q][y]>r
                    stats["preimages"]+=1
                    H[k]+=1
                    if q<y:
                        images[q,y].append((j,i,k))
                    else:
                        images[y,q].append((i,j,k))
    L=len(lens)
    for k in E:
        assert E[k]-len(V[k])<=H[k]
        assert H[k]<=sum(1 for i,j in combinations(V[k],2) if D[i][j]>lens[k-1])
    for q,y in images:
        M=sorted(images[q,y],key=lambda e:(e[0]-q)%n)
        stats["images"]+=1
        stats["max fibre"]=max(stats["max fibre"],len(M))
        for (x,p,k),(z,s,h) in combinations(M,2):
            assert (x-q)%n<(z-q)%n<(y-q)%n<(p-q)%n<(s-q)%n
            assert k>=h+2
            assert D[x][p]<D[x][s]<D[z][s]
            assert D[x][p]<D[z][p]<D[z][s]
            stats["cross comparisons"]+=2
    # RHS counts one copy of each earlier E when the cutoff first
    # passes it, then adds another at every other step.
    cumul=r0=r1=0
    for k in range(1,L+1):
        cumul+=H[k]; r1,r0=r0+E[k-1],r1
        # The preceding recurrence is the increment of the RHS.
        if k==1:bound=0
        bound+=r1
        assert cumul<=bound
    stats["directions"]+=1

def test(D):
    actual(D)
    actual([list(reversed(row))for row in reversed(D)])

def common(k):
    T=[Fraction(i,k+1)for i in range(k,0,-1)]
    X=[((3+t*t)/(3+3*t*t),-2*t/(3+3*t*t))for t in T]
    P=[(0,0)]+X+[(1,0)]+[(1-a,-b)for a,b in X]
    assert hull(sorted(P))==P
    D=[[(a-c)**2+(b-d)**2 for c,d in P]for a,b in P]
    for i in range(1,k+1):
        m=i+k+1
        assert D[i][m]==D[0][i]==D[m][k+1]
        assert D[i].count(D[i][m])==D[m].count(D[m][i])==2
    test(D)

if __name__=="__main__":
    check_top_two.run=test
    from contextlib import redirect_stdout
    from io import StringIO
    with redirect_stdout(StringIO()):
        check_top_two.geometry()
    for k in list(range(2,12))+[25]+[int(a)for a in sys.argv[1:]]:
        common(k)
    print("checked",dict(stats))
