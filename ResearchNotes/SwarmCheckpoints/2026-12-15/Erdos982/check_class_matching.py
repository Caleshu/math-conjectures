"""Hall test for arbitrary prescribed families of isosceles classes.
Only the incidence data are used. A failed test alone is not a realisation.
"""
from collections import Counter,defaultdict,deque
from itertools import combinations,product
from math import comb

def normal(F):
    out=[]
    used=set()
    for p,C in F:
        C=tuple(sorted(C))
        if len(C)<=1:continue
        assert len(set(C))==len(C) and p not in C
        for x in C:
            assert (p,x) not in used
            used.add((p,x))
        out.append((p,C))
    return tuple(sorted(out))

def edges(p,C):
    return tuple(combinations(sorted((p,)+C),2))
def counts(F):
    return Counter(e for p,C in F for e in edges(p,C))
def cost(F):
    return sum(len(C)-1 for p,C in F)
def debt(F):
    return cost(F)-len(counts(F))
def tokens(F):
    return [(i,j) for i,(p,C) in enumerate(F) for j in range(len(C)-1)]

def transversal(F):
    """Return maximum matching and a subfamily witnessing exact maximal debt."""
    F=normal(F)
    allowed=[edges(*t) for t in F]
    def neighbours(u):return allowed[u[0]]
    matched={}
    owner={}
    T=tokens(F)
    def search(start):
        Q=deque(start)
        L=set(start);parent={}
        while Q:
            u=Q.popleft()
            for e in neighbours(u):
                if e in parent:continue
                parent[e]=u
                if e not in owner:
                    while e is not None:
                        a=parent[e]
                        prev=matched.get(a)
                        matched[a]=e
                        owner[e]=a
                        e=prev
                    return True,None
                v=owner[e]
                if v not in L:
                    L.add(v);Q.append(v)
        return False,L
    for u in T:
        search([u])
    ok,L=search(set(T)-set(matched))
    assert not ok
    W=[F[i] for i in sorted({u[0] for u in L})]
    assert len(matched)==len(set(matched.values()))==len(T)-debt(W)
    assert all(e in neighbours(u) for u,e in matched.items())
    return matched,tuple(W)

def drop(F,i,x):
    p,C=F[i]
    return normal(F[:i]+((p,tuple(z for z in C if z!=x)),)+F[i+1:])

def split(F,i,A):
    p,C=F[i]
    return normal(F[:i]+((p,tuple(A)),(p,tuple(z for z in C if z not in A)))+F[i+1:])

def minimal(F):
    """Shrink by omitting targets or splitting at a pin. Intended for small lists.
    Returns a family with no deficient proper refinement. Tests full sublists too.
    """
    F=normal(F)
    def violation(F):
        # Try all refinements into arbitrary disjoint nonsingleton sublists.
        if debt(F)>0:return F
        return None
    def refinements(C):
        if not C:
            yield ()
            return
        x=C[0]
        for j in range(len(C)):
            for U in combinations(C[1:],j):
                rem=tuple(t for t in C[1:] if t not in U)
                for Q in refinements(rem):
                    yield (((x,)+U,)+Q) if j else Q
    def refine_one(t):
        p,C=t
        return tuple(tuple((p,Q) for Q in R) for R in refinements(C))
    best=cost(F)+1
    winner=()
    for rows in product(*(refine_one(t) for t in F)):
        G=tuple(t for L in rows for t in L)
        if cost(G)<best and violation(G):
            winner=G;best=cost(G)
    return normal(winner)

def audit(F):
    F=normal(F)
    K=counts(F)
    assert debt(F)==1 and min(K.values())>=2
    pins={p for p,C in F}
    V={u for e in K for u in e}
    assert V==pins
    for p in V:
        r=sum(1 for a,C in F if a==p)
        l=sum(len(C) for a,C in F if a==p)
        t=sum(p in C for a,C in F)
        d=sum(p in e for e in K)
        assert l-r+t>=d+1 and min(l,t)>=r+1
    for i,(p,C) in enumerate(F):
        for x in C:
            G=drop(F,i,x)
            assert counts(G).keys()==K.keys() and debt(G)==0
            M,W=transversal(G)
            assert not W and len(M)==len(K)
        for n in range(1,len(C)):
            for Z in combinations(C[1:],n):
                G=split(F,i,Z)
                assert counts(G).keys()==K.keys() and debt(G)==0
                M,W=transversal(G)
                assert not W and len(M)==len(K)
    return True

def from_coords(V,a=0):
    # a=1 is the triangular lattice in the basis 1, exp(i*pi/3).
    F=[]
    for i,(x,y) in enumerate(V):
        row=defaultdict(list)
        for j,(r,t) in enumerate(V):
            if i!=j:
                dx=x-r;dy=y-t
                row[dx*dx+a*dx*dy+dy*dy].append(j)
        F.extend((i,C) for C in row.values())
    return normal(F)

if __name__=='__main__':
    from check_middle import hull
    info=Counter()
    for n in range(3,9):
        for S in combinations(product(range(4),repeat=2),n):
            V=hull(sorted(S))
            if len(V)!=n:continue
            for a in (0,1):
                F=from_coords(V,a)
                M,W=transversal(F)
                assert len(M)==cost(F) and not W
                info['polygons']+=1
                info['matched']+=len(M)
                if len(F)<=6:
                    mx=max(debt(G) for j in range(len(F)+1) for G in combinations(F,j))
                    assert mx==debt(W)
                    info['brute force']+=1
    # Four abstract points all at the same distance. Not realisable in the plane.
    F=normal([(p,set(range(4))-{p}) for p in range(4)])
    M,W=transversal(F)
    assert len(M)==6 and debt(W)==2
    J=minimal(F)
    assert audit(J)
    print("positive controls",dict(info))
    print("synthetic obstruction",J,"debt",debt(J))
