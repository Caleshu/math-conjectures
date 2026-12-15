"""Checks for wide-angles-20261215.md and complex-lift-20261215.md."""
from itertools import combinations,product
from collections import Counter
from check_middle import hull,distances

C=Counter()
def diff(a,b):
    return a[0]-b[0],a[1]-b[1]
def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]
def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]
def sq(a):
    return dot(a,a)
def ang(V,groups):
    n=len(V)
    def scale(a,x):
        return a*x[0],a*x[1]
    def test(nums):
        o=sum(V[i][0] for i in nums),sum(V[i][1] for i in nums)
        W=[scale(len(nums),x) for x in V]
        assert o not in W
        d=[sq(diff(x,o)) for x in W]
        for i,p in enumerate(W):
            u=diff(o,p)
            L={j:diff(x,p) for j,x in enumerate(W) if i!=j}
            w=0
            for row in groups[i]:
                T=sorted(row,key=lambda j:(j-i)%n)
                for a,b,c in zip(T,T[1:],T[2:]):
                    if 2*max(dot(L[a],L[b]),dot(L[c],L[b]))<=sq(L[b]):w+=1
            assert w<=sum(v>d[i] for v in d)
            C['wide members']+=w
            for j,k in combinations(L,2):
                x,y=L[j],L[k]
                ux,uy=cross(u,x),cross(u,y)
                if ux*uy<0:continue
                if cross(x,y)*(ux or uy)<0:
                    x,y,j,k=y,x,k,j
                    ux,uy=uy,ux
                ux,uy=abs(ux),abs(uy)
                assert uy
                if sq(x)==sq(y):assert d[j]<d[k]
                if sq(x)>sq(y) or d[k]>d[i]:continue
                assert sq(diff(y,x))<sq(x)
                assert sq(y)*(ux+uy)<2*dot(x,y)*uy
                C['pairs']+=1
                C['ties']+=sq(x)==sq(y)
                C['collinear O']+=ux==0
    test(tuple(range(n)))
    for pair in [(0,1),(1,3)]:test(pair)

def blocks(n,triples):
    B=[set(p) for p in combinations(range(n),2)]
    for T in triples:
        A=set(T)
        while True:
            ids=[i for i,b in enumerate(B) if len(A&b)>=2]
            if not ids:break
            for i in reversed(ids):A.update(B.pop(i))
        B.append(A)
    return B

M=1009
assert all(M%i for i in range(2,32))
I=next(i for i in range(M) if i*i%M==M-1)
def rank(rows,n):
    A={}
    for r in rows:
        for j in range(n):
            a=r[j]%M
            if not a:continue
            if j not in A:
                A[j]=[x*pow(a,-1,M)%M for x in r]
                break
            r=[(x-a*y)%M for x,y in zip(r,A[j])]
    return len(A)

def matrices(z,w,triples):
    n=len(z)
    assert len(set(z))==len(set(w))==n
    for mixed in (False,True):
        rows=[]
        for p,x,y in triples:
            u,v=z[x]-z[p],z[y]-z[p]
            if not mixed:u,v=v,u
            r=[0]*n
            r[x],r[y],r[p]=u,-v,v-u
            assert sum(a*b for a,b in zip(r,w if mixed else z))%M==0
            rows.append(r)
        assert rank(rows,n)==n-2
        C['ranks']+=1

def gluing(z,w,groups,delete=False):
    n=len(z)
    T=[(p,x,y) for p,row in enumerate(groups) for t in row for x,y in zip(t,t[1:])]
    E=n*(n-1)//2
    assert len(T)==2*E-sum(map(len,groups))
    B=blocks(n,T)
    assert sum(len(b)*(len(b)-1)//2 for b in B)==E
    assert sum(sum(bool(b.intersection(t)) for p in b for t in groups[p]) for b in B)==2*E-len(T)
    if len(B)==1:matrices(z,w,T)
    if delete and T:
        for i in {0,len(T)//2,len(T)-1}:
            U=T[:i]+T[i+1:]
            if len(blocks(n,U))==1:
                matrices(z,w,U)
                C['deletions']+=1
for size in range(4,9):
    for S in combinations(product(range(4),range(3)),size):
        V=hull(sorted(S))
        if len(V)!=size:continue
        assert all(cross(diff(b,a),diff(x,a))>0 for a,b in zip(V,V[1:]+V[:1]) for x in V if x not in (a,b))
        G=distances(V)
        ang(V,G)
        gluing([(x+I*y)%M for x,y in V],[(x-I*y)%M for x,y in V],G,True)
        C['grid polygons']+=1

for a,b,c0 in ((5,12,13),(7,24,25),(9,40,41)):
    V=[(0,0),(a,-b),(c0,0),(a,b)]
    assert hull(sorted(V))==V
    G=distances(V)
    ang(V,G)
    gluing([(x+I*y)%M for x,y in V],[(x-I*y)%M for x,y in V],G,True)
assert C["wide members"]==9
for n in range(3,30):
    if (M-1)%n:continue
    t=next(a for a in range(1,M) if pow(a,n,M)==1 and all(pow(a,k,M)!=1 for k in range(1,n)))
    G=[[sorted({(i-j)%n,(i+j)%n}) for j in range(1,n//2+1)] for i in range(n)]
    gluing([pow(t,i,M) for i in range(n)],[pow(t,-i,M) for i in range(n)],G,True)
    C['regular']+=1
print(dict(C))
