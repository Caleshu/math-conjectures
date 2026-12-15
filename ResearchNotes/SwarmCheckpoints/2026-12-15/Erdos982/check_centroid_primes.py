"""Arithmetic checks for centroid-primes-20261215.md. No dependencies.
The inequalities in the proof are symbolic. The finite checks are redundant.
"""
from fractions import Fraction as F
from random import Random
from math import isqrt

def isprime(p):
    return all(p%q for q in range(2,isqrt(p)+1))

def bounds():
    tests=0
    for p in range(5,1200):
        for t in range(1,p-2):
            assert 2*p*(t-1)+6-(t+2)*(t+1)==(t-1)*(2*p-t-4)>=0
            tests+=1
        if p<31:continue
        g=lambda z:F(p+3,p-1)*z*z-F(p+1,2)*z+(p-1)
        assert g(F(5,2))==-F((p-21)*(p+4),4*(p-1))<0
        assert g(F(p-8,2))==-F(p*p-9*p-188,4*(p-1))<0
        assert 2*p*p<4*(p-9)**2
    print('coefficient comparisons',tests)

def checks(a):
    p=len(a)
    t=a.index(max(a))
    a=a[t:]+a[:t]
    n=sum(a);Q=sum(x*x for x in a);m=min(a);h=a[0]-m
    R=n-p*m;v=R-h;c=max(a[1:]);b=n-a[0]
    assert m>=2
    if a[0]*2>=n:
        assert a[0]*b*b*2>=n*b*b
        return 0
    W=sum(abs(x-y) for i,x in enumerate(a) for y in a[:i])
    E=sum(x*sum(max(0,y-a[(2*i-j)%p]) for j,y in enumerate(a))
          for i,x in enumerate(a))
    assert E-Q+n>=-max(0,h-v)*h+m*W-(2*m-1)*n+p*m*m
    assert W>=(p-1)*h+max(0,(p-1)*(c-m)-R)
    # Uniform envelope for the number of actual mergers at each pair.
    cap=sum(min(x*min(y,a[(2*i-j)%p]),2*y*a[(2*i-j)%p])
             for i,x in enumerate(a) for j,y in enumerate(a) if j<(2*i-j)%p)
    assert 2*cap<=2*(Q-a[0]*a[0])+b*b
    if p<31 or n>p*(p-8)//2 or 2*n<=5*p:return 0
    if E-Q+n>=0 or 2*(n*n-Q-cap)>=n*(n-1):return 1
    assert 4*a[0]<n
    if h>v:
        assert (p-9)*h<p*(m-1)
    else:assert (p-1)*a[0]<2*n
    assert p*(p-1)*Q<=(p+3)*n*n
    assert all(x%p or a.count(x)==1 for x in a)
    assert 2*(Q-n)<=(p-1)*(n-2*p)
    return 2

def profiles():
    rng=Random(982)
    kinds=[0]*3
    for p in [5,7,11,23,31,37,41,53,67,83]:
        assert isprime(p)
        for _ in range(50):
            m=rng.randint(2,max(3,(p-8)//2))
            a=[m]*p
            for _ in range(4):
                u=rng.randrange(p)
                a[u]+=rng.randint(0,3)
                kinds[checks(a)]+=1
            s=sum(a[1:])
            a[0]=rng.randint(s//2,s-1)
            kinds[checks(a)]+=1
            a=[rng.randint(2,2*m) for i in range(p)]
            kinds[checks(a)]+=1
    print('profiles outside range, easy counts, centroid step',kinds)

if __name__=='__main__':
    bounds()
    profiles()
