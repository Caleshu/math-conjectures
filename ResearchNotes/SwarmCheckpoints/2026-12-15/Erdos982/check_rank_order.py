"""Exact controls for rank-order-20261215.md.
Run python3 -B check_rank_order.py in the draft directory.
"""
from itertools import combinations,product
from collections import Counter
from check_middle import hull
from check_rank_cycles import intervals,pack
from random import Random

def step(n,i,j):
    return min((i-j)%n,(j-i)%n)

def test(D,stats):
    n=len(D)
    m=range(n)
    eta=[max(0,2*(len(set(row))-1)-n+1) for row in D]
    rank=[{v:k for k,v in enumerate(sorted(set(row)))} for row in D]
    inds=[]
    H=Hs=0
    for x in m:
        J={}
        originals,t=intervals(D,x)
        H+=t
        for j in range(1,n):
            y=(x+j)%n
            F=lambda i:D[(x+i)%n][y]>=D[(x+i)%n][x]
            a=max(i for i in range(j) if F(i))
            b=min(i for i in range(j+1,n+1) if F(i))
            l,r=originals[y]
            assert l[0]==a and r[0]+int(r[1]>0)==b
            J[y]=a,b
        ops={u:{y for y,(a,b) in J.items() if u<a or u>b} for u in range(1,n)}
        hs=min(map(len,ops.values()))
        assert hs<=t
        P=[0]+[sum(D[(x+i)%n][(x+j)%n]>=D[(x+i)%n][x] for j in range(1,i)) for i in range(1,n)]
        Q=[0]+[sum(D[(x+i)%n][(x+j)%n]>=D[(x+i)%n][x] for j in range(i+1,n)) for i in range(1,n)]+[0]
        f=max(min(P[i],Q[i+1]) for i in range(1,n-1))
        assert min(P[i-1]+Q[i+1] for i in range(1,n))==hs
        assert f<=hs<=2*f
        if n<=10:
            E=[(i,j) for i,j in combinations(J,2)
               if J[i][1]<J[j][0] or J[j][1]<J[i][0]]
            assert pack(E)==hs
        inds.append([((x+j)%n,S) for j,S in ops.items() if len(S)==hs])
        Hs+=hs
    T=sum(len(r)-1 for r in rank)
    assert n*(n-1)-2*T<=Hs<=H
    stats["positive discrete H"]+=(Hs>0)
    stats["strict improvement over H"]+=(Hs<H)
    stats["sums H"]+=H
    stats["sums discrete H"]+=Hs
    for offset in (0,-1):
        Targ=[q[offset][0] for q in inds]
        S=[q[offset][1] for q in inds]
        c=[len(S[x])+sum(x in a for a in S) for x in m]
        assert sum(c)==2*Hs
        used=set()
        a=[]
        for p in m:
            omitted=set()
            L,R=set(),set()
            for j in range(1,n):
                x=(p+j)%n
                if Targ[x]==p:
                    omitted.add(x)
                    continue
                left=((Targ[x]-x)%n<(p-x)%n)
                for k in (range(1,j) if left else range(j+1,n)):
                    y=(p+k)%n
                    if D[p][y]>=D[p][x]:assert y in S[x]
                    if D[p][y]==D[p][x]:
                        assert (x,y) not in used
                        used.add((x,y))
                        omitted.add(x)
                if x not in omitted:
                    part=L if left else R
                    assert D[p][x] not in part
                    part.add(D[p][x])
            k=len(omitted)
            a.append(k)
            assert len(R)+len(L)+k==n-1
            for x in m:
                if Targ[x]==p:continue
                assert abs(rank[p][D[p][x]]-step(n,p,x))<=k+eta[p]+c[x]
                stats["ordered ranks"]+=1
        assert sum(a)<=n+Hs
        if T<=n*(n-1)//2:assert sum(eta)<=Hs+n
        stats["charged pairs"]+=len(used)
    stats["polygons"]+=1

def poly_checks():
    grid=list(product(range(4),repeat=2))
    C=Counter()
    def Vtest(V,g=1):
        D=[[(x-u)**2+g*(y-v)**2 for x,y in V] for u,v in V]
        test(D,C)
    for n in range(3,9):
        for X in combinations(grid,n):
            V=hull(list(X))
            if len(V)==n:Vtest(V)
    for n in range(10,26):
        Vtest([(i,i*i) for i in range(n)])
    rng=Random(2702)
    for _ in range(100):
        V=hull(sorted({(rng.randrange(100),rng.randrange(100)) for j in range(80)}))
        Vtest(V)
    # Vertex witnesses and repeated ties in integer coordinates.
    for P in [
        [(0,0),(5,0),(7,24),(0,25),(-11,18),(-18,11)],
        [(-2,1),(0,0),(2,1),(24,18),(15,27),(0,30),(-15,27),(-24,18)],
        [(-1,1),(0,0),(1,1),(6,7),(5,8),(0,9),(-5,8),(-6,7)],
    ]: Vtest(hull(sorted(P)))
    for k in (12,18,24,36):
        V=[(i*100*k*k,i*i) for i in range(k+1)]+[(i*100*k*k,100*k*k-i*i) for i in range(k,-1,-1)]
        assert len(hull(sorted(V)))==2*k+2
        before=C["sums discrete H"]
        Vtest(V)
        assert C["sums discrete H"]-before>=(k//3+1)*(k//3-2)
    print(dict(C))

def round_checks():
    rng=Random(729)
    cnt=0
    for n in (list(range(512,590))+[1001,1016,1322,1500,3000,10001,10**10-1,10**60+1]):
        # All scales in moderate orders. Include extreme arithmetic tests.
        X=set(range(n//2+128,min(n-127,n//2+400)))
        X.update(range(max(n//2,n-400),n-127))
        X.update(rng.randrange(n//2,n) for j in range(100))
        for x in X:
            D=2*x-n
            A=min(D,2*n-2*x)    # twice the scale
            if A<256:continue
            L=x-A//24
            for z in {1,(2*A)//127}:
                R=x+z
                assert R<n
                for q in (D//4,D//4+2):
                    assert 0<q<L<x<R
                    assert 56*(step(n,q,L)-step(n,q,R))>A
                    for j in (0,4):
                        u=(12*n+5*D)//16+j
                        v=(4*n+5*D)//16+j
                        for center,ordering in ((u,[0,R,L,q]),(v,[q,L,R,0])):
                            v0=[step(n,center,i) for i in ordering]
                            assert all(56*(b-a)>A for a,b in zip(v0,v0[1:]))
                        cnt+=1
    print("integer and half-integer rounding cases",cnt)
    for n in range(3,970,11):
        for w in range(1,4):
            steps=[x for x in range(1,n) if min(2*step(n,0,x),n-2*step(n,0,x))<256*w]
            assert len(steps)<=512*w+2
    assert 128*31>28*(4*31+1)
    assert 1+8224*5<42000

if __name__=="__main__":
    poly_checks()
    round_checks()
