#!/usr/bin/env python3
"""Rational certificate for the giant-letter comparison, Python 3.9+.
Run without -O. No data files or third-party packages."""
from fractions import Fraction as Q
from math import factorial, perm, comb, isqrt
from functools import lru_cache
if not __debug__:
    raise SystemExit("Run without -O")

B=64
eta=Q(1,B)
alpha=Q(3,8)
kappa=Q(4,5)       # sqrt(2/pi) upper bound
root2pi=Q(251,100) # sqrt(2*pi) upper bound
pi_up=Q(63,20)
cut=Q(309,100)
z=Q(66,100)
beta=Q(1,2*B)
def root(x):
    """Lower and upper rational endpoints."""
    D=10**9
    lo=isqrt(int(x*D**2))
    return Q(lo,D), Q(lo+1,D)
def show(x):
    # For display only.
    return f"{float(x):.7f}"

@lru_cache(None)
def cycles(m):
    """Numbers of permutations by (cycle deficit, fixed points)."""
    if m==0: return {(0,0):1}
    t={}
    for l in range(1,m+1):
        for (d,f),v in cycles(m-l).items():
            key=(d+l-1,f+(l==1))
            t[key]=t.get(key,0)+perm(m-1,l-1)*v
    assert sum(t.values())==factorial(m)
    return t

def small_error(m,j,M,smooth4=False):
    err=0
    for k in range(m+1):
        for (d,f),v in cycles(m-k).items():
            if k==0 and d==0: continue
            u=min(j+1,f+int(f<m-k))
            b=2**(j-1)
            if smooth4 and (k,d,f)==(0,2,0):
                assert (m,j,v)==(4,2,3)
                u,b=2,1
            exponent=k+d+u-j-1
            assert exponent>=1
            err+=Q(b*perm(m,k)*v,M**exponent)
    return err

def bernstein_lower(m,j,x,y):
    """Lower bound for -f_m^(j) on one interval between knots."""
    a=m-j-1
    lower=None
    for l in range(m+1):
        assert not x < l-Q(m,2) < y
    for r in range(a+1):
        # Bernstein coefficient at r for a shifted a-th power.
        coeff=0
        for l in range(m+1):
            b=Q(m,2)-l
            if x+b>=0:
                coeff-=(-1)**l*comb(m,l)*(x+b)**(a-r)*(y+b)**r
        coeff/=Q(factorial(a))
        lower=coeff if lower is None else min(lower,coeff)
    return lower

def box_lower(m,j):
    u,v=root(Q(m,12))
    rho=Q(m+3,4*B)
    x=alpha*u-rho if j==1 else Q(0)
    y=alpha*v+rho+((1+eta)/2 if j==1 else Q(0))
    assert 0<=x<y<1
    points=[x]+[Q(i,100) for i in range(1,100) if x<Q(i,100)<y]+[y]
    h=min(bernstein_lower(m,j,a,b) for a,b in zip(points,points[1:]))
    return h-Q(2**(m+1),(m*B)**2)

def small():
    for m,j in [(3,1),(4,1),(5,1),(6,1),(4,2),(5,2),(6,2)]:
        M=m*B
        e=small_error(m,j,M,(m,j)==(4,2))
        crop=(1+eta)**(-m)
        w=(1-eta)*(1-Q(m-1,2*B))*crop
        low=box_lower(m,j)
        good=w*low
        bad=e+2**(j-1)*(1-crop)
        assert good>bad
        print("box",m,j,"main",show(good),"error",show(bad),"gap",show(good-bad))
        if m==6:
            h=root(Q(m,12))[1]
            sup=root2pi*h**(j+1)*(2**(j-1)+e)
            assert sup<2
            print("base sup",j,show(sup))

def low_and_normal():
    assert cut*(1+eta)<Q(314,100)
    assert Q(2)/(1-Q(1,96))<Q(203,100)
    assert 1/(Q(1,4)*(1-Q(1,96)))<Q(41,10)
    assert Q(203,100)/cut<z and z+beta/z<Q(68,100)
    assert (1-eta**2)**7*Q(101,100)**2>1
    a=eta*root(Q(3,7))[1]
    b=eta+2*eta**2
    c=(1+eta)**4/(15*7)
    inflation=Q(101,100)
    lo=[inflation*(a+2*kappa*b+8*kappa*c),inflation*(2*kappa*a+3*b+15*c)]
    t=Q(235,100)
    assert t*t<cut**2*Q(7,12)
    T=sum((t*t/2)**i/factorial(i) for i in range(16))
    tails=[kappa/T,kappa*(t+1/t)/T]
    return lo,tails

def high(m,j):
    h=root(Q(m,12))[1]
    M=B*m
    v=0
    for d in range(m):
        r=max(0,m-2*d)
        if r>=j+2:
            t=kappa*((cut*h)**(j+1)*z**r/(r-j-1)
                +(pi_up*h*M)**(j+1)*Q(41,10*M)**r/(j+1))
        else:
            u=min(j+1,r+1)
            assert d>=j+1-u
            t=kappa*(cut*h)**(j+1)/(j+1)+root2pi*h**(j+1)*2**(j-1)*M**(j+1-u)
        v+=comb(m,d)*beta**d*t
    return v

def high_large(m,j):
    assert m>=20
    M=B*m
    h=root(Q(m,12))[1]
    a=kappa*((cut*h)**(j+1)
        +(pi_up*h)**(j+1)*Q(41,10)**(j+2)/((j+1)*z**(j+2)*M))*Q(68,100)**m
    c=kappa*(cut*h)**(j+1)/(j+1)+root2pi*h**(j+1)*2**(j-1)*M**j
    # sqrt(beta) < 9/100
    assert beta<Q(9,100)**2
    b=c*2**m*Q(9,100)**(m-j-1)
    assert Q(21,20)**4*Q(68,100)<1
    return a+b

def large():
    lo,ta=low_and_normal()
    for j in (1,2):
        high_values=[high(m,j) for m in range(7,20)] + [high_large(20,j)]
        peak=max(high_values)
        total=lo[j-1]+ta[j-1]+peak
        target=(Q(24,100),Q(70,100))[j-1]
        print("Fourier",j,"low",show(lo[j-1]),"normal tail",show(ta[j-1]),
              "high",show(peak),"at m",7+high_values.index(peak),"sum",show(total))
        assert total<target
    upper=Q(21,20)
    assert (upper-alpha)**2*Q(7,12) > (1+eta)**2/4
    assert min(alpha*(1-alpha**2/2),upper*(1-upper**2/2))>Q(34,100)
    assert (1-alpha**2)*(1-alpha**2/2)>Q(79,100)
    assert (2*eta)**2*Q(7,6)**3<Q(4,100)**2
    assert (1-eta)*Q(9,100)>Q(4,100)
    assert Q(170,100)+Q(4,100)<2

if __name__=="__main__":
    small()
    large()
    print("PASS")
