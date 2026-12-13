#!/usr/bin/env python3
"""Exclude K11 in the 20-core of L(G)^2 for K_{2,3}-free G with Delta <= 4.
Also exclude K8 consisting entirely of edges with conflict degree 24.
Run with python3 -B check_core.py on Python 3.10 or newer.
This is an exhaustive proof by necessary local conditions, not a generator
of full graphs. A survivor would invalidate this exclusion check.
"""
from itertools import combinations, permutations
from functools import lru_cache
from collections import Counter

k=11
minimum=20
peel=True
stats=Counter()
def columns(s,cap):
    """Multisets of nonempty subsets with given row sums."""
    if sum(cap)==0:
        yield ()
        return
    for t in range(s,16):
        w=tuple(c-(t>>i&1) for i,c in enumerate(cap))
        if min(w)>=0:
            for v in columns(t,w):yield (t,)+v

def conflicts(e,f,A):
    a,b=e
    x,y=f
    return bool((A[a]|A[b]) & ((1<<x)|(1<<y)))

def add(A,e):
    x,y=e
    if A[x]>>y&1:return A
    if A[x].bit_count()==4 or A[y].bit_count()==4:return None
    T=list(A)
    T[x]|=1<<y
    T[y]|=1<<x
    return tuple(T)

def edges(A):
    return [(x,y) for x in range(len(A)) for y in range(x+1,len(A)) if A[x]>>y&1]

@lru_cache(maxsize=50000)
def removed(A):
    """Optimistic peeling in any 4-regular extension of this partial graph."""
    E=edges(A)
    occ=[(1<<x)|(1<<y) for x,y in E]
    D=[A[x]|A[y] for x,y in E]
    capacity=[]
    for (x,y),d in zip(E,D):
        # Every existing triangle at e reduces degree by 4. Inside the
        # known neighbor union count all edges apart from those at x or y.
        others=d & ~((1<<x)|(1<<y))
        q=sum(m&others==m for m in occ)
        capacity.append(24-4*(A[x]&A[y]).bit_count()-q)
    out=[i for i,t in enumerate(capacity) if t<minimum]
    if not peel:
        return frozenset(E[i] for i in out)
    for i in out: capacity[i]=-1
    while_index=0
    while while_index < len(out):
        i=out[while_index]
        while_index+=1
        for j,d in enumerate(D):
            if occ[i]&d:
                capacity[j]-=1
                if capacity[j]==minimum-1:out.append(j)
    return frozenset(E[i] for i in out)

def links(e,f,A):
    # Only vertices outside the fully exposed center and its four
    # neighbors can still form a new edge. Both need free degree.
    return tuple(sorted(set((min(x,y),max(x,y)) for x in e for y in f
        if x>=5 and y>=5 and x!=y and A[x].bit_count()<4 and A[y].bit_count()<4)))

def biclique(A):
    return any((A[x]&A[y]).bit_count()>=3 for x,y in combinations(range(len(A)),2))

def fill(A,Q):
    """Add one bridge for each currently unsatisfied conflict."""
    stats['fill']+=1
    if biclique(A) or removed(A).intersection(Q):return
    pending=None
    for e,f in combinations(Q,2):
        if not conflicts(e,f,A):
            L=links(e,f,A)
            if not L:return
            if pending is None or len(pending)>len(L):pending=L
    if pending is None:
        print('SURVIVOR',edges(A),Q,stats,flush=True)
        raise SystemExit(1)
    for b in pending:fill(add(A,b),Q)

def select(A,Q,C,r):
    """Choose clique members from C, enforcing the maximum incidence r.
    Add uniquely forced links immediately. All unresolved choices are
    revisited by fill at the leaf, with no prediction about later links."""
    stats['select']+=1
    if len(Q)==k:
        fill(A,Q)
        return
    if len(Q)+len(C)<k:return
    occ=Counter(z for e in Q for z in e)
    bad=removed(A)
    if bad.intersection(Q):return
    while C and len(Q)+len(C)>=k:
        e=C.pop()
        if e in bad or max(occ[x] for x in e)>=r:continue
        B=add(A,e)
        if B is None:continue
        for f in Q:
            if not conflicts(e,f,B):
                L=links(e,f,B)
                if not L:
                    B=None
                    break
                if len(L)==1:B=add(B,L[0])
        if B is None or biclique(B):continue
        nextC=[]
        for f in C:
            if any(occ[x]+(x in e)>=r for x in f):continue
            if conflicts(e,f,B) or links(e,f,B):nextC.append(f)
        select(B,Q+[e],nextC,r)

def main(r):
    # 0 is the root, 1..4 its neighbors, 5.. the distance-two vertices.
    # An extra private vertex may be needed beyond distance two for
    # each column that hits ALL the distinguished rows.
    mask=(1<<r)-1
    root=[(0,x+1) for x in range(r)]
    rowpairs=list(combinations(range(4),2))
    for M in range(64):
        T=[e for i,e in enumerate(rowpairs) if M>>i&1]
        cap=[3-sum(i in e for e in T) for i in range(4)]
        sym=[]
        for p in permutations(range(4)):
            if set(p[:r])!=set(range(r)):continue
            if sorted(tuple(sorted((p[i],p[j]))) for i,j in T)!=T:continue
            sym.append([sum(1<<p[i] for i in range(4) if c>>i&1) for c in range(16)])
        for C in columns(1,cap):
            if max(map(int.bit_count,C),default=0)>2:continue
            if any(tuple(sorted(q[c] for c in C))<C for q in sym):continue
            extra=sum(4-c.bit_count() for c in C if c&mask==mask)
            V=C+(0,)*extra
            A=(0,)*(5+len(V))
            for i in range(1,5):A=add(A,(0,i))
            for i,j in T:A=add(A,(i+1,j+1))
            for j,c in enumerate(C):
                for i in range(4):
                    if c>>i&1:A=add(A,(i+1,j+5))
            if biclique(A) or removed(A).intersection(root):continue
            stats['neighborhoods']+=1
            spokes=[e for e in edges(A) if e[0]!=0]
            outer=[(i+5,j+5) for i,j in combinations(range(len(V)),2) if (V[i]|V[j])&mask==mask and max(V[i].bit_count(),V[j].bit_count())<4]
            if len(root)+len(spokes)+len(outer)<k:continue
            select(A,root,outer+spokes,r)
    print('maximum incidence',r,'cumulative counts',dict(stats),flush=True)

if __name__=='__main__':
    # Maximum incidence one means a matching. One member has at most
    # six other matching edges in conflict, so that case has size <= 7.
    for k,minimum,peel in [(11,20,True),(8,24,False)]:
        stats.clear()
        removed.cache_clear()
        print('target',k,'degree',minimum,'peel',peel,flush=True)
        for r in [4,3,2]:
            main(r)
        print('No survivors',flush=True)
