"""Exact finite controls for relation-spans-20261215.md, Python >=3.9."""
from itertools import combinations, combinations_with_replacement as cwr, product
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
from random import Random
rng=Random(982)
stats=Counter()

def rank(rows):
    piv={}
    for row in rows:
        row=list(map(Fraction,row))
        for j,v in enumerate(row):
            if not v:continue
            if j not in piv:
                piv[j]=[x/v for x in row]
                break
            row[:]=[x-v*y for x,y in zip(row,piv[j])]
    return len(piv)

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def sym(a,b):
    return tuple(a[i]*b[j]+(i!=j)*a[j]*b[i] for i,j in cwr(range(len(a)),2))
def square(a):return sym(a,a)
def apply(M,a):return tuple(sum(x*y for x,y in zip(r,a)) for r in M)

def graph_tables(P,norm):
    n=len(P)
    E=list(combinations(range(n),2))
    idx={e:j for j,e in enumerate(E)}
    def edge(i,j):return idx[min(i,j),max(i,j)]
    link=list(range(len(E)))
    target=list(range(n))
    def join(tab,i,j):
        a,b=tab[i],tab[j]
        if a!=b:tab[:]=[a if x==b else x for x in tab]
    bases=Counter();classes=[];ties=[]
    for p in range(n):
        tab=defaultdict(list)
        for i in range(n):
            if i!=p:tab[norm(sub(P[i],P[p]))].append(i)
        for C in tab.values():
            classes.append((p,C))
            for x,y in combinations(C,2):
                ties.append((p,x,y))
                bases[edge(x,y)] += 1
                join(target,x,y)
                for i in (x,y):join(link,edge(p,i),edge(x,y))
    assert all(k<=2 for k in bases.values())
    for f in set(link):
        F=[i for i,x in enumerate(link) if x==f]
        b=sum(i in bases for i in F)
        loss=d=R=cost=0
        for p,C in classes:
            if link[edge(p,C[0])]!=f:continue
            assert all(link[edge(p,i)]==f for i in C)
            cost+=1
            m=sum(edge(p,i) in bases for i in C)
            loss+=max(0,m-1)
            d+=len(C)-1
            R+=comb(len(C)-1,2)
        assert d+cost==2*len(F)
        assert d+R<=2*b and d<=2*(len(F)-b)+loss
        assert loss>=2*(len(F)-cost)+R
        stats['chord components']+=1
        if loss:stats['components with marked triangle']+=1
    return classes,ties,len(set(target))==1

def projections(P,ties):
    """Use the formal simplex with n-1 free directions and numerous quotients.
    Projection lower bound (2) does not require sum failure."""
    n=len(P);t=n-1
    C=[tuple(int(i==j) for j in range(1,n)) for i in range(n)]
    for m in range(1,t+1):
        for repeat in range(2):
            M=[[int(i==j) if repeat==0 else rng.randrange(-2,3)
                for j in range(t)] for i in range(m)]
            R=[apply(M,v) for v in C]
            rows=[]
            for p,x,y in ties:
                a,b=sub(R[x],R[p]),sub(R[y],R[p])
                row=sub(square(a),square(b))
                assert row==sym(sub(a,b),plus(a,b))
                rows.append(row)
            assert rank(rows)>=rank(M)
            stats['projections']+=1

def layer(P,classes,norm):
    pure={}
    def kind(p,i):
        x,y,h=sub(P[i],P[p])
        return 0 if h==0 else 1 if x==y==0 else 2
    S=set();assigned=set()
    counts=Counter();extra=c=0
    for p in range(len(P)):
        for i in range(len(P)):
            if i==p:continue
            k=kind(p,i)
            counts[k]+=1
            if k==1:
                assert p not in pure
                pure[p]=i
    for p,C in classes:
        kinds={kind(p,i) for i in C}
        if 2 in kinds:
            extra+=1
            assert kinds=={2} and len(C)<=2
            if len(C)==1:S.add((p,C[0]))
            else:stats['paired mixed legs']+=2
            for i in C:
                x,y,h=sub(P[i],P[p])
                if x*x+y*y==h*h:assert len(C)==1
        elif kinds=={1}:extra+=1
        elif 1 in kinds:
            c+=1
            i=next(i for i in C if i!=pure[p])
            assigned.add((pure[p],i))
    assert assigned<=S and len(assigned)==c
    assert 2*extra==counts[2]+len(S)+2*counts[1]-2*c
    assert 2*extra>=counts[1]+counts[2]
    stats['assigned singletons']+=c
    stats['layer inputs']+=1

def noncollinear(p,q,r):
    a,b=sub(q,p),sub(r,p)
    return any(a[i]*b[j]!=a[j]*b[i] for i,j in combinations(range(len(a)),2))

def main():
    # In the 3-dimensional model map (x,y,h) to (x+h*sqrt(2/5), y+h*sqrt(3/5)).
    # Independence of 1,sqrt(2/5),sqrt(3/5) checks both norms and orientations.
    for t in (2,3):
        grid=list(product(range(-2,3),repeat=t))
        for j in range(850):
            P=[]
            if t==2:
                norm=lambda v: v[0]**2+v[1]**2+(j%2)*v[0]*v[1]
                if j%2:P=[(0,0),(1,0),(0,1)]
            else:
                norm=lambda v:(sum(x*x for x in v),2*v[0]*v[2],2*v[1]*v[2])
                P=[(0,0,0),(1,0,0),(0,0,1)]
                if j%2:P.append((1,0,1))
                else:P=[(0,0,0),(2,0,1),(1,0,2)]
            size=rng.randrange(max(3,len(P)),9)
            for a in rng.sample(grid,len(grid)):
                if len(P)>=size:break
                if a not in P and all(noncollinear(p,q,a) for p,q in combinations(P,2)):
                    P.append(a)
            assert all(noncollinear(*T) for T in combinations(P,3))
            C,T,connected=graph_tables(P,norm)
            if connected:
                stats['connected inputs']+=1
                projections(P,T)
            if t==3:layer(P,C,norm)
            stats['inputs']+=1
    for s in ('connected inputs','projections','paired mixed legs','assigned singletons',
              'components with marked triangle'):assert stats[s]>0
    print(dict(stats))

if __name__=='__main__':main()
