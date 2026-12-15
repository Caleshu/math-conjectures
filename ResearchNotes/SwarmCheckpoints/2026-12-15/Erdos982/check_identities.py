"""Symbolic identities, small exhaustive component choices, and local checks.
This file does not mechanise the asymptotic proof or external theorems.
Run with Python 3.10 + SymPy.
"""
from itertools import product, combinations, permutations
from math import comb
from fractions import Fraction as Q
import sympy as s

def band():
    # Check both gap orders and their overlapping pair windows,
    # without assuming the pattern table of five_opposite.md.
    rows=list(product((0,1),repeat=5))
    nextrow={a:[] for a in rows}
    for a,b in product(rows,repeat=2):
        for g,h in [(1,2),(2,1),(1,1)]:
            diff=[h*y-g*x for x,y in zip(a[1:],b)]
            if all(x<y for x,y in zip(diff,diff[1:])):
                nextrow[a].append(b);break
    words=[(a,) for a in rows]
    sizes=[]
    for width in range(2,5):
        words=[w+(b,) for w in words for b in nextrow[w[-1]]]
        sizes.append(len(words))
    assert sizes[:2]==[8,4] and not words
    c=s.symbols('c')
    T=lambda i:s.chebyshevt(i,c)
    assert s.expand(T(2)-T(3)-(1-c)*(4*c**2+2*c-1))==0
    assert s.expand(T(1)-T(3)-4*c*(1+c)*(1-c))==0
    x=s.symbols('x')
    assert s.expand(s.chebyshevt(3,x)-s.chebyshevt(7,x)-
                    2*x*(1-(2*x*x-1))*(4*(2*x*x-1)**2+2*(2*x*x-1)-1))==0
    for v in (Q(9,10),Q(99,100)):
        q=2*v-1
        assert 2/q<1+2*v and 1/q<2*v and 3+1/q<4*v*(1+v)
    print('binary windows of lengths 2,3,4:',sizes,'and three gap formulas OK')

def order():
    # A fixed total order resolves any tied block. The two alternating
    # adjacent matchings retain at least a quarter of all marked targets.
    cases=0
    for n in range(2,15):
        for bits in product([0,1],repeat=n):
            seen=[sum(bits[i] or bits[i+1] for i in range(j,n-1,2)) for j in range(2)]
            assert 4*max(seen)>=sum(bits)
            cases+=1
    perms=0
    for n in range(1,8):
        for a in permutations(range(n)):
            inv=sum(a[i]>a[j] for i,j in combinations(range(n),2))
            assert sum(abs(i-x) for i,x in enumerate(a))<=2*inv
            perms+=1
    print('marked tie blocks',cases,'inversion inequalities',perms)

def factors():
    # Complete incidence of the two families of divisors forces the same
    # choice on each side. Also compute the excluded case with both labels.
    cases=0
    for n,m in product(range(1,8),repeat=2):
        words=[]
        for w in product((0,1),repeat=n+m):
            if all(x!=y for x in w[:n] for y in w[n:]):words.append(w)
            cases+=1
        assert set(words)=={(0,)*n+(1,)*m,(1,)*n+(0,)*m}
    # Differentiating the squared norm at a product diagonal.
    L,R,X,Y,a,b,u,v,t=s.symbols('L R X Y a b u v t')
    ident=(L-a*t)*(R-b*t)-(X+(u-a)*t)*(Y+(v-b)*t)
    assert s.expand(s.diff(ident,t).subs({X:0,Y:0,t:0})+a*R+b*L)==0
    print('intersection colourings',cases,'moving diagonal identity OK')

def trigonometric():
    # The highest order product at difference H-m contains only the
    # pair H,m. Coefficient comparison at the lower and highest modes.
    sets=0
    for H in range(2,9):
        for flags in product(range(4),repeat=H-1):
            if not any(flags):continue
            A={i+1 for i,z in enumerate(flags) if z&1}|{H}
            B={i+1 for i,z in enumerate(flags) if z&2}|{H}
            m=min(A|B); M=max((A|B)-{H})
            pairs={(a,b) for V in (A,B) for a in V for b in V if a-b==H-m}
            assert pairs=={(H,m)}
            if M==H-m and m<M:
                # Reality forces nonzero coefficients on both sides by
                # symmetry of possible frequencies of N*conjugate(Q).
                N=({-M} if m in A else set())|({M} if m in B else set())
                Qs=({m} if M in A else set())|({-m} if M in B else set())
                freq={n-q for n in N for q in Qs}
                if freq=={-v for v in freq}:assert len(N)==len(Qs)==2
            sets+=1
    a,b,c,d,x=s.symbols('a b c d x')
    phi=(a*x+b)/(c*x+d)
    assert s.cancel(2*s.diff(phi,x)*s.diff(phi,x,3)-3*s.diff(phi,x,2)**2)==0
    print('spectral supports',sets,'and projective differential identity OK')

def finite_rank():
    # Check the independent falling-factorial coefficients in the
    # contradiction with bounded derivative degree.
    x=s.symbols('x')
    for n in range(1,10):
        M=s.Matrix([[s.ff(i,j) for j in range(n)] for i in range(n)])
        assert M.det()==s.prod(s.factorial(j) for j in range(n))
    assert Q(39,2)*Q(1,117)+Q(11,6)==2
    assert Q(51,2)*Q(1,117)+Q(3,2)<2
    print('falling-factorial determinants and algebraic degree exponents OK')

if __name__=='__main__':
    band();order();factors();trigonometric();finite_rank()
