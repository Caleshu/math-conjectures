"""Second verification of the signs from doubled-angles-20261215.md.
Requires SymPy. Eliminate the two intersection coordinates by a resultant.
Work in real Cartesian expressions instead of the complex coefficient algebra.
"""
import sympy as s
from math import comb
x,y=s.symbols("x y",real=True,positive=True)
z,w=s.symbols("z w",nonzero=True)
bar=lambda v:v.subs({z:1/z,w:1/w},simultaneous=True)
D=lambda v,u:(v-u)*bar(v-u)
A=1-z
B=1/w
a=D(A,0)
b=D(B,1)
X=bar(A)/w
V=1+z**2*(w-1)
Y=bar(V)/w
S=D(A,B)
assert s.cancel(D(X,Y)-D(X,1))==0
assert s.cancel(D(V,bar(X))-D(V,0)-(w-z)*(z-1)**2*(z+1)*(w-1)/(z*z*w))==0
assert s.cancel(D(V,1+z*(bar(X)-1))-S-a*b)==0
X2=X/w
assert s.cancel(D(X2,Y)-D(X2,1)-(z-w)*(w-1)**2*(z-1)*(w*z**2+1)/(w*w*z*z))==0
assert s.cancel((S-b).subs(z,-1/w**3)-(1-b)*(1+(w-1/w)**2))==0
print("endpoint identities passed")

dx=1+x*x
dy=1+y*y
# Use the coordinate equations q1*X+q2*Y=(q1^2+q2^2)/2,
# X^2+Y^2=S^2 with (X,Y)=Z-1 and q=V-1.  Work in the indeterminate X.
A1=2*x*x/dx
A2=-2*x/dx
B1=(1-y*y)/dy
B2=-2*y/dy
W1=s.cancel(A1*B1-A2*B2)
W2=s.cancel(A1*B2+A2*B1)
c2=(1-6*x*x+x**4)/dx**2
s2=4*x*(1-x*x)/dx**2
q1=s.cancel(c2*(B1-1)+s2*B2)
q2=s.cancel(s2*(B1-1)-c2*B2)
b2=4*y*y/dy
assert s.cancel(q1*q1+q2*q2-b2)==0
SS=s.cancel((A1-B1)**2+(A2-B2)**2)
X,U=s.symbols("X U")
Y=(b2/2-q1*X)/q2
poly1=s.Poly(s.cancel(X*X+Y*Y-SS),X)
poly2=s.Poly(s.cancel(U-(1+SS-2*W1+2*X*(1-W1)-2*Y*W2)),X)
# Resultant is the quadratic whose roots are the two possible signed
# differences |Z-W|^2-|A|^2. Positive sum and product force both positive.
r=s.Poly(s.resultant(poly1.as_expr(),poly2.as_expr(),X),U)
C,P,Q=r.all_coeffs()
half=s.cancel(-P/(2*C)*dx**3*dy**2)
prod=s.cancel(Q*b2/C*dx**8*dy**6)
# Infer all coefficients by rational interpolation on a Cartesian grid.
for a0 in [half,prod]:
    p=s.Poly(a0,x,y,domain=s.ZZ)
    n,m=p.total_degree(),p.degree(x)
    rows=[[0]*(m+1) for _ in range(n+1)]
    for u in range(n+1):
        d=5*(1+u)
        Yp=s.Rational(3*u,d)
        line=p.eval(y,Yp)
        for v in range(m+1):
            Xp=Yp*v/(1+v)
            rows[u][v]=d**n*(1+v)**m*line.eval(Xp)
    def inv(k):
        cols=[]
        for j in range(k+1):
            co=[1]
            for r in range(k+1):
                if j==r:continue
                co=[p-r*q for p,q in zip([0]+co,co+[0])]
            den=(-1)**(k-j)*s.factorial(j)*s.factorial(k-j)
            cols.append([c/den for c in co])
        return s.Matrix(cols).T
    coeff=inv(n)*s.Matrix(rows)*inv(m).T
    assert all(c.is_integer and c>=0 for c in coeff)
    nz=[c for c in coeff if c>0]
    print("resultant signs",n,m,len(nz),"minimum positive",min(nz))
