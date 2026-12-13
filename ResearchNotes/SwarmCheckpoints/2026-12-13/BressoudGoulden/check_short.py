#!/usr/bin/env python3
"""Integer and rational checks for ShortReduction.md.
No iteration over the remaining lengths, no evaluation of the cutoff.
"""
from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
from functools import cache
from check_prefix import gaussian, prefix, tournament

if not __debug__:
    raise SystemExit("Run without -O")

def rect():
    # Use pi < 22/7, pi>3, ln(10) < 3
    assert 8*Q(10**24,10**36)<Q(1,10**6)
    assert 32*12*3*10**6<10**12
    assert 7**2<100*3 and (4*Q(22,7))**5<100**3
    assert Q(2,64)<=Q(1,5) and 2*8<=Q(256,5)
    assert 256*512*2<10**64 and 512*2<10**4
    # integral of powers u^3,u^4,u^5,u^6 <=20 separately after e^-u^2/2
    assert 20*25<10**4
    for v,k in [(32,20),(40,40)]:
        assert 4-2*v<-k-1 and 352-13*v<-k-1
    print("rectangle bounds passed")

def law():
    # K=10^1200 and n>=R_0=10^(10^2800).
    assert 2000*10**1200 < 10**2800-1
    assert 5*10**40 < 10**600
    assert 10**6 * 10**40 < 10**2000
    # The dense estimates already hold if log10(n) is at least 1 million.
    a=10**6
    assert -2022+Q(495,1000)*a>600
    assert 6070-Q(335,1000)*a<-30
    assert -4050+Q(4,100)*a>12 and 10**12>100*3*a
    assert 6+40*6-1200//4<-50
    assert 10*(75*10**22)**75<10**1801
    assert 1801-40*47<-70
    # Exponents of n in units of 1e-4
    assert 6-50<-5 and -13<-5 and -29<-5
    assert 10**2800 > 1200*10000*10000
    assert 2*8*24<500
    assert 280<600 and 10+1+1<=12 and (12**2+4**2)*500<=80000
    # log(delta^-1) < 1e7 K^2. Bound the extra factors by 1e12 K^22.
    assert 1000*500*12**2 < 10**12
    assert 2*10**6+3*(12+22*1200)<10**7
    assert 10**7*10**2400*2000<10**2800
    print("parameter substitutions passed")

def signs():
    H=10**70
    assert Q(4*H**2)+(2*H+20)*10<H**4
    assert Q(20*40,H**2)<Q(1,10**32)
    assert 4+Q(10*(2*H+20),H**2)<Q(41,10)
    assert Q(41,10)**2 < Q(42,10)**2*(1-Q(1,H**4))
    assert (2*H+20)*20*10<10**600
    assert 2*20*10**32 < 10**600
    assert Q(42,10)**2/2<9 and Q(4,3*3**9)>Q(1,10**5)
    assert 10**20 > 10**5*2 and 8*10**5<H**2
    assert 2*Q(41,10)**2<6**2
    assert Q(3,4)*4/(3*3**26)>Q(1,10**14)
    assert 10**10*2*10**8*2<10**20
    assert Q(10**10,2*10**8)>3
    assert Q(2001,10**8)+Q(2,10**6)+Q(4,10**20)<Q(3,10**5)
    # exp(1) < 11/4 and exp(1/2) < 2
    assert sum(Q(1,factorial(i)) for i in range(6))+Q(7,6*720)<Q(11,4)
    assert Q(41,10)**2/2<Q(17,2)
    assert Q(4,3*2)*Q(4,11)**8>Q(1,10**4)
    assert Q(1,2*10**4)>Q(4,10**5)
    print("central signs passed")

def crossing():
    H=10**70
    assert 25*10**64<H and 216*10**64<H
    assert 2*H+20>H+1+4*2
    assert (10**3000-2)//2>2*10**2800+140
    assert 30*H<10**3000
    # Check the counts used to reserve singleton pairs on every crossing
    # for a small finite analogue. State is mass, cumulative repeat height,
    # deleted multiplicity, and number of paired singletons.
    count=0
    for h in range(1,6):
        N=31*h+2
        seen=set()
        def visit(n,l,t,p):
            nonlocal count
            if (n,l,t,p) in seen: return
            seen.add((n,l,t,p))
            if n<h or l>=h: return
            if 2*n<N:
                assert t<2*h and 5*p>=N
                count+=1
                return
            visit(n-2,l,t,p+1)
            for s in [0,1]:
                for x in range(2,min(h+1,n-s+1)):
                    m=n-x-s
                    visit(m,l+min(x-1,m),t+x,p)
        visit(N,0,0,0)
    assert count
    print("crossing constants passed, finite test states",count)

def grouped():
    # Independent grouped evaluation at base > coefficient sum.
    cases=0
    for a in product([1,2,3],repeat=4):
        base=factorial(sum(a))+1
        def value(p):
            return sum(x*base**i for i,x in enumerate(p))
        for z in [0,2,12,46,55,63]:
            T=tournament(len(a),z)
            @cache
            def poly(s):
                if len(s)<2:return 1
                result=0
                def term(i,s):
                    t=s-{i}
                    b=sum(a[j] for j in t)
                    d=sum(a[j] for j in t if T[i]>>j&1)
                    return base**d*value(gaussian(a[i]-1,b))
                for i in s:
                    t=s-{i}
                    if a[i]>1:
                        result+=term(i,s)*poly(t)
                        continue
                    for j in t:
                        u=t-{j}
                        if a[j]>1:
                            result+=term(i,s)*term(j,t)*poly(u)
                        elif j>i:
                            d=sum(a[k] for k in u for v in (i,j) if T[v]>>k&1)
                            result+=(base+1)*base**d*poly(u)
                return result
            assert poly(frozenset(range(len(a))))==value(prefix(T,a,0))
            cases+=1
    print("grouped recurrence matches exact subset polynomials",cases)

if __name__=="__main__":
    rect()
    law()
    signs()
    crossing()
    grouped()
    print("PASS")
