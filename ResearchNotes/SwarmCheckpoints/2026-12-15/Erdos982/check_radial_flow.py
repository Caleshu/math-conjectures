"""Exact controls for radial-flow-20261215.md and radial-anchor-20261215.md."""
from collections import Counter,defaultdict
from itertools import product,combinations
from fractions import Fraction as Q
from math import gcd
from check_middle import hull
stats=Counter()

def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cr(a,b):return a[0]*b[1]-a[1]*b[0]
def norm(a):return dot(a,a)

def radial(P,g):
    n=len(P); zero=(0,0)
    assert len(hull(sorted(P)))==n
    v=[(r*x,r*y) for (x,y),r in zip(P,g)]
    T=Counter();inside=Counter();charge=Counter();single=set()
    def group(i,j):
        if P[i]==zero:return g[j]
        if P[j]==zero:return g[i]
        if g[i]==g[j]:return g[i]
        return None
    for i in range(n):
        parts=defaultdict(list)
        for j in range(n):
            if i==j:continue
            a=sub(P[i],P[j]);b=sub(v[i],v[j])
            # Refine by the three coefficients. Every retained tie persists.
            parts[(norm(a),2*dot(a,b),norm(b))].append(j)
            inside[group(i,j)]+=1
        for S in parts.values():
            x=S[0];C=group(i,x)
            T[C]+=1
            assert all(group(i,y)==C for y in S)
            if C is not None:continue
            m=len(S);stats['class '+str(m)]+=1
            assert m<=4
            if m==1:single.add((i,x))
            pairs=0
            for j,k in combinations(S,2):
                a,b,c=P[i],P[j],P[k]
                assert dot(a,b)**2*norm(c)==dot(a,c)**2*norm(b)
                if not cr(b,c):
                    if g[j]==g[k]:assert dot(a,b)==0
                    if m>2:
                        assert g[j]!=g[k]
                        charge[j,k]+=1
                        pairs+=1
            assert pairs==max(0,m-2)
    assert all(d<=2 and (j,k) in single and (k,j) in single for (j,k),d in charge.items())
    assert 2*T[None]>=inside[None]
    stats['rate partitions']+=1

def geometry():
    for x,y in [(1,2),(1,3),(2,3),(3,4),(4,5)]:
        # Two radial lines with opposite distances on both lines.
        for b in range(1,5):
            a=2*x*x+b
            if a>=x*x+y*y:continue
            C=(x*x+y*y,0)
            p=(Q(a),Q(a*y,x));q=(-Q(b),-Q(b*y,x))
            A=[C,p,(p[0],-p[1]),q,(q[0],-q[1])]
            for r in [1,-2]:
                g=[0,b*r,b*r,a*r,a*r]
                radial(A,g)
                radial(A[:-1],g[:-1])
    par=[(5,0),(4,3),(3,4),(0,5),(-3,4),(-4,3),(-5,0),(0,-5)]
    for P in [par[:5]+[(0,0)],par[:6],par]:
        m=len(P)
        for g in product([-1,0,1],repeat=m-1):
            radial(P,(0,)+g)

def angular():
    # Directions in an arbitrary open half-plane, exponents modulo N.
    # Generate by the two actual reflections before placing representatives.
    for N in range(4,49):
        for a in range(1,N):
            T=N//gcd(a,N)
            assert T>=2
            for shift in range(1,min(7,N)):
                # Half unit displacement of the cut avoids angular boundary points.
                x=shift-1
                H={(x+j*a)%N for j in range(T)}
                J={(-y)%N for y in H}
                if H&J:continue
                assert len(H)==len(J)
                assert all(-y%N in J and (a-y)%N in J for y in H)
                for cut in [0,shift-1,N//3]:
                    f=lambda y:(y-cut)%N
                    A,B=sorted(map(f,H)),sorted(map(f,J))
                    if A[0]>B[0]:A,B=B,A
                    assert all(A[j]<B[j] and (j+1==T or B[j]<A[j+1]) for j in range(T))
                    # Rescale, putting tau=1 and the common direction at 0.
                    R=Q(2*T,N)
                    mid=Q(A[0]+B[-1],2)
                    S=sorted((y-mid)*R for y in A+B)
                    delta=S[0]+T
                    assert 0<delta<1
                    assert S==[u for j in range(T)
                               for u in [-T+2*j+delta,-T+2*(j+1)-delta]]
                    for P in [0,Q(a,2)]:
                        p=(P-cut-mid)*R
                        assert p.denominator==1
                        v=(int(p)+T)%(2*T)-T
                        if v==-T: continue
                        pos=T+v
                        l,r=S[pos-1:pos+1]
                        assert l<v<r and v-l==r-v<1
                    stats['grid placements']+=1
    # Independent check of where a candidate pin can sit in the gaps.
    for h in range(2,25):
        for d in [Q(1,100),Q(1,3),Q(1,2),Q(9,10)]:
            for p,q in combinations(range(-h,0),2):
                S=[u for j in range(h) for u in [-h+2*j+d,-h+2*(j+1)-d]]
                def flip(u,s):return (2*u-s+h)%(2*h)-h
                # The component generated must be one cycle.
                if gcd(h,q-p)!=1:continue
                orbit=set()
                w=S[0]
                for _ in range(h):
                    orbit.add(w)
                    w=flip(p,w)
                    orbit.add(w)
                    w=flip(q,w)
                assert w==S[0]
                assert orbit==set(S)
                if p>-h:
                    a,b=S[h+p-1:h+p+1]
                    assert -h<a<p<b<q and flip(p,a)==b
                else:
                    assert all(flip(p,x)==-x for x in S)
                    if q<=-2:
                        assert -q-d>1
                    else:
                        assert Q(q-p,2*h)>=Q(1,4)
                        assert S[-1]==h-d and all(abs(x-q)<S[-1]-q for x in S[:-1])
                stats['two-pin cycles']+=1

if __name__=='__main__':
    geometry()
    angular()
    assert stats['class 3'] and stats['class 4']
    print(dict(sorted(stats.items())))
