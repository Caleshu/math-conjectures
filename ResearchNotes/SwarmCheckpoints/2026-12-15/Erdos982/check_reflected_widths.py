"""Exact controls for reflected-widths-20261215.md. Standard library."""
from itertools import product, combinations_with_replacement
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import isqrt
from random import Random
from check_relation_spans import rank
from check_local_classes import cyclo
from check_middle import hull
stats=Counter()
rng=Random(9820021)

def basis(m,lo,hi):
    # Independently build an oriented cycle basis using tree paths.
    G=defaultdict(list)
    relations=[]
    for j,(a,b) in enumerate(zip(lo,hi)):
        assert a<b
        stack=[(b,[0]*m)]
        seen=set()
        while stack:
            z,w=stack.pop()
            if z in seen: continue
            seen.add(z)
            if z==a:
                w[j]=1
                div=Counter()
                for u,s,t in zip(w,lo,hi):
                    div[t]+=u
                    div[s]-=u
                assert not any(div.values())
                if next(u for u in w if u)<0: w=[-u for u in w]
                relations.append(tuple(w))
                break
            for z0,j0,sgn in G[z]:
                v=w[:];v[j0]=sgn;stack.append((z0,v))
        else:
            G[a].append((b,j,1))
            G[b].append((a,j,-1))
    k=len(G)-m+len(relations)
    assert k>0
    return k,relations

def vsum(W,vec):
    return tuple(sum(x*y for x,y in zip(W,v)) for v in zip(*vec))

def analyse(X,XX,XT,XH,L,U,k,axis=None):
    m=len(X);r=rank(X);d=r*(r+1)//2-rank(XX)
    assert d>=0 and m>0
    b=0; used=defaultdict(list);graphs=[]
    for i in range(m):
        c,rel=basis(m,L[i],U[i])
        graphs.append((c,rel))
        b+=int(c>1)
        stats['graphs']+=1
        stats['connected']+=int(c==1)
        assert len(rel)<=m-r
        assert rank(rel)==len(rel)
        assert all(L[i][j]==L[j][i] and U[i][j]==U[j][i] for j in range(m))
        for w in rel:
            assert w[i]==0 and not any(vsum(w,X))
            k0=max(U[i][j] for j,v in enumerate(w) if v)
            assert sum(v for j,v in enumerate(w) if U[i][j]==k0)==0
            used[w].append(i)
        if k==2 and not rel and axis is not None and len(set(L[i]+U[i]+axis[i]))<=m+1:
            assert c==1
            a,b0=axis[i]
            signed={sum(x[0]*s for x,s in zip(X,z)) for z in product((-1,0,1),repeat=m) if not z[i]}
            f=4*X[i][0]
            assert all(F(z,f) in signed for z in [a-b0,a-f*X[i][0],b0-f*X[i][0]])
            stats['axis paths']+=1
    assert r<=1+b+2*d
    stats['product bounds']+=1
    for w,I in used.items():
        S=[j for j,v in enumerate(w) if v]
        assert len(I)<=min(len(S)-1,m-len(S))
        for p,q in zip(I,I[1:]):
            left=min(j for j in S if U[p][j]==max(U[p][s] for s in S))
            right=max(j for j in S if U[q][j]==max(U[q][s] for s in S))
            assert left>=right
        if len(I)>1:
            assert not any(vsum(w,XT)) and not any(vsum(w,XH))
        stats['signed tests']+=1
    return graphs

def lattice(P):
    R=sorted([(x,t) for x,t in P if x>0],key=lambda z:z[1])
    axis=[t for x,t in P if x==0]
    if not R or len(R)>8: return
    X=[(x,) for x,t in R]
    XT=[(x*t,) for x,t in R]
    XH=[(x*(x*x+t*t),) for x,t in R]
    L=[[(x-y)**2+(t-u)**2 for y,u in R] for x,t in R]
    U=[[(x+y)**2+(t-u)**2 for y,u in R] for x,t in R]
    av=[[x*x+(t-u)**2 for u in axis] for x,t in R]
    analyse(X,[(1,)],XT,XH,L,U,len(axis),av)
    stats['lattice']+=1

def regular(n,k):
    h=2*n;f=cyclo(h)
    powers=[(1,)+(0,)*(len(f)-2)]
    for _ in range(h):
        v=powers[-1]
        powers.append(tuple(j-v[-1]*c for j,c in zip((0,)+v[:-1],f)))
    assert powers[h]==powers[0]
    def addexp(terms):
        return tuple(sum(a*powers[j%h][i] for a,j in terms) for i in range(len(f)-1))
    S=list(range(1 if k==0 else 2,n,2))
    assert 2*len(S)+k==n
    # x = sin, t = -cos. Common factors per vector list are immaterial.
    X=[addexp([(1,j),(-1,-j)]) for j in S]
    XT=[addexp([(1,2*j),(-1,-2*j)]) for j in S]
    XX=[addexp([(1,i+j),(1,-i-j),(-1,i-j),(-1,j-i)]) for i,j in combinations_with_replacement(S,2)]
    L=[[abs(i-j) for j in S] for i in S]
    U=[[min(i+j,h-i-j) for j in S] for i in S]
    analyse(X,XX,XT,X,L,U,k)
    stats['regular']+=1

def local():
    # Right chain (10,0),(29,sqrt(39)),(24,sqrt(204)),(5,sqrt(1335)).
    # Decreasing secant slopes certify a strictly convex reflected octagon.
    X=[10,29,24,5]
    Y2=[0,39,204,1335]
    B=10**6
    low=[isqrt(v*B*B) for v in Y2]
    high=[x+1 for x in low]
    for i in [0,1]:
        dx=X[i+1]-X[i];dy=X[i+2]-X[i+1]
        assert min(dx*(w-v)-dy*(v-u)
                   for u in [low[i],high[i]]
                   for v in [low[i+1],high[i+1]]
                   for w in [low[i+2],high[i+2]])>0
    lo=[(x-10)**2+y for x,y in zip(X,Y2)]
    hi=[(x+10)**2+y for x,y in zip(X,Y2)]
    assert lo==[0,400,400,1360] and hi==[400,1560,1360,1560]
    assert basis(4,lo,hi)==(1,[(0,1,-1,-1)])
    assert len((set(lo)|set(hi))-{0})==3
    stats['locally deficient pin']+=1

def types():
    for A,B,C in product(range(1,12),repeat=3):
        a=A+B+C
        if max(A,B,C)*2>=a:continue
        if a==3:continue
        assert sum(z>=2 for z in (A,B,C))>=2
        assert min(A+B,A+C,B+C)>=3
        if min(A+B,A+C,B+C)==3:
            assert sorted((A,B,C))==[1,2,2]
        for m in range(a,2*a-2):
            b=min(m-a,(2*a-3-m)//2)
            if b<0: continue
            assert 4*b<=m-3
            assert F(m-3-b,2)>=F(3*(m-3),8)
            stats['size checks']+=1
    # Scale beta,gamma by sqrt(3) to avoid any roundoff.
    pairs=set()
    for sign in [-1,1]:
        for other in [-1,1]:
            # gamma=3b/2+3/2 +/-(-1+b)/2 and likewise with -.
            x=(3+sign,-sign+3)
            y=(3-other,-other-3)
            if x[0]==y[0]:
                assert x[1]!=y[1];continue
            b=F(y[1]-x[1],x[0]-y[0])
            pairs.add((b,(x[0]*b+x[1])/2))
    assert pairs=={(3,5),(-3,-5)} and not any((y,x) in pairs for x,y in pairs)

if __name__=="__main__":
    local();types()
    for n in range(3,32):
        for k in ([0,2] if n%2==0 else [1]):
            regular(n,k)
    for _ in range(1200):
        M=rng.randint(2,8)
        body={(rng.randint(1,M),rng.randint(-M,M)) for _ in range(rng.randint(4,15))}
        points=body|{(-x,t) for x,t in body}
        if rng.randrange(2):points.add((0,M+1))
        if rng.randrange(2):points.add((0,-M-1))
        lattice(hull(sorted(points)))
    # Rhombus with vertices (+/-3,0) and (0,+/-sqrt(27)).
    analyse([(3,)],[(9,)],[(0,)],[(27,)],[[0]],[[36]],2,[[36,36]])
    print(dict(stats))
