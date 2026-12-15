"""Algebraic checks for moving-centres, ten-centres and power-average.
Run /opt/homebrew/bin/python3.10 -B check_power_average.py.
These check particular identities, not the large-order theorem."""
from fractions import Fraction as Q
from math import comb
import sympy as sp


def pencil_checks():
    a,b,c,d,X,Y,mu,rho = sp.symbols('a b c d X Y mu rho')
    mat = sp.Matrix([[a,b],[c,d]])
    M = mat.T*mat
    u = sp.Matrix([X,Y])
    def det(P,Q):
        return sp.Matrix.hstack(P,Q).det()
    e1,e2 = sp.eye(2).columnspace()
    # The two linear equations for matching gradients with substituted b:
    # M*xi + dmu*u + mu*(J^t*(dB)*u - xi) = 0
    # Preserve a general first derivative tensor for each of two directions.
    A=sp.Matrix(2,2,sp.symbols('k0:4'))
    B=sp.Matrix(2,2,sp.symbols('k4:8'))
    eq1=det(u,M*e1+rho*u+mu*(A*u-e1))
    eq2=det(u,M*e2+rho*u+mu*(B*u-e2))
    P=sp.Poly(sp.resultant(eq1,eq2,mu),X,Y)
    assert 2<=P.total_degree()<=3
    assert all(sum(e)>=2 for e in P.monoms())
    quadratic=sum(k*X**i*Y**j for (i,j),k in P.terms() if i+j==2)
    assert sp.expand(quadratic-det(u,M*u))==0
    assert all(2*j+(3-j)**2<10 for j in range(4))
    # Independent Apollonius elimination at normalized moving centres
    # (0,0), (1,0), (C,D) and squared scale ratios V,H including 1.
    C,D,V,H,t=sp.symbols('C D V H t')
    f1=X*X+Y*Y-t
    f2=(X-1)**2+Y*Y-V*t
    f3=(X-C)**2+(Y-D)**2-H*t
    sol=sp.solve([f2-f1,f3-f1],[X,Y])
    poly=sp.Poly(f1.subs(sol),t)
    assert sp.simplify(poly.nth(2)-((1-V)**2/4+((1-H)-C*(1-V))**2/(4*D**2)))==0
    assert poly.nth(1).subs({V:1,H:1})==-1
    print("Gradient resultant, common-factor count and Apollonius elimination passed.")


def counts():
    S,h,I,u,t,f=sp.symbols('S h I u t f')
    G = S+(h-S)**2/(h-S+2*I)
    for var,target in [(S,4*I**2),(h,(h-S)*(h-S+4*I)),(I,-2*(h-S)**2)]:
        assert sp.cancel(sp.diff(G,var)*(h-S+2*I)**2-target)==0
    subst={h:1+t,S:sp.Rational(1,2)-f,I:1-2*f}
    N=sp.cancel(((2*G-h)*(h-S+2*I)).subs(subst))
    assert sp.expand(N-(t*t-t/2+sp.Rational(1,2)+f*(5*t-3)+8*f*f))==0
    # Nonnegative identity proving the uniform margin.
    cert = ((1+t)**2/16 + sp.Rational(15,16)*(t-sp.Rational(1,3))**2+
            sp.Rational(5,96)+5*f*t+8*(f-sp.Rational(3,16))**2)
    assert sp.expand(N-cert)==0
    q,a,g=sp.symbols('q a g')
    n=q-a+g
    T=q*(q-1)/2-a*q/2-a*a+g*(q-a-336*(a+1))-g*(g-1)+g*(q/4-a/2)
    U=a*(q/2-sp.Rational(1,2)-3*a/2)+g*(q/4-sp.Rational(669,2)-3*g/2-sp.Rational(673,2)*a)
    assert sp.expand(T-n*(n-1)/2-U)==0
    delta=Q(1,10**6)
    assert Q(1,4)-Q(669,2*10**7)-Q(673,2)*delta > Q(248,1000)*(1+delta)
    assert Q(1,2)-675*delta>Q(49,100)*(1+delta)
    # Test integer Cauchy inequality against actual class sizes
    # at all (z,r,b,h_0) in a finite range with the stated quotas.
    # Given h total incidences, S singleton lower bound, remaining classes
    # of size >=2 and I pair budget, minimize the number by balancing.
    samples=0
    for r in range(1,34):
        for z in range(1,r+1):
            total=z*(r-1)
            for bh in {b*(z-b) for b in range(z+1)}:
                reserve=(z*z+1)//2-bh
                pairs=z*z-2*bh
                if reserve>total:continue
                allowed=(49*r*z-96*z+95)//96
                # Every list with too few classes violates at least one quota.
                k=allowed-1
                if k<reserve or k>=total:continue
                if k==reserve:continue
                if total-reserve>k-reserve:
                    low,up=divmod(total-reserve,k-reserve)
                    minI=(k-reserve-up)*comb(low,2)+up*comb(low+1,2)
                    assert minI>pairs
                    samples+=1
    print("Counts, nonnegative identity and finite stability algebra passed. Integer quotas:",samples)


def exponents():
    v,sig,eps=300,-6008,-6009
    n=1000*10**17*v
    K,h,M=400*v,800*v,30*v
    d0=10**17*v
    beta=-10**14*v
    def upper(*terms):return max(terms)+(len(terms)-1).bit_length()
    for m in (83530,83539):
        discard=upper(2-K,4+h-eps-n,8-eps-K,100*v-n,1+100*v+h-n,3+100*v-K,3+K+m.bit_length()-h)
        assert discard < sig-2-M
        alpha=sig-2-M-(2*m+2)*h
        assert alpha > -140000000*v
        u=55+3*m
        assert u<251000 and (alpha-2)*(u+2)-2-5*4*m>beta
        assert 1+5*2*m<3000*v
        assert beta-M > -d0
    d=2+3000*v
    assert 2*(4-beta)+2*d < n
    assert 1+2*83530*(2+d)<10**9*v
    assert 2*beta-5-10**9*v > -d0
    assert 83539-9-4==83530-4==83526
    assert 5000*2<2**20 and sig+20<-300
    print("Mixed and unrestricted block dimensions, losses and exponents passed.")


if __name__=='__main__':
    pencil_checks()
    counts()
    exponents()
