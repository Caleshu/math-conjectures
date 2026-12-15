"""Rational enclosures for the small cases of angular-odd-fibres-20261215.md.
Run as python3 -B check_odd_geometry.py alongside check_odd_shapes.py.
"""
from math import isqrt
from functools import lru_cache
from collections import Counter
from check_odd_shapes import small_shapes
Q=10**65
class I:
    """Closed scaled integer interval. All operations round outwards."""
    __slots__=('lo','hi')
    def __init__(self,l,h=None):
        if h is None:l,h=l*Q,l*Q
        assert isinstance(l,int) and isinstance(h,int) and l<=h
        self.lo,self.hi=l,h
    def __add__(x,y):
        y=iv(y)
        return I(x.lo+y.lo,x.hi+y.hi)
    __radd__=__add__
    def __neg__(x):return I(-x.hi,-x.lo)
    def __sub__(x,y):return x+-iv(y)
    def __rsub__(x,y):return iv(y)+-x
    def __mul__(x,y):
        y=iv(y)
        s=(x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi)
        return I(min(s)//Q,-((-max(s))//Q))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=iv(y)
        assert y.hi<0 or 0<y.lo
        return x*I(Q*Q//y.hi,-((-Q*Q)//y.lo))
    def __pow__(x,n):
        assert n==2
        return x*x
    def sqrt(x):
        assert 0<=x.lo
        return I(isqrt(Q*x.lo),isqrt(Q*x.hi)+1)
    def nz(x):return x.lo>0 or x.hi<0
    def __repr__(x):return '[%d,%d]/Q'%(x.lo,x.hi)
def iv(x):return x if isinstance(x,I) else I(x)
def lowercap(vals):
    a=list(vals)
    return I(min(x.lo for x in a),min(x.hi for x in a))
def uppercap(vals):
    a=list(vals)
    return I(max(x.lo for x in a),max(x.hi for x in a))
def arctan_inv(y):
    a=sum(I((-1)**j)/((2*j+1)*y**(2*j+1)) for j in range(60))
    return a+I(-1,1) # 1/(121*5**121) < 1/Q
PI=16*arctan_inv(5)-4*arctan_inv(239)
@lru_cache(None)
def trig(n,j):
    # cos(j*pi/(2n))
    j=j%(4*n)
    if j>2*n:return trig(n,4*n-j)
    if j>n:return -trig(n,2*n-j)
    if j==n:return I(0)
    if j==0:return I(1)
    z=PI*j/(2*n)
    t=s=I(1)
    for u in range(1,46):
        t=-t*z*z/((2*u)*(2*u-1))
        s=s+t
    return s+I(-1,1) # (pi/2)^92 / 92! < 1/Q
def solve(mat,rhs):
    n=len(mat)
    b=[list(map(iv,row))+[iv(y)] for row,y in zip(mat,rhs)]
    for j in range(n):
        t=next(i for i in range(j,n) if b[i][j].nz())
        b[j],b[t]=b[t],b[j]
        b[j]=[x/b[j][j] for x in b[j]]
        for i in range(n):
            if i!=j:b[i]=[x-b[i][j]*y for x,y in zip(b[i],b[j])]
    return [row[-1] for row in b]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def inspect(n,K):
    key=n,K
    N=2*n
    K=set(2*p for p in K)
    k=len(K)
    def count(i):
        return sum(j!=i and (i-j)*2%N!=0 and (2*i-j)%N in K for j in K)//2
    S={p for p in K if count(p)==(k-3)//2}
    assert all(count(p)>=(k-3)//2 for p in K)
    if not S:return 'regular'
    T={p for p in range(N) if p not in K and count(p)>=(k-1)//2}
    def cos(j):return trig(n,(2*j)%(4*n))
    def sin(j):return trig(n,(n-2*j)%(4*n))
    def cap(c):return (c+(c*c+3).sqrt())**2-1
    G=max(min((p-q)%N for q in S if q!=p) for p in S)
    assert G%2==0
    D=cap(-cos(G//2))
    edges=[(q,min((p-q)%N for p in K if p!=q)) for q in K]
    cs=[(cap(cos(j)),uppercap([cap(cos(j)),cap(cos(j+1))])) for j in range(N)]
    @lru_cache(None)
    def capinterval(j,w=1):
        vals=[cs[(j-q)%N][w] for q in S]
        for q,g in edges:
            if (j-q)%N<g or g>=n:continue
            c=lowercap([cos(j-q-g//2),cos(j+w-q-g//2)])
            if c.lo>0:vals.append((cos(g//2)/c)**2-1)
        return lowercap(vals)
    J=[capinterval(j) for j in range(N)]
    D=lowercap([D,uppercap(J)])
    def L(alpha,tau):
        assert tau%2==0
        return 4*cos(tau//2)*(cos(tau//2)-cos(alpha+tau//2))
    out={}
    for p in sorted(S):
        def ray(orient):
            return {(orient*(q-p))%N for q in K if q!=p}
        levels=set()
        for orient in (-1,1):
            A=ray(orient)
            for alpha in range(1,n+1):
                if (N-alpha)%N not in A and alpha not in A:continue
                tau=min((j for j in A if j>alpha),default=N)
                bound=L(alpha,tau) if alpha in A and tau<n else I(0)
                if D.hi<bound.lo:continue
                for step in range(alpha-1,-1,-1):
                    j=(p+orient*step-(orient<0))%N
                    M=lowercap([J[j],D])
                    if M.hi<bound.lo:continue
                    if (M+2*cos(alpha)-2*(1+M).sqrt()*cos(step+1)).hi>=0:
                        levels.add(alpha);break
        pairs=set()
        for beta in range(1,n):
            if (p-beta)%N not in T or (p+beta)%N not in T or 2*beta==n:continue
            M=lowercap([D,capinterval((p+beta)%N,0),capinterval((p-beta)%N,0)])
            for orient in (-1,1):
                tau=min((j for j in ray(orient) if j>beta),default=N)
                if tau<n and (M+2*cos(tau)-2*(1+M).sqrt()*cos(beta)).hi<0:
                    if min(L(beta,tau).lo,(4*sin(tau)**2).lo)>M.hi:continue
                pairs.add(beta)
        out[p]=(sorted(levels),sorted(pairs))
    for p,(x,y) in out.items():
        if (p+n)%N in out:y[:]=[b for b in y if n-b in out[(p+n)%N][1]]
    if any(len(x)+len(y)<3 for x,y in out.values()):return 'capacity'
    pin=[p for p,(x,y) in out.items() if len(x)==3 and not y]
    f=lambda j:2-2*cos(j)
    row=lambda p:[I(1),cos(p),sin(p),cos(2*p),sin(2*p)]
    U=[sum(f(j) for j in out[p][0]) for p in pin]
    V=[sum(f(j)**2 for j in out[p][0]) for p in pin]
    if len(pin)>=3:
        c=solve([row(p)[:3] for p in pin[:3]],U[:3])
        t=c[0]-6
        if any((dot(row(p),c)-v).nz() for p,v in zip(pin,U)):return 'first'
        if t.hi<0:return 'negative'
    if len(pin)>=5:
        h=solve([row(p) for p in pin[:5]],V[:5])
        if (h[0]-18-6*t).hi<0:return 'second'
    if k==3:
        assert key in ((4,(0,1,2)),(5,(0,1,3)),(7,(0,1,5)))
        if n==7:assert out[0][1]==[6]
        return 'triangle'
    if k==7:
        assert key==(18,(2,4,6,10,12,14,16))
        assert pin==[20,24,28,32]
        assert U and [out[p][0] for p in pin]==[[4,12,16],[8,12,16],[8,12,16],[4,12,16]]
        return 'zero by roots'
    assert k==5
    p0,=K-S
    pairs=[j for j in range(1,n) if (p0-j)%N in T and (p0+j)%N in T and 2*j!=n]
    if len(pin)==4:
        levels={min((q-p0)%N,(p0-q)%N) for q in K-{p0}}
        assert len(levels)==2
        w=dot(row(p0),c)-sum(f(j) for j in levels)
        M=[row(p) for p in pin+[p0]]
        v0=sum(f(j)**2 for j in levels)+w*w
        h=solve(M,V+[v0])
        if not pairs:
            assert w.hi<0 or (h[0]-18-6*t).hi<0
            return 'fifth'
        assert n in (6,7) and K=={0,2,4,6,8}
        assert pairs==[1,n-1] and p0==4
        assert all(out[p]==([2,4,6],[]) for p in pin)
        lam=solve(M,[0,0,0,0,1])[0]
        assert lam.lo>0
        diff=(18+6*t-h[0])/lam
        if n==6:assert diff.lo>11*Q
        if n==7:assert diff.lo>38*Q//10 and f(6).lo>38*Q//10
        return 'consecutive'
    assert key==(7,(0,1,2,4,5))
    assert S=={0,4,8,10} and pin==[8,10] and p0==2
    assert out[0][1]==out[4][1]==[5] and pairs==[3,4]
    a,b=cos(2),cos(6)
    A=(I(1)/2+a*b)/((1-a)*(1-b))
    B=(I(1)/2+b)/((a-1)*(a-b))
    C=-b/(a-b)
    assert -87*Q//1000<A.lo and A.hi<0
    assert 698*Q//1000<B.lo and B.hi<699*Q//1000
    assert 590*Q//1000<C.lo and C.hi<592*Q//1000
    assert f(5).lo>324*Q//100 and f(5).hi<325*Q//100
    assert (f(2)**2+f(6)**2+f(3)**2).lo>16*Q
    return 'split'

if __name__=='__main__':
    assert [inspect(n,(0,1,n-2)) for n in (4,5,7)]==['triangle']*3
    print(Counter(inspect(n,K) for n,K in small_shapes()))
