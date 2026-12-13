#!/usr/bin/env python3
"""Finite arithmetic and symbolic audits of EffectiveReduction.md.
No floating-point pass/fail tests. No attempt is made to construct the tower
bound or to enumerate the unresolved finite interval.
"""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import combinations, permutations
from random import Random
if not __debug__:
    raise SystemExit("Run without Python -O")
from check_prefix import tournament, prefix, direct, gaussian

def rectangle():
    # cos(1/4), surviving sample and contraction bound
    assert 1-Q(1,32)+Q(1,24*4**4)<Q(98,100)
    assert Q(981,999)<Q(99,100)
    assert (1+Q(99,100)**2)/2<Q(997,1000)**2
    assert Q(3,1000*2000)>Q(1,10**6)
    assert Q(100**8 * 10**180 * 8,10**1000)<Q(1,10**6)
    # ln(10)<3 and ln(h)/h decreases for h>=1e20
    assert 88*20*3*10**6<10**20
    assert 3*8<=256//8 and 3*Q(1,64)<=Q(1,8)
    assert 512<1000
    # exponents of 10 and B in the low/high integration costs of I
    assert 2-2*50000+7*1000<-10 and -2*1000+7*10<-10
    assert 8024-13*1000<-10 and -13*10<-10
    # cycle coefficients by all small heights, independent q-Pascal table
    num=0
    for h in range(1,8):
        for w in [h,h+1,h+5]:
            n=10**5+1
            lhs=sum(y*n**i for i,y in enumerate(gaussian(h,w)))
            rhs=0
            for pi in permutations(range(h)):
                seen=set()
                z=1
                for i in range(h):
                    if i in seen: continue
                    j=i
                    l=0
                    while j not in seen:
                        seen.add(j)
                        l+=1
                        j=pi[j]
                    z*=sum(n**(l*b) for b in range(w+1))
                rhs+=z
            assert lhs*factorial(h)==rhs
            num+=1
    print('rectangle constants and exact cycle expansions',num)

def sparse():
    # part II. Theta is epsilon^2 R. Good order when Theta>=1000.
    assert Q(1,2*32*4*24)>Q(1,10**4)
    assert Q(1,10**6*32*4)>Q(1,10**10)
    assert 1-Q(3,8)-Q(1,2)>=Q(1,8)
    assert 1-Q(1,sum(Q(1,factorial(i)) for i in range(7)))-Q(1,2)>Q(13,100)
    assert Q(1,6)-Q(32,1000)>Q(1,10)
    assert Q(1,20*4)-Q(32,10000)>Q(1,140)
    assert 140**2<20000
    assert Q(4*10**5,10**9)<Q(1,100)
    assert Q(9,10)**3/(16*10**9)>Q(1,10**12)
    assert Q(9,10)**3/20000>Q(1,10**6)
    assert (1+Q(1,10**12*65536))**128*(1-Q(1,10**16))>1
    assert Q(1,10**17*8*2)>Q(1,10**22)
    assert 10*(24*10**22)**24<10**1000
    # Test all repeated-species gap means and variances on a rational mesh
    count=0
    for a in range(2,61):
        for j in range(12):
            p=Q(j,11)
            y=[i+p*(1-(a+1)*(i==a)) for i in range(a+1)]
            mu=sum(y)/(a+1)
            var=sum((z-mu)**2 for z in y)/((a+1)*(a+2))
            assert mu==Q(a,2)
            assert var==Q(a,12)-a*p*(1-p)/(a+2)
            assert Q(a,48)<=var<=Q(a,12)
            count+=1
    print('sparse bounds and spacing moments',count)

def analytic_scales():
    # Numeric exponents in III. Take all exponents of N in units of 1/10000.
    assert 40000+6*250-3*14950==-3350
    assert 9900+20000-30000+2*250==400
    # K=B^10000, N>=10^(K^1000) in III.  B>=10^20 is sufficient
    # for the following particular scale inequalities.
    assert 5*10**50000 < 10**(20*(5000-2000))
    assert 6*100-10000//4 < -1000
    assert 1001+20*(-13*100+2)<0
    assert 6-50<-5 and -13<-5 and -29<-5
    # For B>=10^20, B^a<=N^(1/10000) for a<=1000000.
    # log10(B)<=B and 10^4*1e6*B<=B^2<=K^1000.
    assert 10**4*10**6<10**20
    # Uniform shrinking errors for the bounded sparse alternative
    assert Q(1,2000)*10**990>10
    # part IV. Use exp(1)<3, log(10)>2 and log(x)<=x.
    # In the normal case e^-100 A^2 dominates 2B^-1 after squaring and
    # dividing by 1000*10^2*(A+1)^2.  In the bounded case K dominates A.
    assert 10**(6*8)>200+100
    assert Q(1,48)<Q(1,12)-3*Q(101,100)**2/400
    assert 2*2>3*Q(102,100)
    # In the bounded case the exponent loss from the interval mixture
    # is <= 100*(12^2+16)*K^4. The prefactor costs less than exp(20).
    assert 100*(12**2+16)+20<10**(6*6)
    # Variables normalized by v<=1<=C,D: delta<<cm/D and delta<<c^2/C
    assert Q(4,1000)<Q(1,4)
    # H0=10^200000. Verify packet ratio and relative sigma inequalities.
    assert 100000-1>70000
    # test algebraic coefficient bounds at H0>=1000 instead of its true value
    h0=1000
    assert 4*h0*h0+10*(h0+5)<h0**4
    assert Q(10*(h0+5),h0*h0)<Q(1,10)
    assert Q(41,10)**2 < Q(42,10)**2*(1-Q(1,h0**4))
    # Lower bound on |normal derivative| for x in [4,4.2]
    assert Q(42,10)**2/2<9 and Q(4,3*3**9)>Q(1,10**5)
    assert 200*512<10*10**6
    assert (10**6-20)**2>16*202
    print('frequency exponents, margins, and descent constants passed')

def moments(T,a):
    N=sum(a)
    D=sum(x*y for x,y in combinations(a,2))
    L=sum(Q(2*a[i]*a[j]*a[k],a[i]+a[j]+a[k])
          for i,j,k in combinations(range(len(a)),3)
          if (T[i]>>j)&1==(T[j]>>k)&1==(T[k]>>i)&1)
    G=Q(N**3-sum(x**3 for x in a),36)+Q(D,12)
    return Q(D,2),G-L,L

def cut(T,i):
    return tuple((z&((1<<i)-1))|((z>>(i+1))<<i) for j,z in enumerate(T) if i!=j)

def deletion():
    rng=Random(1263)
    count=words=0
    for r in range(2,11):
        masks=range(1<<comb(r,2)) if r<=4 else [rng.getrandbits(comb(r,2)) for _ in range(80)]
        for mask in masks:
            T=tournament(r,mask)
            a=tuple(1+rng.randrange(2 if r<=4 else 20) for _ in range(r))
            N=sum(a)
            mu,V,L=moments(T,a)
            assert V>=Q(N**2,100)
            if r<=4:
                actual,_=direct(T,a)
                words+=sum(actual)
                assert actual==prefix(T,a,0)
                assert sum((j-mu)**2*x for j,x in enumerate(actual))==V*sum(actual)
            z=z2=w=0
            for i,x in enumerate(a):
                child,cv,cl=moments(cut(T,i),a[:i]+a[i+1:])
                e=sum(y for j,y in enumerate(a) if T[i]>>j&1)-Q(N-x,2)
                d=Q(N*N-x*x,12)-L+cl
                g=Q((x-1)*(N-x)*N,12)
                assert cv+g+d==V and abs(d)<=N**2
                assert mu+e==child+Q((x-1)*(N-x),2)+sum(y for j,y in enumerate(a) if T[i]>>j&1)
                z+=x*e
                z2+=x*e*e
                w+=x*d
                count+=1
            assert z==0 and z2==w
    print('exact deletion conditionals',count,'directly scored words',words)

if __name__=='__main__':
    rectangle()
    sparse()
    analytic_scales()
    deletion()
    print("PASS")
