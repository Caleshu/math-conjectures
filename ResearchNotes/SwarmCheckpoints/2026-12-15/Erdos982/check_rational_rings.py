"""Finite checks for rational-rings-20261215.md. Run python3 -B.
All trigonometric and root enclosures use integer arithmetic.
The mathematical reduction and conservative errors are in the accompanying note.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from math import gcd, lcm, isqrt, prod

Q = 10**70
J = 10**18
TOL = 10**43  # measured in 1/Q units


def atan_inv(d):
    return sum((-1)**k * (Q//((2*k+1)*d**(2*k+1))) for k in range(64))


PI = 16*atan_inv(5)-4*atan_inv(239)
assert 3*Q < PI < 22*Q//7


def fold(t):
    return min(t%1, (-t)%1)


@lru_cache(maxsize=50000)
def C(x):
    """2*cos(2*pi*x) in 1/Q units with error below 10^5 units."""
    x = fold(x)
    a = 2*PI*x.numerator//x.denominator
    q = v = Q
    for k in range(1,61):
        q = -(q*a*a//((2*k-1)*(2*k)*Q*Q))
        v += q
    return 2*v


def units(m):
    return (k for k in range(1,m+1) if gcd(k,m)==1)


def phi(m):
    return sum(1 for _ in units(m))


def unit_orders(c):
    """Numbers 2*cos(2*pi/N) - c, up to sign."""
    out = []
    for N in range(1,87):
        a = [C(F(k,N))-c*Q for k in units(N)]
        if min(abs(x) for x in a)*3 < Q-10**7:
            continue
        if 10*abs(abs(prod(a))-Q**len(a)) > Q**len(a):
            continue
        out.append(N)
    return out


def small_factors():
    # Enumerate D with 3*phi(D) <= 10*2^omega(D).
    out = []
    primes = (2,3,5,7,11,13)
    for es in product(range(4),range(3),range(2),range(2),range(2),range(2)):
        d = prod(p**e for p,e in zip(primes,es))
        a = prod((p-1)*p**(e-1) for p,e in zip(primes,es) if e)
        if 3*a <= 10*2**sum(e>0 for e in es):
            out.append(d)
    return sorted(out)


def beta_options(m):
    """Pairs (order l of beta^2, folded numerator j) after alpha becomes exp(2*pi*i/m)."""
    q = [34,29,25,22,20,18,16,15,14,13][m-7]
    # sin^2(pi*q/100) > 4*sin^2(pi/m)
    assert 2*Q-C(F(q,100)) > 4*(2*Q-C(F(1,m)))+10**7
    for d in small_factors():
        for g in range(1,m+1):
            l = g*d
            if gcd(l,m)!=g:
                continue
            for j in range(l//2+1):
                if gcd(j,l)!=1:
                    continue
                if all(100*min((j*k)%l,(-j*k)%l) <= q*l
                       for k in range(1,lcm(m,l)+1,m) if gcd(k,l)==1):
                    yield l,j


def general_angles():
    # Rational subarcs used to bound the orders of units.
    assert 3*C(F(14,100)) < 4*Q-10**7
    assert 3*C(F(19,100)) > 2*Q+10**7
    assert 3*C(F(225,1000)) < Q-10**7
    # Sine test beyond order 16.
    for x,y in [(F(12,100),F(1,17)), (F(26,100),F(2,17))]:
        assert 2*Q-C(x) > 4*(2*Q-C(y))+10**7
    # For m >= 7, sin(pi*.35)>2*sin(pi/7).
    assert 2*Q-C(F(35,100)) > 4*(2*Q-C(F(1,7)))+10**7
    U0,U1 = unit_orders(0),unit_orders(1)
    print("Allowed unit orders",U0,U1)
    out = set()
    for N in U0:
        for k in units(N):
            out.add((F(1,6),fold(F(k,N))))
    for m in range(7,17):
        for l,j in beta_options(m):
            for k in units(lcm(m,2*l)):
                for shift in (0,l):
                    out.add((fold(F(k,m)),fold(F(j*k+shift,2*l))))
    possible = []
    for m in range(17,173):
        ns0 = [F(m+2*e,4*m).denominator for e in (-1,1)]
        ns1 = [F(2*m+3*e,6*m).denominator for e in (-1,1)]
        if m in U1 or any(t in U1 for t in ns0) or any(t in U0 for t in ns1):
            possible.append(m)
            for k in units(2*m):
                for j in (0,1,2):
                    for shift in (0,m):
                        out.add((fold(F(k,m)),fold(F(j*k+shift,2*m))))
    print("Orders m >= 17 kept",possible)
    return sorted(out)


SMALL = [F(1,3),F(1,4),F(1,5),F(2,5)]


def roots(a,b):
    """All possibly relevant positive r = (other radius)/(pin radius)."""
    u,B = C(a)-Q,C(b)
    delta = B*B-4*Q*u
    if delta < -10**6*Q:
        return
    h = isqrt(max(0,delta))
    for r in {(B+h)//2,(B-h)//2}:
        if 3*r<Q-TOL or r>3*Q+TOL:
            continue
        if abs(r-Q)<TOL:
            assert a==b and abs(u-Q)>10*TOL
            continue
        yield r


def normalize(r):
    s = min(r,Q*Q//r)
    key = (s*J + Q//2)//Q
    # No enclosure crosses a rounding boundary.
    assert 2*abs(s*J-key*Q)+10*TOL*J<Q
    return key,s,int(r>Q)


@lru_cache(None)
def divisor_tests(M):
    # If phi(h) <= 4, h is one of these. Test multiples as supersets.
    return tuple(M*h for h in (8,10,12))


def add_small(row,s,M):
    for i in (0,1):
        r = s if i==0 else Q*Q//s
        for a in SMALL:
            target = r+(C(a)-Q)*Q//r
            for N in divisor_tests(lcm(M,a.denominator)):
                # C(j/N) is decreasing. Find first j with C <= target+10*TOL.
                l,h = 0,N//2+1
                while l<h:
                    j=(l+h)//2
                    if C(F(j,N)) <= target+10*TOL:
                        h=j
                    else:
                        l=j+1
                while l<=N//2 and C(F(l,N))>=target-10*TOL:
                    row.add((i,a,F(l,N)))
                    l+=1


def exceptional_product(a,c):
    return (a==c==F(1,4)) or {a,c}=={F(1,5),F(2,5)}


def angle_table():
    groups=defaultdict(set)
    sources=defaultdict(set)
    for a,b in general_angles():
        for r in roots(a,b):
            k,s,i=normalize(r)
            groups[k].add((i,a,b))
            sources[k].add((s,lcm(a.denominator,b.denominator)))
    # All-small situation. Compare types from each side on a common grid.
    # The multiples 5,6,7,8 already cover all divisors d=1,...,8.
    seen=set()
    for d in (5,6,7,8):
        M=840*d
        table=defaultdict(set)
        for a in SMALL:
            for j in range(M//2+1):
                b=F(j,M)
                for r in roots(a,b):
                    k,s,i=normalize(r)
                    table[k].add((i,a,b,s))
        for k,row in table.items():
            left={a for i,a,b,s in row if i==0}
            right={a for i,a,b,s in row if i==1}
            if any(not exceptional_product(a,c) for a,c in product(left,right)):
                seen.add(k)
                for i,a,b,s in row:
                    groups[k].add((i,a,b))
                    sources[k].add((s,M))
    print("All-small keys with a nonexceptional pair",sorted(seen))
    for k,lst in sources.items():
        for s,M in lst:
            add_small(groups[k],s,M)
    return {k:g for k,g in groups.items() if len(g)>=3 and {i for i,a,b in g}=={0,1}}


def local_check(k,g):
    m=lcm(*(x.denominator for i,a,b in g for x in (a,b)))
    rings=(J,k)
    sins=[(C(F(1,4)-F(j,m))*J+Q)//(2*Q) for j in range(m)]
    angles=sorted((i,int(a*m),int(b*m)) for i,a,b in g if b!=0)
    assert all(0<a and 2*a<m for i,a,b in angles)
    # Every triple of a subset of the polygon in increasing angular order
    # has positive orientation. Retain even borderline cases.
    def compatible(B):
        if len({p for i,p in B})<len(B):
            return False
        if m%2==0 and any((0,(p+m//2)%m) in B for i,p in B if i==0):
            return False
        ordered=sorted(B,key=lambda v:v[1])
        for (i,p),(j,q),(l,t) in combinations(ordered,3):
            a,b,c=rings[i],rings[j],rings[l]
            D=a*b*sins[q-p]+b*c*sins[t-q]+c*a*sins[p-t]
            if D < -100*J*J:
                return False
        return True

    @lru_cache(None)
    def masks(p):
        i,j=p
        return tuple(frozenset({(i,(j+a)%m),(i,(j-a)%m),
                                (1-i,(j+b)%m),(1-i,(j-b)%m)})
                     for h,a,b in angles if h==i)

    @lru_cache(None)
    def triples(p):
        return tuple(frozenset(t) for O in masks(p) for t in combinations(O,3))

    def possible(B,depth):
        if depth==0:
            return True
        for p in sorted(B):
            if any(T<=B for T in triples(p)):
                continue
            if not any(compatible(B|T) and possible(B|T,depth-1)
                       for T in triples(p)):
                return False
        return True

    starts=[]
    for i in range(2):
        p=(i,0)
        for X,Y in product(masks(p),repeat=2):
            if X==Y:
                continue
            for a,b in combinations(Y,2):
                if a[0]==b[0]:
                    continue
                for T in combinations(X,3):
                    B=frozenset({p,*T,a,b})
                    if compatible(B):
                        starts.append(B)
    counts=[sum(possible(B,d) for B in starts) for d in range(3)]
    print(k,m,counts)
    assert counts[-1]==0
    return counts


if __name__=="__main__":
    groups=angle_table()
    totals=[0,0,0]
    for k,g in sorted(groups.items()):
        vals=local_check(k,g)
        totals=[x+y for x,y in zip(totals,vals)]
    print("Radius bins",len(groups),"and local pattern counts",totals)
