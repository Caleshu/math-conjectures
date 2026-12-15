"""Finite checks for middle-20261215.md, standard Python only."""
from exact_polygon import verify
from itertools import combinations, product
from collections import Counter

pentagon = dict(polynomial=[-3,0,1], interval=[1,2], vertices=[
    [[0],[0]], [[1],[-1]], [[1],[0]], [['1/2'],[0,'1/2']],
    [['1/2','-1/2'],['1/2','1/2']]
])

def hull(points):
    def half(values):
        out=[]
        for p in values:
            while len(out)>1:
                a,b=out[-2:]
                if ((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))>0:
                    break
                out.pop()
            out.append(p)
        return out[:-1]
    return half(points)+half(reversed(points))

def analyse(rows, ordered=None):
    n=len(rows)
    duty=[set() for _ in rows]
    middles=[set() for _ in rows]
    rank=[{} for _ in rows]
    for p,row in enumerate(rows):
        for i,c in enumerate(row):
            for v in c:rank[p][v]=i
            C=sorted(c,key=lambda t: (t-p)%n)
            for x in C[1:-1]:
                other=set(C)-{x}
                assert not other & duty[x]
                duty[x].update(other)
                middles[x].add(p)
    for x,pins in enumerate(middles):
        assert 2*len(pins)<=len(duty[x])<=n-1
        if ordered:
            for q in range(n):
                if q==x:continue
                better=sum(rank[q][t]>rank[q][x] for t in rank[q])
                assert better>=len(pins)-int(q in pins)
    if ordered:
        active={v for row in rows for v in row[-1]}
        b=n-len(active)
        L=H=S=0
        for row in rows:
            for c in row[:-1]:
                S+=len(c)==1
                if len(c)>2:
                    L+=len(c)-2
                    H+=(len(c)-2)*(len(c)-3)//2
        assert sum(n-1-2*len(row) for row in rows)<=L-S-b
        assert L<=b*((n-1)//2)
        assert 2*(L+H)<=b*(n-1)
    return middles

def distances(V):
    res=[]
    for i,(x,y) in enumerate(V):
        d={}
        for j,(s,t) in enumerate(V):
            if i!=j:d.setdefault((x-s)**2+(y-t)**2,[]).append(j)
        res.append([d[k] for k in sorted(d)])
    return res

if __name__=='__main__':
    info=verify(pentagon)
    M=analyse(info['groups'])
    assert M[0]=={2,3} and not info['counterexample']
    print('exact pentagon', info['orientation_tests'], info['groups'], M[0])
    cases=Counter()
    grid=list(product(range(4),repeat=2))
    for n in range(3,9):
        for points in combinations(grid,n):
            H=hull(points)
            if len(H)!=n:continue
            analyse(distances(H), True)
            cases[n]+=1
    print('strict convex subsets on 4 by 4 integer grid', sorted(cases.items()))
    # For a regular N-gon squared lengths have the same order and ties
    # as the smaller boundary-step separation.
    cyclic=0
    for N in range(5,12):
        for n in range(3,N+1):
            for V in combinations(range(N),n):
                rows=[]
                for p in V:
                    d={}
                    for j,v in enumerate(V):
                        if v!=p:d.setdefault(min((v-p)%N,(p-v)%N),[]).append(j)
                    rows.append([d[k] for k in sorted(d)])
                analyse(rows,True)
                cyclic+=1
    print('regular-polygon subsets',cyclic)
