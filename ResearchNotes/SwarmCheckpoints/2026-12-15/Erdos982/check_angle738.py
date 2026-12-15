"""Rational checks for angle738-20261215.md and sample tests of the counting steps."""
from fractions import Fraction as F
from math import factorial
from itertools import combinations
from collections import Counter

def atan_box(q,n=12):
    # n even
    assert n%2==0
    a=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    return a,a+F(1,(2*n+1)*q**(2*n+1))
a,b=atan_box(5)
c,d=atan_box(239)
# pi = 16 atan(1/5) - 4 atan(1/239)
# tan(4 atan(1/5)) = 120/119, subtraction gives 1 in (0,pi/2).
assert (F(120,119)-F(1,239))/(1+F(120,119*239))==1
lo,hi=F('3.14159265'),F('3.14159266')
assert lo<16*a-4*d<16*b-4*c<hi
def sin_deg(x):
    y=F(str(x))/180
    assert 0<=y<=F(1,2)
    def partial(z,n):
        return sum((-1)**k*z**(2*k+1)/factorial(2*k+1) for k in range(n))
    return partial(y*lo,10),partial(y*hi,11)
def sl(x):return sin_deg(x)[0]
def su(x):return sin_deg(x)[1]
def cl(x):return sl(90-F(str(x)))
def cu(x):return su(90-F(str(x)))
def test_constants():
    assert 4*cu(69.3)**2 < F('0.51')
    assert sl(32.4)>F('0.53')
    assert 2*cu(69.3)<F('0.71')
    assert 71*su(4.5)/29 < sl(11.5)/cu(11.5)
    assert 4*cl(73.8)*cl(55.35)*cl(20.7)>F('0.59')
    assert 2*sl(3.5)*cl(44.9)>su(4.5)
    assert 151*cl(48.4)>100
    assert sl(7.15)>2*su(3.4)
    assert F('1.51')*F('4.5')<F('6.8')
    assert 3*F('57.6')+F('6.8')<180
    print("angle inequalities passed")

test_constants()

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def circle(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def gen(b,c,d,e,k):
    x,p=(F(0),F(0)),(F(1),F(0))
    y=add(p,circle(-b))
    z=add(p,circle(c))
    w=mul(y,add(p,circle(d)))
    v=mul(z,add(p,circle(-e)))
    height=[F(j*abs(j)*(3 if j<0 else 2),500000) for j in range(-(k//2),k-k//2)]
    return [x,y,w]+[circle(t) for t in height]+[v,z]
def exact(V):
    n=len(V)
    for i,j,l in combinations(range(n),3):
        assert det(sub(V[j],V[i]),sub(V[l],V[i]))>0
    D=[[dot(sub(z,w),sub(z,w)) for w in V] for z in V]
    T=0;sing=set();first=set();blocked=set()
    cap=cu(73.8)
    mids=[]
    for i in range(n):
        L={}
        for j in range(1,n):
            a=(i+j)%n
            L.setdefault(D[i][a],[]).append(a)
        T+=len(L)
        for r,C in L.items():
            if len(C)==1:sing.add((i,C[0]))
            for j,l in combinations(C,2):
                assert dot(sub(V[j],V[i]),sub(V[l],V[i]))>cap*r,(i,j,l)
            for a,b,c in zip(C,C[1:],C[2:]):mids.append((i,b,a,c))
    assert 2*T>=n*(n-1)
    assert len(sing)-len(mids)==2*T-n*(n-1)
    for p,x,y,z in mids:
        send=[(u,x) for u in (y,z) if (u,x) in sing]
        if send:
            assert not set(send)&first
            first.add(send[0])
        else:
            blocked.add((x,D[p][x]))
            assert all(D[p][i]!=D[x][i] for i in range(n))
    assert len(blocked)==1
    for x,r in blocked:
        assert x==0 and r==1
        C=[p for p in range(n) if D[x][p]==r]
        for a,b in combinations(C,2):
            assert (a,b) in sing and (b,a) in sing
            assert dot(sub(V[a],V[x]),sub(V[b],V[x]))>cu(6.8)*r
        assert sum((i,j) in sing-first for i in C for j in C if i!=j)>=len(C) or len(C)==1
    assert len(C)==n-5
    return len(C)
stats=Counter()
for n in (1,2,3,5,8,13):
    for j in range(9):
        V=gen(F(3100+j,1000),F(3090-j,1000),F(1350+j,1000),F(1360+j,1000),n)
        stats[exact(V)]+=1
print("blocked classes",stats)
