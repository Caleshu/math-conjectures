"""Independent consistency checks for rotation.md. Python 3.10 + SymPy.
These are checks of identities, constants, and finite combinatorics. The
argument for all orders is in the text and does not rely on a sample.
"""
from itertools import product,combinations
from fractions import Fraction as Q
from collections import Counter
from math import gcd
import sympy as s

def algebra():
    u,v,r,a,b,x,d,e=s.symbols('u v r a b x d e', real=True)
    def g(z,t):
        return r*r+z*z-2*r*z*s.cos(t)
    def check(z):
        z=s.trigsimp(s.expand_trig(z))
        if s.simplify(z)!=0:raise ValueError(z)
    check(g(s.cos(b),a+b)-g(1,a)-s.sin(b)*(2*r*s.sin(a+b)-s.sin(b)))
    q=(u+v)/(2*r)
    expr=(q-s.cos(x)*s.cos(d))/s.sin(x)-(u+v)/(u-v)*s.sin(d)
    check(g(u,x-d)-g(v,x+d)-2*r*(u-v)*s.sin(x)*expr)
    check(s.diff(expr,x)-(s.cos(d)-q*s.cos(x))/s.sin(x)**2)
    check((g(u,a)-g(v,b))/(2*r)-(u-v)*((u+v)/(2*r)-s.cos(b))+u*(s.cos(a)-s.cos(b)))
    check(s.cos(a)-s.cos(2*a)-(1-s.cos(a))*(1+2*s.cos(a)))
    check((r*s.sin(a+e)-u*s.sin(e))-((u*s.cos(a)-r)*(-s.sin(a+e))+u*s.sin(a)*s.cos(a+e)))
    print('6 symbolic identities OK')

def constants():
    # Substitutions L>=192, t<=L^2/24, M<t/16, c>=cos(pi/7)>sqrt(2)/2.
    assert Q(12,192)==Q(1,16)
    assert Q(1,8)*24==3 and Q(3,16)*24>3
    assert Q(3,4)*(2-Q(10,16))>1
    assert 8*Q(1,16)==Q(1,2)
    assert Q(192,4)>5*8
    # Independent minimum of the sum of absolute values of T distinct
    # integers spaced by >=2, with four choices for the centre offset.
    for t in range(1,1025):
        assert min(sum(abs(2*i-t+j) for i in range(t)) for j in range(-1,3))==t*t//2
    print('threshold inequalities and offset bound OK')

def grid():
    # Test finite coloured phase sets, including imperfect sets at looser
    # thresholds than the statement, never assuming the group closure.
    total=qualify=0
    def check(S,N):
        nonlocal total,qualify
        if not S:return
        total+=1
        A=list(S)
        t=len(A)
        M=max(sum(S.get((2*a-b)%N)!=S[b] for b in A) for a in A)
        if M*16>=t:return
        qualify+=1
        T={2*a%N for a in A}
        B={(a-b)%N for a in T for b in T}
        step=gcd(N,*B)
        H=set(range(0,N,step))
        assert {(a+b)%N for a in B for b in B}==H
        d=len(H)
        C=Counter(((a-A[0])%step,S[a]) for a in A)
        assert sum(x*(d-x) for x in C.values())<=4*M*d
        clean=[v for v in C if C[v]*2>d]
        assert len(clean) in [1,2]
        assert t-sum(C[v] for v in clean)<=8*M
        if len(clean)==2:
            assert H==B
            assert sum(d-C[v] for v in clean)<=4*M
            assert step%2==0
            for v in clean:
                def other(a):return ((a-A[0])%step,S.get(a)) in clean
                assert any(((a-A[0])%step,S[a])==v and other((a-step//2)%N)
                           and other((a+step//2)%N) for a in A)
    for N in range(1,10):
        for a in product(range(3),repeat=N):
            check({i:q for i,q in enumerate(a) if q},N)
    for N in [39,41,64,80,93,105,146]:
        for mode in [1,2]:
            if N%mode:continue
            for dl in [0,1,3,8]:
                for replace in [False,True]:
                    S={i:i%mode for i in range(N)}
                    for i in range(dl):
                        if replace:S[7*i%N]=3
                        else:S.pop(7*i%N,None)
                    check(S,N)
    print('coloured phase sets checked',total,'qualifying',qualify)

def order():
    # Independently check that disjoint offset changes can be paid for
    # by unmatched positions in the two lists, using zero-based indices.
    seen=0
    for A in range(1,8):
        for B in range(1,8):
            for m in range(1,min(A,B)+1):
                for X in combinations(range(A),m):
                    for Y in combinations(range(B),m):
                        e=[i-j for i,j in zip(X,Y)]
                        assert sum(abs(i-j) for i,j in zip(e,e[1:]))<=A+B-2*m
                        seen+=1
    print('order-preserving matchings checked',seen)

if __name__=='__main__':
    algebra()
    constants()
    order()
    grid()
