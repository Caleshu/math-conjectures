"""Independent integer controls for rank-cycles-20261215.md.
Use python3 -B check_rank_cycles.py. No third-party packages.
"""
from collections import Counter,defaultdict
from itertools import combinations,product
from check_middle import hull

stats=Counter()

def obstruction(V,x,y,z,g):
    a,b=V[x]
    c,d=V[y]
    e,f=V[z]
    c-=a;d-=b;e-=a;f-=b
    if c*e+g*d*f>=0:return False
    # Cramer's rule for the circumcenter in homogeneous coordinates.
    K=2*g*(c*f-e*d)
    assert K
    X=g*((c*c+g*d*d)*f-(e*e+g*f*f)*d)+K*a
    Y=c*(e*e+g*f*f)-e*(c*c+g*d*d)+K*b
    return any(K*((u-s)*(Y-K*t)-(v-t)*(X-K*s))<0
               for (s,t),(u,v) in zip(V,V[1:]+V[:1]))

def pack(E):
    # Direct enumeration of disjoint pairs, independent of interval ordering.
    if not E:return 0
    a,b=E[0]
    return max(pack(E[1:]),1+pack([p for p in E if a not in p and b not in p]))

def intervals(D,x):
    n=len(D)
    ans={}
    for y in range(n):
        if y==x:continue
        def f(i):return D[(x+i)%n][y]-D[(x+i)%n][x]
        flag=[i for i in range(n+1) if f(i)<=0]
        l,r=min(flag),max(flag)
        assert flag==list(range(l,r+1))
        # position represented using the two endpoints of its boundary edge,
        # integer vertices by the zero numerator in the second coordinate.
        a=(l,0,1) if f(l)==0 else (l-1,f(l-1),f(l-1)-f(l))
        b=(r,f(r)*(-1),f(r+1)-f(r))
        ans[y]=(a,b)
    # Independent scan of all changes of sign on each edge. Squared-distance
    # differences are affine along that edge. No boundary sampling is used.
    rank=n
    for i in range(n):
        j=(i+1)%n
        s=[d-D[i][x] for d in D[i]]
        t=[d-D[j][x] for d in D[j]]
        rank=min(rank,sum(d>0 for d in s))
        for u,v in zip(s,t):
            if u*v<0:
                k=sum(abs(v)*c+abs(u)*d>0 for c,d in zip(s,t))
                rank=min(rank,k)
    return ans,rank

def earlier(a,b):
    return a[0]<b[0] or a[0]==b[0] and a[1]*b[2]<b[1]*a[2]

def count_cycles(D,p,q,W):
    pars={}
    def root(a):
        while a in pars:a=pars[a]
        return a
    rank=0
    nodes=set()
    for x in W:
        a=(0,D[p][x]); b=(1,D[q][x])
        nodes.update((a,b))
        u,v=root(a),root(b)
        if u==v:rank+=1
        else:pars[u]=v
    return rank,len({root(a) for a in nodes})

def check(V,g=1):
    n=len(V)
    assert n>=3 and V==hull(sorted(V))
    D=[[(x-s)**2+g*(y-t)**2 for x,y in V] for s,t in V]
    ds=[len(set(row))-1 for row in D]
    T=sum(ds)
    E=n*(n-1)//2
    I=sum(k*(k-1)//2 for row in D for k in Counter(row).values())
    h=[]
    obstruct=set()
    forced=set()
    for x in range(n):
        intervals_x,best=intervals(D,x)
        pairs=[]
        for y,z in combinations(intervals_x,2):
            if (y-x)%n<(z-x)%n: y,z=z,y
            # Boundary order x,z,y.
            _,b=intervals_x[z]
            a,_=intervals_x[y]
            bad=obstruction(V,x,y,z,g)
            assert earlier(b,a)==bad
            if bad:
                pairs.append((y,z))
                obstruct.add((x,y,z))
                if b[1]==a[1]==0:forced.add((x,y,z))
        if n<=10:
            assert best==pack(pairs)
        h.append(best)
    H=sum(h)
    pick=set()
    tot=Counter()
    R=[0]*n
    B=[0]*n
    seen={}
    matches=defaultdict(set)
    for p in range(n):
        for lag in range(1,n):
            q=(p+lag)%n
            W=[(p+i)%n for i in range(lag+1,n)]
            r,c=count_cycles(D,p,q,W)
            unmarked=[]
            sm=bm=gm=0
            inside=[]
            for j,x in enumerate(W):
                if abs(D[p][x]-D[q][x])<=D[p][q]:
                    inside.append(x)
                Y=[y for y in W[:j] if D[q][y]==D[q][x]]
                Z=[z for z in W[j+1:] if D[p][z]==D[p][x]]
                if not (Y and Z):
                    unmarked.append(x)
                    continue
                sm+=1
                bm+=min(len(Y),len(Z))
                gm+=len(Y)*len(Z)
                for y,z in product(Y,Z):
                    assert (x,y,z) in obstruct and (x,y,z) not in pick
                    pick.add((x,y,z))
                    if lag==1:
                        assert D[p][y]>D[p][z] and D[q][y]<D[q][z]
                        key=p,y,z
                        assert key not in seen
                        seen[key]=x
                for y,z in zip(Y,Z):
                    a=matches[(lag,x)]
                    assert y not in a and z not in a
                    a.update((y,z))
            assert count_cycles(D,p,q,unmarked)[0]==0
            assert count_cycles(D,p,q,inside)[0]==0
            assert r<=sm<=bm<=gm
            R[lag]+=r
            B[lag]+=bm
            if lag==1:
                tot["c"]+=c-1
                tot["e"]+=int(D[p].count(D[p][q])==1)+int(D[q].count(D[p][q])==1)
                tot["g"]+=gm
                stats["adjacent switches"]+=sm
                stats["cyclic neighboring pairs"]+=int(r>0)
            stats["all ordered pin pairs"]+=1
    assert forced==pick
    for (lag,x),pool in matches.items():assert len(pool)<=2*h[x]
    assert max(B)<=H
    assert R[1]==2*(E-T)+tot["c"]+tot["e"]
    assert len(seen)==tot["g"]<=2*E-I-n
    if H<(1+n%2)*n:assert max(ds)>=n//2
    stats["targets"]+=n
    stats["obstructions"]+=len(obstruct)
    stats["two vertex witnesses"]+=len(forced)
    stats["positive H"]+=int(H>0)
    stats["H at least n"]+=int(H>=n)
    stats["polygons"]+=1
    return h

def central(k):
    from math import lcm
    # Coordinates (X,Y) represent X+i*sqrt(3)*Y, with a common denominator.
    # Use t=j/1000 in (1+t*w)/(1+t*conj(w)), w=exp(i*pi/3).
    v=[(1000000-j*j,2000*j+j*j,1000000+1000*j+j*j) for j in range(k)]
    den=lcm(*(d for a,b,d in v))
    pts=[(0,0)]
    for a,b,d in v:
        for u,t in [(a+b,-a),(a,b),(-b,a+b)]:
            pts.append(((2*u+t)*(den//d),t*(den//d)))
    V=hull(sorted(pts))
    assert len(V)==3*k+1
    before=stats["adjacent switches"]
    h=check(V,3)
    assert h[0]==sum(h)==k-1==stats["adjacent switches"]-before
    print("central",k,"H",sum(h))

if __name__=="__main__":
    grid=list(product(range(4),repeat=2))
    for n in range(3,9):
        for X in combinations(grid,n):
            V=hull(list(X))
            if len(V)==n:check(V)
    for V in [
        [(0,0),(5,0),(7,24),(0,25),(-11,18),(-18,11)],
        [(-2,1),(0,0),(2,1),(24,18),(15,27),(0,30),(-15,27),(-24,18)],
        [(-1,1),(0,0),(1,1),(6,7),(5,8),(0,9),(-5,8),(-6,7)],
        [(i,i*i) for i in range(-4,5)],
        [(i,i*i) for i in range(10)],
        [(i,i*i) for i in range(16)]
    ]:
        print(len(V),check(hull(sorted(V))))
    for k in (2,3,5,8,11):central(k)
    print(dict(stats))
