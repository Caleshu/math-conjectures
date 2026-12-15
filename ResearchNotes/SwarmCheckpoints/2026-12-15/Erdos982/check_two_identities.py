"""Exact tests of selected calculations in six-exceptions and two-identities.

Run with /opt/homebrew/bin/python3.10 -B check_two_identities.py.
The field and geometric proofs do not follow from a finite test.
"""
import sympy as S
from math import comb

def symbolic():
    ui,uj,z,a,b,vj,h1,h2,d1,d2 = S.symbols("ui uj z a b vj h1 h2 d1 d2")
    h = h1*d1+h2*d2
    delta = z-vj-(uj-ui)*h
    left = S.Matrix([[z,-1,ui*h1,ui*h2,-h1,-h2]])
    right = S.Matrix([1,vj,d1,d2,uj*d1,uj*d2])
    assert S.expand((left*right)[0]-delta)==0
    E0 = (ui-a)*(z-b)-(uj-a)*(vj-b)
    E1 = (ui-a)*h-(vj-b)
    assert S.expand(E0-(uj-ui)*E1-(ui-a)*delta)==0
    D = S.Matrix(2,2,S.symbols("x0:4"))
    A = S.Matrix(2,2,S.symbols("y0:4"))
    assert S.expand((A-D).det()-A.det()-D.det()+S.trace(D.adjugate()*A))==0
    x,y,s,t = S.symbols("x y s t")
    L,M,N,O = S.symbols("L M N O")
    # Reflection in one ordinary comparison and same orientation respectively.
    poly = S.Poly((x-L*y-M)*(y-N*x-O),x,y)
    assert poly.coeff_monomial(x*x)==-N
    poly = S.Poly((x-L*x-M)*(y-N*y-O),x,y)
    assert S.expand(poly.coeff_monomial(x*y)-(1-L)*(1-N))==0
    # Genuine split in characteristic zero.
    w = x**2+(s-x)*(t+y)
    wc = y**2+(t-y)*(s+x)
    assert S.expand((w-x*x)*(wc-y*y)-(s*s-x*x)*(t*t-y*y))==0
    lift = {x:s,y:-t}
    assert w.subs(lift)==s*s and S.expand(wc.subs(lift)-t*t)==4*s*t
    assert all(S.diff(w,m).subs(lift)==0 for m in (s,t))
    # A nonconstant unit in the translation case, shifting x to x+2.
    B=(s+S.I*t)/(s-S.I*t)
    w=x+B*(s-x)
    assert S.cancel(w-(x+2+B*((s+2-2/B)-(x+2))))==0
    print("Symbolic rank identity, determinant, orientation and split tests passed.")

def poly_roots(roots,p):
    a=[1]
    for r in roots:
        b=[0]*(len(a)+1)
        for j,c in enumerate(a):
            b[j]=(b[j]-r*c)%p
            b[j+1]=(b[j+1]+c)%p
        a=b
    return a

def mult(f,g,p):
    out=[0]*(len(f)+len(g)-1)
    for i,u in enumerate(f):
        for j,v in enumerate(g):
            out[i+j]=(out[i+j]+u*v)%p
    return out

def value(f,x,p):
    return sum(v*pow(x,j,p) for j,v in enumerate(f))%p

def split_trials():
    tested=lifts=0
    for n in range(2,12):
        p = next(i for i in range(n*100+1,10**6,n) if S.isprime(i))
        root = pow(int(S.primitive_root(p)),(p-1)//n,p)
        assert pow(root,n,p)==1 and all(pow(root,j,p)!=1 for j in range(1,n))
        full=[p-1]+[0]*(n-1)+[1]
        for mask in range(1,2**n-1):
            I=[j for j in range(n) if (mask>>j)&1]
            J=[j for j in range(n) if not (mask>>j)&1]
            # The four products of linear factors in the homogeneous model.
            C=poly_roots([pow(root,j,p) for j in I],p)
            D=poly_roots([pow(root,-j,p) for j in J],p)
            Cc=poly_roots([pow(root,-j,p) for j in I],p)
            Dc=poly_roots([pow(root,j,p) for j in J],p)
            assert mult(C,Dc,p)==mult(D,Cc,p)==full
            # A mixed power can vanish, so use the actual coefficient ranks.
            r=sum(int(v!=0) for v in C)
            s=sum(int(v!=0) for v in D)
            assert min(r,s)>=2
            # C(z,x)*D(t,y) has independent powers on both sides.
            assert len({(i,j) for i,u in enumerate(C) for j,v in enumerate(D) if u*v})==r*s
            # Every choice of opposite assigned roots gives a bad branch.
            for i in I:
                for j in J:
                    c=pow(root,i,p)
                    d=pow(root,-j,p)
                    assert value(C,c,p)==value(D,d,p)==0
                    assert value(Cc,d,p)*value(Dc,c,p)%p!=0
                    lifts+=1
            tested+=1
    print("Finite-field factor tests",tested,"opposite branch pairs",lifts)

if __name__=="__main__":
    symbolic()
    split_trials()
