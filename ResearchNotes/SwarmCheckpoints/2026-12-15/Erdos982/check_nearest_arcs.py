"""Consistency tests for nearest-arcs and short-classification.
Run /opt/homebrew/bin/python3.10 -B check_nearest_arcs.py
"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
import sympy as s

def algebra():
    D,t,d,h,c,X,Y=s.symbols("D t d h c X Y",real=True)
    g=lambda u,v:u*u+v*v-2*c*u*v
    assert s.expand(g(d+X,h+Y)-g(d,h)-2*X*(d-c*h)-2*Y*(h-c*d)-g(X,Y))==0
    a,b,r,A,B,U=s.symbols("a b r A B U",real=True)
    # A=cos x, B=cos y, U=sin x.
    t_b2=a*a+2*r*a*A-2*r*b*B
    C=A/2-s.sqrt(3)*U/2
    H=A/2+s.sqrt(3)*U/2
    assert s.expand(t_b2-(r*r+a*a+2*r*a*C)+r*r-2*r*a*H+2*r*b*B)==0
    z=s.symbols("z")
    f=4*z*(1-2*z*z)-1
    lo=(s.sqrt(5)-1)/4
    assert s.simplify(f.subs(z,lo))==0 and f.subs(z,s.Rational(1,2))==0
    assert s.diff(f,z,2)==-48*z
    assert s.expand(f+(2*z-1)*(4*z**2+2*z-1))==0
    assert s.simplify(s.cos(2*s.pi/5)-1/(4*s.cos(s.pi/5)))==0
    assert (s.sqrt(13)-1)/2<s.sqrt(2)
    print("quadratic quadrant, equal-radius comparison, endpoint angles OK")

def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def bar(a):return a[0],-a[1]
def scale(a,u):return a[0]*u,a[1]*u
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def n2(a):return dot(a,a)
def d2(a,b):return n2(sub(a,b))
def ray(k,d):
    return F(d*d-k*k,d*d+k*k),F(2*k*d,d*d+k*k)
def chains():
    C=Counter()
    for k in range(1,25):
        e=ray(k,25)
        c,v=e
        W=(c,-v)
        A0,B0=(0,0),(2*c,0)
        h=min(1,2*c)
        for m,l,w in product(range(5),range(5),(5,9,17,30,70,240)):
            if m+l==0:continue
            aa=[mul(e,ray(i,w)) for i in range(1,m+1)]
            bb=[mul(e,ray(i,w+2)) for i in range(1,l+1)]
            u=(aa or [e])[-1]
            t=(bb or [e])[-1]
            if t[0]<=0 or dot(u,e)<=0 or dot(t,e)<=0 or det(bar(u),t)<=0:continue
            A,B=[A0],[B0]
            for b in aa:A.append(sub(A[-1],scale(bar(b),h)))
            for b in bb:B.append(add(B[-1],scale(b,h)))
            P=A[::-1]+[W]+B
            assert all(det(sub(y,x),sub(z,x))>0 for x,y,z in combinations(P,3))
            assert all(d2(x,y)>h*h for i,x in enumerate(A) for j,y in enumerate(B) if i+j>0)
            assert min(d2(W,z) for z in A+B)==1
            assert d2(A[-1],B[-1])>h*h
            for x in P[1:-1]:
                dist=Counter(d2(x,y) for y in P if x!=y)
                assert dist[min(dist)]>=2
            C["chains"]+=1
            if u[0]<0:C["overhanging arm"]+=1
            if c<F(1,2):C["long central edges"]+=1
    print(dict(C))

# Point (x,y) means (x,sqrt(3)y) in the next two functions.
def norm(u):return u[0]*u[0]+3*u[1]*u[1]
def dist(a,b):return norm(sub(a,b))
def times(u,v):return u[0]*v[0]-3*u[1]*v[1],u[0]*v[1]+u[1]*v[0]
def heading(k,d):
    return F(d*d-3*k*k,d*d+3*k*k),F(2*k*d,d*d+3*k*k)
def equilateral():
    A=(0,0)
    B=(1,0)
    W=(F(1,2),F(-1,2))
    E=bar(W)
    C=Counter()
    for i,j in product(range(1,15),range(1,8)):
        X,Y=heading(i,45),heading(j,48)
        if det(times(X,Y),E)<=0:continue
        U,V=times(E,X),times(E,Y)
        assert V[0]>0
        for t in [F(k,128) for k in range(96,166) if k!=128]:
            b=2*(Y[0]-t*X[0])/(t*t-1)
            a=t*b
            if min(a,b)<1:continue
            A2=scale(bar(U),-a)
            B2=add(B,scale(V,b))
            assert dist(W,A2)==dist(W,B2)
            assert dist(B,A2)>b*b
            assert (a-b)<F(1,2)
            assert dist(A,B2)>1+b*b
            C["reverse second class"]+=1
            if a>b:C["longer first arm"]+=1
        if j!=1 or U[0]>=0:continue
        for k in range(5,51,3):
            a=F(k,5)
            A2=scale(bar(U),-a)
            if dist(B,A2)>a*a:continue
            T=sub(A2,B)
            assert det(E,T)>0 and det(T,(-E[0],E[1]))>0
            assert dist(A2,B)>1
            for u in range(1,9):
                e=add(scale(T,u),E)
                f=2*(e[0]*T[0]+3*e[1]*T[1])/norm(e)
                for g in (1,F(11,10)):
                    Z=add(B,scale(e,f*g))
                    assert dist(A2,Z)>=dist(A2,B)
                    assert dist(B,Z)>dist(B,A2)
                    assert dist(W,Z)>dist(W,A2)
                    C["exterior competitors"]+=1
    assert C["longer first arm"] and C["exterior competitors"]
    print(dict(C))

def marktest():
    cnt=Counter()
    for n in range(2,6):
        for gaps in product(range(3),repeat=n-1):
            V=[1]
            for g in gaps:V.append(V[-1]+1+g)
            S=set(V)
            if any(set(range(k,k+4))<=S for k in V):continue
            consecutive=[k for k in V if k+1 in S]
            E=[(k-1,k+1) for k in V]+[(k-1,k+2) for k in consecutive]
            # Separate consecutive pairs of large turns mark candidate bases.
            for r in (1,2):
                for bases in combinations(consecutive,r):
                    if r==2 and bases[1]-bases[0]<3:continue
                    leaves={x for k in bases for x in (k,k+1)}
                    for mask in range(1,1<<len(E)):
                        G={e for i,e in enumerate(E) if mask>>i&1}
                        cnt["raw graphs"]+=1
                        deg=Counter(x for e in G for x in e)
                        if not leaves<=deg.keys():continue
                        if any(deg[k]==1 and k not in leaves for k in deg):continue
                        cnt["degree survivors"]+=1
                        def edges(*xs):
                            return {tuple(sorted([a,b])) for a,b in zip(xs,xs[1:])}
                        cycle=any(edges(k-1,k+1,k+3,k,k+2,k-1)<=G for k in V)
                        path3=any(edges(k,k+2,k-1,k+1)<=G for k in bases)
                        path2=any(edges(k,t,k+1)<=G for k in bases for t in (k-2,k+3))
                        assert cycle or path3 or path2
                        if cycle:cnt["pentagon"]+=1
                        elif path3:cnt["three edges"]+=1
                        else:cnt["two edges"]+=1
    print(dict(cnt))

def link_sizes():
    cnt=0
    for n in range(18,121):
        for k in range(1,n-4):
            l=n-4-k
            if l<3:assert k>2*l+4
            assert k>=4 or l>=11
            if k==2:assert l>=12
            assert k+l>=14 and (k-1)+(l-1)>2*(1+(k>=3))
            cnt+=1
    print("two-base sizes",cnt)
if __name__=="__main__":
    algebra()
    marktest()
    link_sizes()
    equilateral()
    chains()
