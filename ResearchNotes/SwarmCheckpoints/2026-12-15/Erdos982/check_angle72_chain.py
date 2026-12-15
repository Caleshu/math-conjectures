"""Check the germs in angle72-chain-20261215.md. Standard Python, no floats."""
from math import isqrt
from itertools import combinations
from collections import Counter

B=10**26
class I:
    # Closed interval with scaled integer endpoints.
    def __init__(self,l,h):
        assert l<=h
        self.l=l;self.h=h
    def __neg__(x):return I(-x.h,-x.l)
    def __add__(x,y):return I(x.l+y.l,x.h+y.h)
    def __sub__(x,y):return x+(-y)
    def __mul__(x,y):
        vals=[u*v for u in (x.l,x.h) for v in (y.l,y.h)]
        return I(min(vals)//B,-((-max(vals))//B))
    def inv(x):
        assert x.l>0
        return I((B*B)//x.h,-((-B*B)//x.l))
    def sqrt(x):
        assert x.l>0
        return I(isqrt(x.l*B),isqrt(x.h*B)+1)
    def nz(x):return x.l>0 or x.h<0
def point(a):
    return I(B*a,B*a)
class J:
    def __init__(self,v,d):
        self.v=v;self.d=d
    def __neg__(a):return J(-a.v,-a.d)
    def __add__(a,b):return J(a.v+b.v,a.d+b.d)
    def __sub__(a,b):return a+(-b)
    def __mul__(a,b):return J(a.v*b.v,a.v*b.d+a.d*b.v)
    def inv(a):
        r=a.v.inv()
        return J(r,-(a.d*r*r))
    def __truediv__(a,b):return a*b.inv()
    def sqrt(a):
        v=a.v.sqrt()
        return J(v,a.d*(v+v).inv())

def C(a):return J(point(a),point(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def conj(a):return a[0],-a[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def prod(a,b):return dot(conj(a),b),det(conj(a),b)
def mul(a,k):return a[0]*k,a[1]*k
def rot(k):return ONE,s*k  # germ at zero of (cos(ks),sin(ks))

s=J(point(0),point(1))
ZERO,ONE,TWO=C(0),C(1),C(2)
c36=(ONE+C(5).sqrt())/C(4)
s36=(ONE-c36*c36).sqrt()
c72=TWO*c36*c36-ONE
s72=TWO*c36*s36
c30=C(3).sqrt()/TWO
s30=ONE/TWO
R0=s36/(s36*c30+c36*s30)
p=(ONE,ZERO)
x=(ZERO,ZERO)
y=add(p,prod((-c36,-s36),rot(C(-4))))
z=add(p,prod((-c36,s36),rot(C(2))))
w=prod(y,add(p,prod((-c72,s72),rot(C(-40)))))
v=prod(z,add(p,prod((-c72,-s72),rot(C(36)))))
R=R0+C(24)*s
r=prod((c30,-s30),rot(ONE/C(5)))
t=prod((c30,s30),rot(ONE/C(5)))
k=mul(r,R)
l=mul(t,R)
def ext(w,r,sign):
    a,b=prod(w,conj(r))
    d=a-R/TWO
    H=dot(w,w)-d*d
    assert H.v.l>0
    return prod(r,(R/TWO,b+C(sign)*H.sqrt()))
a=ext(w,r,-1)
f=ext(v,t,1)
V=[x,a,y,k,w,p,v,l,z,f]
N=range(10)
linearised={tuple(row) for L in ((2,3,4,5),(5,6,7,8)) for row in combinations(L,3)}
expected={
    0:(3,7),1:(0,3),2:(0,4),3:(0,7),4:(0,1),
    5:(0,2,8),6:(0,9),7:(0,3),8:(0,6),9:(0,7)
}
boundary={(2,0,4),(8,0,6),(5,2,8)}
stats=Counter()
for i,j,h in combinations(N,3):
    A=det(sub(V[j],V[i]),sub(V[h],V[i]))
    if (i,j,h) in linearised:
        # Exact zero value proved by collinearity in the note.
        assert not A.v.nz() and A.d.l>0
        stats['positive first derivative']+=1
    else:
        assert A.v.l>0
        stats['positive at zero']+=1
for i in N:
    for j,h in combinations([u for u in N if u!=i],2):
        U,W=sub(V[j],V[i]),sub(V[h],V[i])
        Q=dot(U,U)-dot(W,W)
        if j in expected[i] and h in expected[i]:
            # The identities themselves follow algebraically from the formulae.
            assert not Q.v.nz() and not Q.d.nz()
            F=dot(U,W)-c72*dot(U,U)
            if (i,j,h) in boundary:
                assert not F.v.nz()
                stats['72 at zero']+=1
            else:
                assert F.v.l>0
                stats['below 72 at zero']+=1
        else:
            assert Q.v.nz() or Q.d.nz(),(i,j,h)
            stats['unequal by value' if Q.v.nz() else 'unequal by derivative']+=1
print(dict(stats))
