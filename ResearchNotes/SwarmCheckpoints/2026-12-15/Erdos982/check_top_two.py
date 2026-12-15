"""Independent controls for top-two-20261215.md.  Standard library only."""
from collections import Counter
from itertools import combinations, product
from check_middle import hull
from check_average import alternating
from exact_polygon import RealRoot, poly, verify, add, sub

stats=Counter()

def run(D):
    """D is an exact symmetric squared-distance table in positive cyclic order."""
    n=len(D)
    vals=sorted({d for row in D for d in row if d>0},reverse=True)
    stats['polygons']+=1
    if len(vals)<2:
        return
    M,r=vals[:2]
    A=[i for i in range(n) if M in D[i]]
    Aset=set(A)
    B={i for i in range(n) if i not in Aset and r in D[i]}
    V=Aset|B
    E=lambda d:sum(row.count(d) for row in D)//2
    e,f=E(M),E(r)
    a,b=len(A),len(B)
    Ar={i for i in A if r in D[i]}
    eAA=sum(D[i][j]==r for i,j in combinations(A,2))
    assert e<=a and e+f<=a+len(Ar)+b
    stats["equality"]+=int(e+f==a+len(Ar)+b)
    stats["overfull r"]+=int(f>len(Ar)+b)
    if f>len(Ar)+b:
        stats["excess r"]+=f-len(Ar)-b

    row=lambda i:[j for j in range(i+1,i+a) if D[A[i%a]][A[j%a]]==M]
    gap=lambda i:[x%n for x in range(A[i%a]+1,A[(i+1)%a]+(n if (i+1)%a==0 else 0)) if x%n in B]
    l=lambda i:min(row(i))
    h=lambda i:max(row(i))
    N=lambda v:{x for x in V if D[v][x]==r}
    seen=set()
    spent=set()
    Bcovered=set()
    free={i for i in range(a) if h(i)<l(i+1)}
    assert len(free)==2*(a-e)
    for i in range(a):
        assert row(i)==list(range(l(i),h(i)+1))
        assert 0<=l(i+1)-h(i)<=1
        assert N(A[i])&Aset <= {A[(l(i)-1)%a],A[(h(i)+1)%a]}
        if i not in free:
            for u in gap(i):
                assert N(u)=={A[h(i)%a]}
                Bcovered.add(u)
    for i in sorted(free):
        if i in seen:
            continue
        j=h(i)%a
        assert j!=i and j in free and h(j)%a==i
        seen.update((i,j))
        p,q,z,y=A[i],A[(i+1)%a],A[j],A[(j+1)%a]
        W,X=gap(i),gap(j)
        assert not (set(W+X)&Bcovered)
        Bcovered.update(W+X)
        for u in W:
            assert N(u)<=set(X+[z,y])
        for v in X:
            assert N(v)<=set(W+[p,q])
        hpair=sum(D[u][v]==r for u in W for v in X)
        fpair=sum(len(N(v)) for v in W+X)-hpair
        supply=[]
        for u,v in [(p,y),(z,q)]:
            assert D[u][v]<=r
            if D[u][v]<r:
                if u in Ar:supply.append((u,1))
                if v in Ar:supply.append((v,-1))
        assert len(set(supply))==len(supply)
        assert not set(supply)&spent
        spent.update(supply)
        excess=fpair-len(W+X)
        assert 2*excess<=2+len(supply)
        stats["paired gaps"]+=1
        stats["collapsed sides"]+=int(q==z)+int(p==y)
        stats["interior pairs"]+=int(hpair>0)
        stats["max gap excess"]=max(stats["max gap excess"],excess)
    assert seen==free and Bcovered==B
    assert len(spent)<=2*(len(Ar)-eAA)

def planar(H,hexagonal=False):
    V=hull(sorted(H))
    if len(V)!=len(H):
        return
    def length(i,j):
        x,y=V[i]
        a,b=V[j]
        return (x-a)**2+(y-b)**2+int(hexagonal)*(x-a)*(y-b)
    run([[length(i,j) for j in range(len(H))]for i in range(len(H))])

def alternating_model(d):
    data=alternating(d)
    verify(data)
    F=RealRoot(data["polynomial"],data["interval"])
    V=[[poly(c) for c in v] for v in data["vertices"]]
    def length(p,q):
        x,y=[sub(a,b) for a,b in zip(p,q)]
        return add(F.product(x,x),F.product(y,y))
    values={length(p,q) for p,q in combinations(V,2)}
    ranks={z:1+sum(F.sign(sub(z,t))>0 for t in values) for z in values}
    ranks[()]=0
    run([[ranks[length(p,q)] for q in V]for p in V])

def geometry():
    grid=list(product(range(4),repeat=2))
    for n in range(3,9):
        for pts in combinations(grid,n):
            planar(pts)
            planar(pts,True)
    for N in range(5,12):
        for n in range(3,N+1):
            for V in combinations(range(N),n):
                run([[min((i-j)%N,(j-i)%N) for i in V] for j in V])
    # Equal sides in a triangular-lattice rhombus and a four-attachment gap.
    planar([(0,0),(1,0),(1,1),(0,1)],True)
    planar([(1,-5),(0,0),(1,5),(12,5),(13,0),(12,-5)])
    for d in (5,6,7,8,9,10):
        alternating_model(d)
    print("geometry",dict(stats),flush=True)

# The next test is independent of actual metric examples. It uses Boolean
# interior matrices and checks only order, the local effect of an r side,
# and the two-bridge prohibition. It includes empty gaps.

def chains(s,t,last=(1,1),start=True):
    yield ()
    for i in range(last[0],s+1):
        for j in range(last[1],t+1):
            if not start and (i,j)==last:
                continue
            for tail in chains(s,t,(i,j),False):
                yield ((i,j),)+tail

def stubs(s,A):
    # ordered attachment to outside labels 0 and max, already having
    # interior neighbours exactly in the rows of A.
    if A:
        i,j=min(A),max(A)
        if not all(k in A for k in range(i,j+1)):
            return
        for left in [i-1,i]:
            for right in [j,j+1]:
                yield set(range(1,left+1)),set(range(right,s+1))
    else:
        for i in range(s+1):
            yield set(range(1,i+1)),set(range(i+1,s+1))
            if i:
                yield set(range(1,i+1)),set(range(i,s+1))

def abstract(maxsize=5):
    results=Counter()
    for s,t in product(range(maxsize+1),repeat=2):
        for E in chains(s,t):
            U={i for i,j in E}
            V={j for i,j in E}
            for (Z,Y),(P,Q) in product(stubs(s,U),stubs(t,V)):
                for a,b in product((0,1),repeat=2):
                    if a and (U&Y or V&P):
                        continue
                    if b and (U&Z or V&Q):
                        continue
                    if a and b and Z&Y and P&Q:
                        continue
                    d=(not a)*(bool(P)+bool(Y))+(not b)*(bool(Q)+bool(Z))
                    f=len(E)+sum(map(len,(P,Q,Z,Y)))
                    slack=2+d-2*(f-s-t)
                    assert slack>=0,(s,t,E,P,Q,Z,Y,a,b,d)
                    results[(bool(E),slack)]+=1
    print("ordered incidences",sum(results.values()),"by interior status and slack",sorted(results.items()))

if __name__=="__main__":
    geometry()
    abstract()
