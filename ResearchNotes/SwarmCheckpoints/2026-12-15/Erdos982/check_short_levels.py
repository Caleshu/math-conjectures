"""Independent finite checks for short-levels-20261215.md.
Run /opt/homebrew/bin/python3.10 -B check_short_levels.py.
Arithmetic in the triangular lattice uses coordinates x+y exp(i*pi/3).
"""
from itertools import combinations,product
from math import lcm
from random import Random
from collections import Counter
from functools import cmp_to_key
import sympy as s

def identities():
    A,B,d=s.symbols("A B d",real=True)
    c,z=s.cos,s.sin
    def check(e):assert s.expand(s.expand_trig(e).rewrite(s.exp))==0,e
    r=(d-c(A)-c(B))**2+(z(A)-z(B))**2
    check(r-d*d-2*(1+c(A+B)-d*(c(A)+c(B))))
    check((r-d*d-4*c((A+B)/2)*(c((A+B)/2)-d*c((A-B)/2))).subs({A:2*A,B:2*B}))
    h=(1+c(A)+c(A+B))**2+(z(A)+z(A+B))**2
    check(h-3-2*(c(A)+c(B)+c(A+B)))
    check((h-1-8*c(A/2)*c(B/2)*c((A+B)/2)).subs({A:2*A,B:2*B}))
    check((h.subs(A,2*s.pi/3)-4*c((s.pi/3+B)/2)**2).subs(B,2*B))
    C,T=s.symbols("C T")
    assert s.expand((1+2*C)**2-(2+2*C))==4*C**2+2*C-1
    assert s.simplify((4*C**2+2*C-1).subs(C,c(2*s.pi/5)))==0
    w=T*T-1+2*T*(T*C-(2*C*C-1))
    assert s.factor(w.subs(T,C)-(1-C*C)*(2*C-1))==0
    assert s.expand(s.diff(w,T).subs(T,C))==2*C+2
    assert s.expand(C-T*(2*C*C-1)-(-2*C*C+1+T*C)-(1-T)*(C+2*C*C-1))==0
    assert 3*(5-s.sqrt(5))>8
    print("inward comparison, turn formulas, alternating kernel OK")

def mark_graphs():
    # Compress every unmarked gap to lengths 1 or 2 (0 for the same run).
    cnt=Counter()
    for k in range(2,6):
        for g in product(range(3),repeat=k-1):
            H=[1]
            for a in g:H.append(H[-1]+1+a)
            if any(q+1 in H and q+2 in H and q+3 in H for q in H):continue
            edges=[(x-1,x+1) for x in H]+[(x-1,x+2) for x in H if x+1 in H]
            for bits in range(1,1<<len(edges)):
                chosen={e for i,e in enumerate(edges) if bits>>i&1}
                if all(y==x+2 for x,y in chosen):continue
                cnt["candidate graphs"]+=1
                degree=Counter(x for e in chosen for x in e)
                if min(degree.values())<2:continue
                a=min(degree)
                assert {tuple(a+i for i in e) for e in [(0,2),(0,3),(1,3),(1,4),(2,4)]}<=chosen
                cnt["forced pentagons"]+=1
    print(dict(cnt))

def norm(t):return t[0]**2+t[0]*t[1]+t[1]**2
def add(u,v):return u[0]+v[0],u[1]+v[1]
def sub(u,v):return u[0]-v[0],u[1]-v[1]
def det(u,v):return u[0]*v[1]-u[1]*v[0]
def mul(u,v):return (u[0]*v[0]-u[1]*v[1],
                     u[0]*v[1]+u[1]*v[0]+u[1]*v[1])
def rot(u,i):
    for _ in range(i%6):u=(-u[1],u[0]+u[1])
    return u
def cmp(a,b):
    def half(v):return int(v[1]<0 or v[1]==0 and v[0]<0)
    return half(a)-half(b) or -det(a,b)

def check_heads(heads,cnt):
    D=lcm(*(norm(x) for x,r in heads))
    vec=[]
    for x,rs in heads:
        v=mul(x,x)
        for r in rs:vec.append(rot(tuple(a*(D//norm(x)) for a in v),r))
    vec.sort(key=cmp_to_key(cmp))
    n=len(vec)
    if len(set(vec))<n or n<10:return
    assert all(norm(t)==D*D for t in vec)
    assert all(det(a,b)>0 for a,b in zip(vec,vec[1:]+vec[:1]))
    P=[(0,0)]
    for v in vec:P.append(add(P[-1],v))
    assert P.pop()==(0,0)
    for i,e in enumerate(vec):
        assert all(det(e,sub(x,P[i]))>0 for x in P if x not in (P[i],P[(i+1)%n]))
    dist=lambda i,j:norm(sub(P[i%n],P[j%n]))
    A={(i,j):dist(i,j) for i,j in combinations(range(n),2)}
    cnt["polygons"]+=1
    for (i,j),d in A.items():
        if d<D*D or min(j-i,n+i-j)<3:continue
        assert min(dist(i+1,j-1),dist(i-1,j+1))<d
        for a,b in ((i,j),(j,i)):
            t=det(vec[a],vec[(b-1)%n])
            assert (dist(a+1,b-1)<d)==(t>0)
            assert (dist(a+1,b-1)==d)==(t==0)
            cnt["turn comparisons"]+=1
    if min(A.values())<D*D:
        v=min(A.values())
        assert min(Counter(t for e in A if A[e]==v for t in e).values())==1
        cnt["shorter diagonals"]+=1
        return
    E={i for i in range(n) if dist(i-1,i+1)==D*D}
    assert len(E)<=2 and all((i+2)%n not in E and (i+1)%n not in E for i in E)
    d=min(v for v in A.values() if v>D*D)
    G={e for e in A if A[e]==d}
    assert all(set(e).isdisjoint(E) for e in G)
    if E:cnt["with unit diagonal"]+=1
    Q=[i for i in range(n) if i not in E]
    m=len(Q)
    assert all(dist(Q[i-1],Q[i])==D*D for i in range(m))
    span=lambda e:min((Q.index(e[1])-Q.index(e[0]))%m,(Q.index(e[0])-Q.index(e[1]))%m)
    assert all(span(e) in (2,3) for e in G)
    if any(span(e)==3 for e in G):cnt["span three"]+=1
    if min(Counter(t for e in G for t in e).values())>=2:
        assert all(span(e)==2 for e in G)
        assert any(all(dist(Q[i-1],Q[(i+1)%m])==d for i in range(k,m,2 if m%2==0 else 1)) for k in ([0,1] if m%2==0 else [0]))
        cnt["minimum degree two"]+=1
    if n>=12:
        rows=[Counter(dist(i,j) for j in range(n) if i!=j) for i in range(n)]
        if all(all(r[w]>=2 for w in sorted(r)[:2]) for r in rows):
            assert all(dist(i,i+2)==dist(i-2,i) for i in range(n))
            assert max(map(len,rows))>=n//2
            cnt["two repeated classes"]+=1

def polygons():
    rng=Random(982)
    cnt=Counter()
    def rays(k):
        return list(dict.fromkeys((rng.randrange(1,45),rng.randrange(1,19)) for _ in range(k)))
    for _ in range(300):
        R=rays(rng.randrange(5,11))
        check_heads([(x,[0,3]) for x in R],cnt)
        check_heads([((1,0),[0,2,3,5])]+[(x,[2,5]) for x in R if x[1]<x[0]],cnt)
        check_heads([(x,[0,2,4] if i%3==0 else [1,4]) for i,x in enumerate(R)],cnt)
    for k in range(2,30):
        # Two interlaced regular hexagons of side directions.
        check_heads([((1,0),range(6)),((k,1),range(6))],cnt)
    assert cnt["two repeated classes"]==28
    print(dict(cnt))
if __name__=="__main__":
    identities()
    mark_graphs()
    polygons()
