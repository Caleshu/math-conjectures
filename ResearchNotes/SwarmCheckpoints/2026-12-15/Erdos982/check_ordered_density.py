"""Finite consistency checks for ordered-density-20261215.md.
Run /opt/homebrew/bin/python3.10 -B check_ordered_density.py.
"""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
import sympy as sp

def constants():
    M=10**24
    n0=10**47
    u=F(1,10**11)
    assert F(M,n0*u)<u
    assert M+64<n0
    assert 2*u+65*(2*u+F(1,n0))+F(1,M)<200*u
    assert F(10,M*u)+F(1,n0)<u
    assert M//4>2/u and M%4==0
    assert 1-10*u>F(1,2)+23*u
    assert F(1,2)-3*u>420*u
    assert 20*u*(F(1,2)-3*u)/(F(1,2)-23*u)<21*u
    assert F(1,2)-3*u-52*u>F(49,100)
    assert F(49,100)**2*n0>8*F(51,100)
    assert 43*u<F(1,10**6)*(1-6*u)
    s=200*u
    assert 9*s<F(1,10**6)*(1-9*s)
    assert F(3,4)*(1-s)*(2*(1-s)-10*s)>(1-s)**2
    assert (1-s)>16*s
    assert 2*F(22,7)*(21*u+F(1,n0))/(F(1,2)-3*u)<F(1,100)
    print("finite size and error budgets passed")

def symbols():
    R,L,H,Z=sp.symbols("R L H Z",real=True)
    c,s=sp.cos(H),sp.sin(H)
    num=R**2*(2*c**2-1)+L**2-2*R*L*c*Z
    den=2*R*s*(R*c-L*Z)
    assert sp.expand(num.diff(Z)*den-den.diff(Z)*num-2*L*R*s*(L**2-R**2))==0
    beta=sp.symbols("beta",real=True)
    def point(t):
        return sp.Matrix([R*sp.cos(t)-L,R*sp.sin(t)])
    a,b=point(beta-H),point(beta+H)
    for e in (a.dot(b)-num.subs(Z,sp.cos(beta)),a.row_join(b).det()-den.subs(Z,sp.cos(beta))):
        assert sp.trigsimp(sp.expand_trig(e))==0
    A,B,D,Ab,Bb,Db=sp.symbols("A B D Ab Bb Db",nonzero=True)
    assert sp.cancel(-D*(Ab/Db)*(B/D)/(Bb/Db)+Ab*B/Bb)==0
    x=sp.symbols("x")
    U,V,W,Ub,Vb,Wb=sp.symbols("U V W Ub Vb Wb")
    r=sp.expand((U+V*x+W/x)*(Ub+Vb/x+Wb*x))
    assert r.coeff(x,2)==V*Wb
    # The five Laurent modes are independent on five consecutive samples.
    nodes=[x**j for j in [-2,-1,0,1,2]]
    mat=sp.Matrix([[a**k for a in nodes] for k in range(5)])
    det=mat.det(method="domain-ge")
    v=sp.prod(b-a for a,b in combinations(nodes,2))
    assert sp.cancel(det-v)==0
    print("cotangent, exceptional position and five-mode identities passed")

def groups():
    cases=0
    # Exercise all finite-set inequalities at a relaxed error. Use the exact
    # hypotheses of each implication before checking its conclusion.
    for N in range(2,14):
        for mask in range(1,1<<N,2):
            A={i for i in range(N) if mask>>i&1}
            a=len(A)
            diff=lambda V:{(x-y)%N for x in V for y in V}
            plus=lambda V,W:{(x+y)%N for x in V for y in W}
            B=diff(A)
            if 2*len(B)<3*a:
                assert B==diff(B)
            T={2*i%N for i in A}
            B=diff(T)
            s=max(len(A-{(t-i)%N for i in A}) for t in T)
            H=plus(B,B)
            if 3*(2*a-10*s)>4*a:
                assert H==diff(H)
                sizes=Counter(frozenset((i+b)%N for b in H) for i in A)
                assert len(sizes)<=2
                cost=sum(min(m,len(H)-m) for m in sizes.values())
                assert cost<=8*s
            cases+=1
    print("finite group sets",cases)

def row_blocks():
    # Tags (distance number, list) matched with the reverse order. Three is
    # the list destined for deletion (including unmatched positions).
    cases=0
    for a in range(1,7):
        for b in range(1,6):
            n=2*a+b
            for keep in combinations(range(1,n),2*a):
                v=[None]*n
                for x,y in zip(keep[:a],keep[:a-1:-1]):
                    v[x]=y
                    v[y]=x
                for m in range(1,n+1):
                    lost=0
                    for i in range(n):
                        arr=[(i+j)%n for j in range(m)]
                        if any(v[j] is None for j in arr):
                            lost+=1
                            continue
                        if any((j<=keep[a-1])!=(i<=keep[a-1]) for j in arr):
                            lost+=1
                            continue
                        if any((v[y]-v[x])%n!=n-1 for x,y in zip(arr,arr[1:])):
                            lost+=1
                    assert lost<=m*(2*b+2)
                    cases+=1
    print("reverse-block tests",cases)

def exact_rotations():
    # Rational complex points represented by pairs of integer numerators,
    # with a common denominator. Two reflection axes per displacement.
    def mul(a,b):
        return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def bar(a):return (a[0],-a[1])
    def norm(a):return a[0]**2+a[1]**2
    def sub(a,b):return (a[0]-b[0],a[1]-b[1])
    tests=0
    for b in (3,7,17):
        root=(b*b-1,2*b)
        d=b*b+1
        z=[(1,0)]
        for i in range(55):z.append(mul(z[-1],root))
        def w(i,c=1):
            v=z[abs(i)]
            if i<0:v=bar(v)
            return tuple(a*c*d**(55-abs(i)) for a in v)
        for step in range(1,6):
            def X(i):return w(2*i+1,1+i%step)
            def Y(i):return w(-2*i-1,1+i%step)
            for s in range(0,3*step,step):
                for h in range(15):
                    for g in (1,-1):
                        p=w(-s,g*9)
                        assert norm(sub(X(h),p))==norm(sub(Y(s+h),p))
                        assert X(h+step)==tuple(a//d**(2*step) for a in mul(z[2*step],X(h)))
                        tests+=1
    print("rotation identities",tests)

if __name__=="__main__":
    constants()
    symbols()
    groups()
    row_blocks()
    exact_rotations()
