"""Dyadic interval and symbolic tests for turn-weight-obstruction-20261215.md.
Run with Python and sympy. Exact, no ordinary floating-point arithmetic.
"""
from math import isqrt
import sympy as S

def algebra():
    t,a,e=S.symbols("t a e")
    r=S.sqrt(3)
    v=lambda x:x*(1-x)
    AB=S.Matrix([t,-e*v(t)])
    BC=S.Matrix([1,0])+S.Matrix([[-1,-r],[r,-1]])*AB/2
    AC=S.Matrix([1-BC[0],BC[1]])
    Q=AB.subs(t,S.Rational(1,2))
    q=lambda p:p.dot(p)
    D0=q(Q)
    H=v(t)*(1+e**2*(S.Rational(1,2)-v(t)))
    G=t*(S.Rational(1,2)-t)-r*e*(3*t/4-t**2/2)-e**2*(v(t)/4+v(t)**2)
    F=q(AB.subs(t,1-a))-q(BC)
    assert S.expand(q(BC)-(1-(1-r*e)*v(t)+e**2*v(t)**2))==0
    assert S.expand(D0-q(AB-Q)-H)==0
    assert S.expand(D0-q(AC-Q)-G)==0
    rhs=(t**2-a**2)/2+r*e*t/4+e**2*(v(t)/4+v(t)**2/2+v(a)**2/2)
    assert S.expand(v(a)-G-rhs+F/2)==0
    return 4

C=2**180
class I:
    __slots__=("l","u")
    def __init__(self,l,u=None):
        self.l=l
        self.u=u if u is not None else l
        assert self.l<=self.u
    def __neg__(self): return I(-self.u,-self.l)
    def __add__(self,o): return I(self.l+o.l,self.u+o.u)
    def __sub__(self,o): return self+(-o)
    def __mul__(self,o):
        z=(self.l*o.l,self.u*o.l,self.l*o.u,self.u*o.u)
        return I(min(z)//C,-((-max(z))//C))

one=I(C)
half=I(C//2)
zero=I(0)
R=isqrt(3*C*C)
r=I(R,R+1)
v=lambda t:t*(one-t)
sq=lambda x:x*x

def solve(t,e):
    target=one-(one-r*e)*v(t)+sq(e*v(t))
    def left(u): return sq(one-u)+sq(e*v(u))
    assert left(zero).l>target.u and left(t).u<target.l
    def bound(upper):
        l,h=0,C//2
        while h-l>1:
            m=(l+h)//2
            f=left(I(m))
            above=f.u>=target.l if upper else f.l>target.u
            if above: l=m
            else: h=m
        return h if upper else l
    a=I(bound(False),bound(True))
    assert 0<a.l<=a.u<t.l and a.u*2<t.l
    return a

def sub(p,q): return (p[0]-q[0],p[1]-q[1])
def det(p,q): return p[0]*q[1]-p[1]*q[0]
def d(p,q):
    a,b=sub(p,q)
    return sq(a)+sq(b)
def separate(levels):
    L=sorted((s.l,s.u) for s in levels)
    end=-1
    count=0
    for l,u in L:
        assert l>0
        if l>end:
            count+=1
            end=u
        else: end=max(end,u)
    return count

def check(m,den):
    e=I(C//den,-(-C//den))
    s=m//2
    a=[half]
    for j in range(s+1):
        a.append(solve(a[-1],e))
    assert 100*a[1].u<14*C
    T=[zero]+a[s-1:0:-1]+[half]+[one-t for t in a[1:s]]
    AB=[(t,-e*v(t)) for t in T]
    BC=[(one-half*t+half*r*e*v(t),half*r*t+half*e*v(t)) for t in T]
    CA=[(half*(one-t)-half*r*e*v(t),half*r*(one-t)+half*e*v(t)) for t in T]
    P=AB+BC+CA
    n=len(P)
    assert n==3*m
    for i,p in enumerate(P):
        j=(i+1)%n
        b=sub(P[j],p)
        for k,q in enumerate(P):
            if k not in (i,j): assert det(b,sub(q,p)).l>0
    for i in range(0,n,m):
        for k,goal in [(i,m+1),(i+s,3*s)]:
            L=[d(P[k],q) for j,q in enumerate(P) if j!=k]
            assert separate(L)==goal
    D0=d(P[s],P[0])
    for j in range(1,s):
        t=a[j]
        G=D0-d(P[s],(half*t-half*r*e*v(t),half*r*t+half*e*v(t)))
        H=lambda u:D0-d(P[s],(u,-e*v(u)))
        assert H(a[j+1]).l>G.u and G.l>H(a[j+2]).u
    # Upper bound via arctan(e)<e and pi>3.
    assert 2*(m+1)*den+2*(2*m-2)<(3*m-1)*den
    return n*(n-2)
if __name__=="__main__":
    print("symbolic identities",algebra())
    cases=[(m,max(100,m*m)*h) for m in [4,6,8,10,12,16,24,32,42,56] for h in (1,13)]
    print("strict polygon cases",len(cases),"orientations",sum(check(*c) for c in cases))
