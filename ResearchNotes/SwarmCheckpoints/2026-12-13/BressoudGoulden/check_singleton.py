#!/usr/bin/env python3
"""All-singleton angular estimates. All pass/fail comparisons are rational."""
from math import factorial, comb
from fractions import Fraction as Q
from itertools import combinations, permutations
from random import Random
from functools import lru_cache

if not __debug__:
    raise SystemExit("Run without -O")

def bounds():
    # Rational slack using 3.14 < pi < 3.15, 8/3 < e < 3.
    L=65536
    p=128
    delta=Q(120,L)
    assert 12*Q(315,100)**2<120
    C=Q(p*(p+1),2)*(1-delta)**(-p-2)
    left=Q(3*p,L)+Q(360,L**2)*C
    right=Q(1,40)*(1+delta)**(-p)
    assert left<Q(7,1000)<Q(19,1000)<right
    print("angular potential",float(left),"<",float(right))
    assert Q(32*4,3*L)>=Q(1,1600)
    assert Q(4,36*L)>=Q(1,600000)
    assert Q(7,6*3)<Q(1,2)
    assert Q(1,8)*Q(314,200)**2/3>Q(1,10)
    # Supremum of x^d exp(-x/1600).
    assert (Q(64*1600*3,8)**64*600000**32+
            3*Q(96*1600*3,8)**96*4609**32)*2**64 < 10**640
    assert 4**64*(960*Q(3,8))**96<10**640
    assert (128*Q(3,8))**32 < 10**640
    # Tail integrals at the frequency cutoff.
    U=10**12
    S=10**449
    assert S**2*24<10**900
    assert Q((2*10**10)**64,61*U**61) < Q(1,10**70)
    assert Q(600**32,13*U**13) < Q(1,10**66)
    assert Q(3*U**6,10**112)+Q(U**5,S**2) < Q(1,10**39)
    assert 10**448<S
    assert U//10 > 1000
    # Approximation and the radial lower bound.
    assert 25*(10**12-13)**2>24*10**24
    assert Q(1,48)-Q(3,400)>Q(1,80)
    assert Q(4*25*2,3)<67
    assert Q(1,80*100*3**67)>Q(1,10**36)
    assert 8*(2*Q(315,100)*32)**2 < 600**2
    # Small r and a large uniform component.
    assert Q(1,6)+Q(315,200)**2/135 < Q(1,5)
    lower=sum((-Q(3,5))**i*2**(3+2*i)*
              (Q(1,3+2*i)-Q(4,6*(5+2*i)))/factorial(i) for i in range(6))
    assert lower>Q(1,2)
    a=Q(314,100)
    tail1=(2+4/a**2)/sum((a*a/4)**i/factorial(i) for i in range(14))
    tail2=8/(3*a**3)
    assert tail1+tail2<Q(30,100)
    print("small frequency integral",float(lower),"> tails",float(tail1+tail2))

def tournament(n,mask):
    row=[0]*n
    for k,(i,j) in enumerate(combinations(range(n),2)):
        if mask>>k&1: i,j=j,i
        row[i]|=1<<j
    return row

def subset(T,q):
    @lru_cache(None)
    def c(s):
        if not s:return 1
        return sum(q**((T[i]&s).bit_count())*c(s^(1<<i)) for i in range(len(T)) if s>>i&1)
    return c((1<<len(T))-1)

def alt(T,x,q):
    n=len(T)
    target=1
    for i in range(n):
        for j in range(n):
            if T[i]>>j&1:target*=x[i]-x[j]
    total=0
    for p in permutations(range(n)):
        term=1
        for i,j in combinations(range(n),2):
            if T[i]>>j&1: term*=x[p[i]]-q*x[p[j]]
            else: term*=x[p[j]]-q*x[p[i]]
            if p[i]>p[j]:term=-term
        total+=term
    assert total==target*subset(T,q)

def energies(T):
    n=len(T)
    d=[2*u.bit_count()+1-n for u in T]
    H=sum(x*x for x in d)
    W=H+comb(n,2)
    ds=[]
    for i,row in enumerate(T):
        R=0
        Hc=0
        for j,y in enumerate(d):
            if i==j: continue
            s=1 if row>>j&1 else -1
            R+=s*y
            Hc+=(2*(T[j]&~(1<<i)).bit_count()+2-n)**2
        change=W-comb(n-1,2)-Hc
        assert change==d[i]**2-2*R
        ds.append(change)
    assert sum(ds)==3*H and sum(x*x for x in ds)<=9*n*n*H

def algebra():
    rng=Random(1263)
    na=ne=0
    for n in range(2,13):
        for it in (range(1<<comb(n,2)) if n<=5 else [rng.getrandbits(comb(n,2)) for _ in range(80)]):
            T=tournament(n,it)
            energies(T)
            ne+=1
            if n<=5 or (n==6 and na<1160):
                x=rng.sample(range(-13,30),n)
                alt(T,x,rng.choice([-5,-3,2,3,7]))
                na+=1
    print("Vandermonde evaluations",na,"deletion energy checks",ne)
if __name__=="__main__":
    bounds()
    algebra()
    print("PASS")
