"""Exact incidence, projection and gap checks for local-levels-20261215.md."""
from collections import Counter
from itertools import combinations
import check_top_two as samples

stats=Counter()

def audit(D,actual=False):
    n=len(D)
    M=[max(r) for r in D]
    S=[max(t for t in row if t!=m) for row,m in zip(D,M)]
    F=[{j for j,t in enumerate(row) if t==m} for row,m in zip(D,M)]
    G=[{j for j,t in enumerate(row) if t==s and s} for row,s in zip(D,S)]
    A=sorted(set.union(*F))
    a=len(A)
    b=n-a
    C=sum(map(len,F))+sum(map(len,G))
    h=[max((x-i)%n for x in f) for i,f in enumerate(F)]
    l=[min((x-i)%n for x in f) for i,f in enumerate(F)]
    Ls=[{x for x in g if (x-i)%n<l[i]} for i,g in enumerate(G)]
    Rs=[{x for x in g if (x-i)%n>h[i]} for i,g in enumerate(G)]
    assert all(h[i]<=1+l[(i+1)%n] for i in range(n))
    bridge={}
    debit={}
    miss={}
    u=Counter(next(iter(f)) for f in F if len(f)==1)
    waste=sum(max(0,k-1) for k in u.values())
    for i,L in enumerate(A):
        R=A[(i+1)%a]
        interior={(x+L)%n for x in range(1,(R-L)%n)}
        B=[j for j in range(n) if L in F[j] and R in F[j] and (L-j)%n<(R-j)%n]
        assert len(B)<=1
        T=B[0] if B else None
        bridge[L]=T
        U=[]
        V=[]
        for j in range(n):
            if (j+h[j])%n==L and Rs[j]:
                assert Rs[j]<=interior|{R}
                U+=sorted(Rs[j],key=lambda x:(x-j)%n)[:-1]
            if (j+l[j])%n==R and Ls[j]:
                assert Ls[j]<=interior|{L}
                V+=sorted(Ls[j],key=lambda x:(x-j)%n)[1:]
        assert len(set(U))==len(U) and len(set(V))==len(V)
        assert len(set(U)&set(V))<=1
        W=interior&G[T] if B else set()
        if W:
            yy=[(x-L)%n for x in W]
            assert all((x-L)%n<=min(yy) for x in U)
            assert all((x-L)%n>=max(yy) for x in V)
        debit[L]=len(U)+len(V)+len(W)-len(interior)-int(not B)
        assert debit[L]<=2
        miss[L]=0 if not B else int((T+l[T])%n==L and not Ls[T])+int((T+h[T])%n==R and not Rs[T])
        stats["gap"]+=1
        stats["one interior twice"]+=int(bool(set(U)&set(V)))
        stats["bridged excess"]+=int(debit[L]>0)
    w=list(bridge.values()).count(None)
    assert sum(map(len,F))==n+a-w
    misses=sum(not s for s in Ls+Rs)
    assert sum(miss.values())<=misses-waste
    assert C==4*n-misses+sum(debit.values())

    J=set()
    check=Counter()
    for i,L in enumerate(A):
        K,R=A[i-1], A[(i+1)%a]
        P,T=bridge[K],bridge[L]
        if P is None or T is None or P==T or K==R:
            continue
        d1=bool(K in G[T] and R in G[P] and any(0<(x-L)%n<(R-L)%n for x in G[P]))
        d2=bool(K in G[T] and R in G[P] and any(0<(L-x)%n<(L-K)%n for x in G[T]))
        assert not(d1 and d2)
        if not (d1 or d2):
            continue
        J.add(L)
        check[L if d1 else K]+=1
        assert all(F[(P+i)%n]=={L} for i in range(1,(T-P)%n))
        for j in range(1,(T-P)%n):
            H=(P+j)%n
            if Ls[H] and Rs[H]:
                assert G[H]=={K,R}
        if d2:
            P,T,K,R=T,P,R,K
        hand=1 if d1 else -1
        for X in G[P]:
            if not 0<((X-L)*hand)%n<((R-L)*hand)%n:continue
            indices=[((x-P)*hand)%n for x in [P,T,K,L,X,R]]
            assert indices==sorted(set(indices))
            if actual:
                delta=M[P]-S[P]
                low=M[T]-S[T]
                load=D[T][R]-D[T][X]
                assert delta>load>=low>0
                # (8), after scaling by (2d)^2
                assert (delta-load)*D[L][R]>delta**2
                stats["numeric descent"]+=1
    assert all(debit[L]<=miss[L]+check[L] for L in A)
    assert C<=4*n+len(J)-waste
    assert len(J)<=min(a,2*b)
    stats["configurations (1)"]+=len(J)
    stats["polygons"]+=1
    stats["C=4n"]+=int(C==4*n)
    return C,J

def given(V):
    def area(v,w,q):
        a,b=v
        c,d=w
        e,f=q
        return (c-a)*(f-b)-(d-b)*(e-a)
    assert all(area(i,j,k)>0 for i,j,k in combinations(V,3))
    return audit([[(a-c)**2+(b-d)**2 for c,d in V]for a,b in V],True)

def projections():
    example=[(0,0),(5,0),(7,24),(0,25),(-11,18),(-18,11)]
    c,J=given(example)
    assert c==16 and 3 in J
    for V in [
        [(0,0),(2,0),(20,21),(0,29),(-4,27),(-24,13)],
        [(0,0),(1,0),(16,30),(0,34),(-14,30),(-30,14)],
        [(0,0),(3,0),(16,30),(0,34),(-10,30),(-26,18)],
        [(0,0),(1,0),(12,35),(0,37),(-10,35),(-22,29)],
        [(-1,1),(0,0),(1,1),(6,7),(5,8),(0,9),(-5,8),(-6,7)],
        [(-2,1),(0,0),(2,1),(24,18),(15,27),(0,30),(-15,27),(-24,18)],
        [(0,0),(1,0),(0,1)]
    ]:
        for _ in range(len(V)):
            given(V)
            given([(-x,y) for x,y in reversed(V)])
            V=V[1:]+V[:1]

if __name__=="__main__":
    projections()
    # The polygon generator also supplies exact distance ranks on regular
    # and algebraic samples. Numerical tests above require squared lengths.
    samples.run=audit
    from contextlib import redirect_stdout
    from io import StringIO
    with redirect_stdout(StringIO()):
        samples.geometry()
    print(dict(stats))
