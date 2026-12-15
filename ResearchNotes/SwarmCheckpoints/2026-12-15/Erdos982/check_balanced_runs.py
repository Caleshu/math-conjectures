"""Independent controls for balanced-runs and balanced-odd.
Use /opt/homebrew/bin/python3.10 -B check_balanced_runs.py
"""
from collections import Counter
from itertools import combinations,product
from math import comb
from check_middle import hull
from check_opposite_cuts import norm,sub
import sympy as S

def fans():
    C=Counter()
    def test(P,hexagonal=False):
        n=len(P); h=(n-1)//2
        assert set(hull(sorted(P)))==set(P) and len(set(P))==n
        D=[[norm(sub(p,q),hexagonal) for q in P] for p in P]
        A=lambda x,y:D[x%n][y%n]
        C["polygons"]+=1
        for i in range(n):
            # These are algebraic identities of signed measures, checked at each basis atom.
            def signed(k):
                return SVector(n,{(k+d)%n:eps for eps in (1,-1) for d in range(eps,eps*(h+1),eps)})
            j=(i+(n+1)//2)%n
            if n%2:
                assert signed(i)+signed(j)==SVector(n,{i:1,j:-1})
                assert signed(i+1)-signed(i)==SVector(n,{i:-1,(i+1)%n:-1,j:2})
            else:
                assert signed(i)==-signed(j)
                assert signed(i+1)-signed(i)==SVector(n,{i:-1,(i+1)%n:-1,j:1,(j+1)%n:1})
            C["shift checks"]+=1
            for s in (1,-1):
                d=lambda x,y:A(i+s*x,i+s*y)
                for l in range(2,n//2+1):
                    targets=set()
                    initial=True
                    nearest=d(0,l)==min(D[i][j] for j in range(n) if j!=i)
                    for t in range(1,l):
                        fwd={d(t,t+j) for j in range(1,h+1)}
                        back={d(t,t-j) for j in range(1,h+1)}
                        matches=[t-j for j in range(1,h+1) if d(t,t-j)==d(t,l)]
                        if fwd==back:
                            assert matches
                            C["covered"]+=1
                        else:initial=False
                        for y in matches:
                            assert y not in targets
                            if y<0:assert d(0,y)<d(0,l)
                            targets.add(y)
                            C["partners"]+=1
                            if nearest and initial:
                                assert y==t-1 and t<=2
                                assert d(t,l)==min(d(t,k) for k in range(n) if k!=t)
                                assert d(t-1,l)<=d(t,l)
                                C["nearest steps"]+=1
    grid=list(product(range(4),repeat=2))
    for n in range(3,9):
        for X in combinations(grid,n):
            P=hull(sorted(X))
            if len(P)==n:test(P)
    more=list(product(range(3),repeat=2))+[(1,3),(3,1),(3,3),(-1,1)]
    for n in range(4,9):
        for X in combinations(more,n):
            P=hull(sorted(X))
            if len(P)==n:test(P,True)
    test([(0,0),(2,0),(3,2),(2,3),(0,2)],True)
    assert C["nearest steps"] and C["partners"]
    print(dict(C))

class SVector(tuple):
    def __new__(cls,n,x):
        return super().__new__(cls,[x.get(i,0) for i in range(n)])
    def __neg__(self):return tuple(-i for i in self)
    def __add__(self,z):return tuple(i+j for i,j in zip(self,z))
    def __sub__(self,z):return tuple(i-j for i,j in zip(self,z))

def algebra():
    # Symmetric formal expansion with independent radial moments and real harmonics.
    S0=[0]+list(S.symbols("S1:6"))
    M=[0]+list(S.symbols("m1:6"))
    T=[0]
    x,y=S.symbols("x y")
    for k in range(1,6):
        poly=S.Poly(((x-1)*(y-1))**k,x,y)
        expression=0
        for (u,v),coef in poly.terms():
            if u!=v:expression+=coef*M[abs(u-v)]
            elif u==k:expression+=coef*S0[k]
            else:expression+=coef*T[u]
        T.append(S.expand(S0[k]-expression))
    assert S.expand(T[3]-2*T[2]+T[1])==14*M[1]+10*M[2]+2*M[3]
    assert S.expand(T[2]-2*T[1])==-4*M[1]-2*M[2]
    # First moment at the two pins and the second-moment shift, odd order.
    A,B,U,V,c,b,d,e=S.symbols("A B U V c b d e",real=True)
    X=(c*U+V)*e-b*U*d
    Y=c*A+B-(c*U+V)*d-b*U*e
    dot=(A-U*d)*X-U*e*Y
    diff=2*dot-b*(A**2+U**2-2*A*U*d)
    assert S.rem(diff-(b*(U*U-A*A)+2*(A*V-B*U)*e),d*d+e*e-1,d)==0
    def second(a,t):
        # L10, L11, L20 in the swapped case, using the necessary e=b/2.
        x1=(c*t+a)/2-t*d
        x3=(c*t**3+a**3)/2-t**3*d
        x2=((2*c*c-1)*t*t+a*a)*d/(2*c)-t*t*(2*d*d-1)
        return 4*a*(x3-a*a*x1)-2*a*a*x2
    rhs=(A*A+B*B)*(c+d)+4*A*B*c*(c-2*d)
    assert S.cancel(c*(second(B,A)-second(A,B)-B**4+A**4)-(A*A-B*B)*rhs)==0
    # Angular bounds for h = 1,2,3. Smallest admissible cos(alpha/2) suffices.
    z=1-S.pi**2/1152
    assert z>10/S.Integer(11) and (4*z*z-1)/3>10/S.Integer(11)
    assert 2+5*(1-S.sqrt(3)/2)<3 and 3*S.sqrt(3)/2>2
    # Even first harmonics after a one-step shift in the cut.
    I=S.I
    w=c+I*b
    diff=c*A+B+I*b*(A+w*B)-w*(c*B+A)
    assert S.rem(S.expand(diff),c*c+b*b-1,c)==0
    print("symbolic signed moments, shifts, angular comparisons OK")

def modular():
    """Reconstruct exact moments from finite-field images of full alternating models.
    The second coordinate in each pair is the image of complex conjugation.
    The check takes the vertices in the polygon directly for the left sides.
    """
    p=2521
    assert S.isprime(p)
    g=S.primitive_root(p)
    C=Counter()
    for n in range(24,170):
        if (p-1)%n:continue
        m=n//2
        h=(n-1)//2
        d=(n+1)//2
        u=pow(g,(p-1)//n,p)
        assert pow(u,n,p)==1 and all(pow(u,j,p)!=1 for j in range(1,n))
        for radius in ([1] if n%2 else [1,2,3,5]):
            def val(j,a,b):
                return (pow(radius if j%2 else 1,a+b,p)*pow(u,(a-b)*j,p))%p
            def raw(i,a,b):
                return sum(val(i+t,a,b)-val(i-t,a,b) for t in range(1,h+1))%p
            def delta(i,a,b):
                R=lambda j:val(i+j,a,b)
                if n%2:return 2*R(d)+2*R(d+1)-R(0)-2*R(1)-R(2)
                return R(d)+2*R(d+1)+R(d+2)-R(0)-2*R(1)-R(2)
            for i in [0,1]:
                data={}
                for a,b in product(range(6),repeat=2):
                    start=raw(i,a,b)
                    base=delta(i,a,b)%p
                    if a!=b:assert start*(pow(u,2*(a-b),p)-1)%p==base
                    else:assert base==0
                    for k in range(12):
                        t=i+2*k
                        data[t,a,b]=raw(t,a,b)
                        assert data[t,a,b]==start*pow(u,2*(a-b)*k,p)%p
                        C["moments"]+=1
                for k in range(12):
                    t=i+2*k
                    for degree in range(1,6):
                        for pin in ([t] if n%2 else [t,t+d]):
                            eq=sum(comb(degree,a)*comb(degree,b)*(-1)**(a+b)*
                               val(pin,degree-a,degree-b)*data[t,a,b]
                               for a in range(degree+1) for b in range(degree+1))
                            assert eq%p==0
                            C["balances"]+=1
            C["models"]+=1
            if n%2:C["odd"]+=1
    assert C["odd"]
    print(dict(C))

if __name__=="__main__":
    fans()
    algebra()
    modular()
