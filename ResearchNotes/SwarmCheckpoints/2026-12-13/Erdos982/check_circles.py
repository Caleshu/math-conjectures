"""Consistency checks for circles.md. Python 3.10+, SymPy.
No finite check replaces either incidence theorem or the geometric argument.
"""
from itertools import combinations
from fractions import Fraction as Q
from math import gcd
from collections import Counter
import sympy as s

def identities():
    R,S,u,v,x,X = s.symbols('R S u v x X', nonzero=True)
    ds=(R*u-x)*(R/u-X)-(R*u-S*u*v)*(R/u-S/(u*v))
    assert s.cancel(ds+R*(X*u+x/u)-R*S*(v+1/v)+S*S-x*X)==0
    # Generic mixed differentiation, using separate x,y target functions.
    x,y,z=s.symbols('x y z')
    A=s.Function('A')(z,x)
    B=s.Function('B')(z,y)
    F=A-B
    fx,fy,fz=[s.diff(F,t) for t in (x,y,z)]
    L=s.log(fx/fz)
    def D(f,t):return s.diff(f,t)-s.diff(F,t)*s.diff(f,y)/fy
    top=s.cancel(fy**3*D(D(L,x),z)).xreplace({s.diff(B,y):s.Integer(0)})
    goal=-fx*fz*s.diff(F,y,2)*s.diff(L,y)
    assert s.cancel(top-goal)==0 and s.cancel(s.diff(L,y)+s.diff(F,y,z)/fz)==0
    # Branched degree-two rational function.
    a,b,c,w,q=s.symbols('a b c w q')
    discr=s.discriminant(a*w**2+(c-q)*w+b,w)
    assert s.expand(discr-(q-c)**2+4*a*b)==0
    print('4 algebraic checks OK')

def group():
    count=0
    for n in range(1,15):
        for mask in range(1,1<<n):
            T={i for i in range(n) if (mask>>i)&1}
            H={(i-j)%n for i in T for j in T}
            if len(H)*2>=3*len(T):continue
            count+=1
            assert H==set(range(0,n,gcd(n,*H)))
    print('small-doubling subgroup cases',count)

def bounds():
    # Verify the displayed sufficient constant at and just below its asymptote.
    for b in range(20000):
        a=2*b+40
        assert a*(b+1)>2*b*b+42*b
    # Aggregate powers as a pair (n, k).
    for ex,ey,ez,beta in [(Q(4,7),)*3+(Q(2,9),),(Q(1,2),Q(2,3),Q(2,3),Q(1,7))]:
        power=ex+ey+ez
        assert power+(3-power)*beta==2
        assert Q(3,2)*(1+beta)<2 and 1+2*beta<2
    print('threshold and exponents OK')

def hole_accounting():
    # Compute losses from the surviving signed angular classes directly.
    # Full-grid target classes from a safe pin are indexed by unsigned gap.
    checked=0
    for d in range(5,14):
        n=2*d
        pins=set(range(d%2,n,2))   # even slots are outer
        for p in pins:
            assert (p+d)%2==0
        for count in range(5):
            for holes in combinations(range(n),count):
                rem=set(range(n))-set(holes)
                total=0
                for p in pins&rem:
                    seen={min((p-q)%n,(q-p)%n) for q in rem if q!=p}
                    total+=d-len(seen)
                assert total<=count**2
                checked+=1
    print('two-ring deletions checked',checked)

if __name__=='__main__':
    identities()
    bounds()
    group()
    hole_accounting()
