#!/usr/bin/env python3
"""Rational certificate for MomentWindow.md. Use python3 -B, without -O."""
from fractions import Fraction as Q
from math import factorial, comb
from itertools import combinations, product
from random import Random
from functools import cache
from check_prefix import prefix, direct, tournament
from check_reduction import moments, cut

if not __debug__:
    raise SystemExit("Re-run without -O")

def exp_lo(x,n=30):
    assert x>=0
    s=y=Q(1)
    for i in range(1,n+1):
        y*=x/i
        s+=y
    return s

def exp_hi(x,n=30):
    assert 0<=x<n+2
    return exp_lo(x,n)+x**(n+1)/factorial(n+1)/(1-x/(n+2))

def neg_lo(x):
    # alternating Taylor lower bound for exp(-x)
    assert 0<=x<=3
    s=y=Q(1)
    for i in range(1,16):
        y*=-x/i
        s+=y
    return s

def gauss_bounds():
    # elementary constants
    pl=Q(314,100)
    pu=Q(22,7)
    assert Q(6065,10000)<1/exp_hi(Q(1,2))<1/exp_lo(Q(1,2))<Q(607,1000)
    d=Q(38,100)
    amin=Q(6065,10000)-d*pu/4
    amax=Q(607,1000)-d*pl/4
    assert amin>Q(307,1000) and amax<Q(309,1000)
    assert amin>d*pu/4
    # lower bound on y exp(-y^2/2) >= y - .46 y^2
    for j in range(900,2200):
        assert neg_lo(Q((j+1)**2,2*1000**2)) >= 1-Q(46*j,100*1000)
    # For 0<=z<=1, f=(1+x^2-z^2) exp(-(x-z)^2/2)
    # possible minima at x=-1,1,-z,z-1. For x=-z, z<=1/2.
    for j in range(1000):
        v=Q(j+1,1000)
        u=1-Q(j,1000)
        bound=Q(1214,1000)*u-Q(307,1000)*u*u
        assert (2-v*v)*neg_lo((v+1)**2/2)>bound
        if j<500:
            assert neg_lo(2*v*v)>bound
    for x in [Q(95,100),Q(12,10)]:
        assert x-Q(46,100)*(x*x+Q(11,10))>Q(28,1000)
    # cubic and quartic margins at G>=64, R+lambda<=1.1
    a=pu/2
    assert Q(217,1000)**2>Q(3,64)
    assert amin>d*(a**3*Q(217,2000)+9*a**4/(8*64))
    margin=d*(neg_lo(a*a*Q(11,20))-a**4*Q(11,10)/128)-amax/10
    assert margin>Q(46,1000)
    assert Q(18,1000)+2*Q(7,1000)+Q(1,10000)<margin
    print("normal sign and tilted curvature, 2300 rational intervals passed")

def fourier():
    pl=Q(314,100)
    pu=Q(22,7)
    # Low frequency estimate
    G=64
    N=191
    assert Q(1,20)/(1-Q(6,4)/pl**2)<Q(6,100)
    for w in range(1,100):
        for h in range(1,w+1):
            b=w+h
            assert sum((w+i)**4-i**4 for i in range(1,h+1))==h*w*(b+1)*(b*b-h*w+b)
    # First pair bound for small b.
    assert Q(5,8)<Q(8,10)**2
    assert 4*Q(35*35,N*N)*Q(52,100)<Q(1,5)
    assert exp_hi(Q(1,5))*Q(8,10)<1
    # bt>=2pi. f<=.26 when b>=16. rho>=4, Stirling and I0.
    assert 1/(4*(1-(pu/8)**2/6))<Q(26,100)
    for r,logcost in [(4,Q(323,100)),(12,Q(433,100))]:
        assert exp_lo(logcost)>2*pu*r
        loss=logcost/(2*r)+Q(1,12*r*r)
        assert loss+Q(26,100)**2*r/4<Q(48,100)
        if r==12:assert loss+Q(26,100)<Q(48,100)
    # b>=35 and rho<4.
    assert 5*(1-Q(5,35))>4
    assert Q(35,32)/(pl*(1-(pu/35)**2/6))<Q(4,10)
    assert (Q(4,10)+Q(3,64)/Q(4,10))*exp_hi(Q(52,100))<1
    # High power comparison
    assert (8*pu)**2*Q(17,16)**3<28**2
    assert 28*exp_hi(Q(104,100))<90
    assert Q(15,100)*3<Q(52,100)
    assert 90*Q(1,2)*Q(9,10)>16
    assert 49/pl<16
    assert 4*pl**2/24>Q(52,100)
    # Intervening normal tail integral and final high bound.
    assert Q(566,100)**2>32 and Q(565,100)**2<32
    assert Q(16,10)*6/exp_lo(Q(16),60)<Q(2,10**6)
    assert Q(231,100)**2>Q(G,12)
    for j in [1,2]:
        U=90*G*Q(231,100)
        high=Q(8,10)*U**(j+1)/exp_lo(Q(52*G,100),100)*(
            Q(1,j+1)+1/(Q(15*G,100)-j-1))
        assert high<([0,Q(1,10**6),Q(33,10000)][j])
        low=Q(6,100)*[0,Q(64,10),15][j]/G+Q(3,G*N*N)
        assert high+low+Q(2,10**6)<[0,Q(7,1000),Q(18,1000)][j]
    print("rectangle moments, Fourier constants and tail integrals passed")

def cubic_rhs(T,a,whole):
    n=len(T)
    N=sum(a)
    def sign(i,j):
        return (1 if (T[i]>>j)&1 else -1)
    z=Q(0)
    for i,j,k in combinations(range(n),3):
        if not sign(i,j)==sign(j,k)==sign(k,i):continue
        C=(i,j,k)
        s=a[i]+a[j]+a[k]
        for l in range(n):
            if l in C: continue
            d=sum(a[t]*sign(t,l) for t in C)
            if abs(d)==s: continue
            z+=Q(3*a[i]*a[j]*a[k]*a[l]*d,s*(N if not whole else (s+a[l])))
    return z

def cube():
    rng=Random(618)
    cases=words=polys=0
    for n in range(2,10):
        masks=range(1<<comb(n,2)) if n<=4 else [rng.getrandbits(comb(n,2)) for i in range(100)]
        for j,mask in enumerate(masks):
            T=tournament(n,mask)
            vectors=product((1,2,3),repeat=n) if n<=4 else [
                tuple(rng.randint(1,3 if j<10 else 80) for _ in range(n))]
            for a in vectors:
                N=sum(a)
                mu,V,L=moments(T,a)
                z=w=Q(0)
                for i,x in enumerate(a):
                    _,cv,cl=moments(cut(T,i),a[:i]+a[i+1:])
                    e=sum(y for j,y in enumerate(a) if T[i]>>j&1)-Q(N-x,2)
                    v=Q(N*N-x*x,12)-L+cl
                    z+=x*(e**3-3*e*v)/N
                    w+=x*(L-cl)/N
                assert z==cubic_rhs(T,a,False) and abs(z)<=Q(3*N,2)*w
                if n<=4 or j<10:
                    P=prefix(T,a,0)
                    if n<=4 and max(a)<=2:
                        d,_=direct(T,a)
                        assert P==d
                        words+=sum(P)
                    assert sum((k-mu)**3*x for k,x in enumerate(P))==cubic_rhs(T,a,True)*sum(P)
                    polys+=1
                cases+=1
    print("one-step cubic identities",cases,"full third moments",polys,"direct words",words)

def scale(a):
    N=sum(a)
    D=(N*N-sum(x*x for x in a))//2
    V=Q(N**3-sum(x**3 for x in a),36)+Q(D,12)
    W=N
    m=Q(0)
    for x in sorted(a):
        m+=Q((x-1)*(W-x)*W,12)
        W-=x
    return Q(12,N*N)*m,Q(V,m) if m else None

def test():
    from itertools import permutations
    for a in [(3,5,2,1),(4,4,4,3,1),(2,5,10,2,3,6)]:
        N=sum(a)
        m=scale(a)[0]
        def val(v):
            n=N
            r=0
            for x in v:
                r+=(x-1)*(n-x)*n
                n-=x
            return Q(r,N*N)
        assert m==min(val(v) for v in permutations(a))
    # Applications
    assert (Q(257,2)-Q(1,2))/2==64
    assert 2+Q(1,2*64)<Q(21,10)
    assert Q(386,3)>Q(257,2)
    bound=Q(771,2)/(1-Q(64,65)**2)
    print("no-singleton bound",int(bound))
    for a in [(2,)*195,(3,)*98,(1,)*100+(3,)*300,(1,)*110+(4,)*200,(1,)*60+(10,)*50]:
        G,r=scale(a)
        assert G>=64 and r<=Q(21,10)
        print("profile",[(i,a.count(i)) for i in sorted(set(a))],"G",G,"V/m",r)
    print("applications passed")

if __name__=="__main__":
    gauss_bounds()
    fourier()
    cube()
    test()
    print("PASS")
