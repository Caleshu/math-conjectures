"""Independent numerical and combinatorial checks for equal-steps-20261215.md.

All scalar bounds use fractions. Examples use an exact distance partition for
prescribed radial perturbations, justified below. Does not certify the proof.
"""
from fractions import Fraction as F
from math import gcd

def bounds():
    e=F(1,200)
    assert 66*e/2<F(1,6)
    g0=1-F(3,67)-20*e
    g1=1-F(8,67)-40*e
    assert g0>F('.85') and g1>F('.68')
    assert 15*e/g0<F('.089') and 30*e/g1<F('.221')
    assert 15*e/g1<F('.111')
    z=F('.020')
    assert e+F(1,67)<z and 4*e==z
    d=F('.221')
    assert 1-3*d>6*z/(1-2*d)
    C=(1-2*d)*(1-d)
    a=F('.089')
    assert a+2*z/((1-2*a)*(1-a))<F('.15')
    assert d+2*z/C<F('.314')<F(1,3)
    assert d+2*z/C+1/(34*(1-d))<F('.353')<F(2,5)
    assert F('.111')+4*e/C+1/(34*(1-d))<F(1,5)
    assert F('.8')+F(1,34)+4*e<1
    assert 2*(1-F(3,5)-F(2,67))>F('.74')>140*e
    assert 2*(1-F(3,140)-F(2,140))>360*e
    H=4*F(22,7)*F(2,360)
    assert H<F('.070')
    lo,hi=F('.999'),F('1.006')
    assert 1-H*H/8>lo and 1/(1-F(9,8)*H**2)<hi
    assert F('.708')**2>F(1,2)
    assert (hi-lo)/lo*(hi/lo+F('.708'))<F('.013')
    assert (F('.708')+F('.013'))**2+F('.69')**2<1
    assert F('.013')/F('.69')<F('.020')
    assert F(1,2)-F(1,360)-F(18,360)-16*F('.040')/6>F(1,3)
    assert F(1,12)>F(5,720)
    print('fraction bounds OK')

def sampling():
    # Check the exceptional-step count by direct enumeration.
    for n in range(67,1600):
        steps=range(1,n,2) if n%2==0 else range(n)
        assert sum(n//gcd(2*d,n)<5 for d in steps)<=(4 if n%2==0 else 3)
    # Check the anchor and common-pin maps at several even and odd orders.
    for n in [67,68,69,70,72,76,81,90]:
        e=n%2==0
        m=n//2 if e else n
        for d in [1,7,15]:
            for h in range(-1,2):
                for j in range(-2,3):
                    seen=set()
                    for x in range(n):
                        for b in range(n):
                            p=(x+b+h*d)%n
                            B=(x+2*b+2*j*d)%n
                            A=(x+2*(h-j)*d)%n
                            assert (A+B-2*p)%n==0
                            seen.add((p,B))
                    assert len(seen)==n*n
        for t in range(2 if e else 1):
            w=lambda j:(2*j+t)%n if e else j%n
            for h in [0,1,5,m//2,m-1]:
                tests=[set(),set()]
                for x in range(m):
                    for y in range(m):
                        s=x+y+h
                        pins=[(s+t)%m,(s+t)%m+m] if e else [(s*pow(2,-1,n))%n]
                        both=0
                        for k,(u,v) in enumerate([(x+h,y),(x,y+h)]):
                            a,b=w(u),w(v)
                            if a==b:
                                both+=1
                                assert a in pins
                            for p in pins:
                                assert (2*p-a-b)%n==0
                                tests[k].add((p,a))
                        if both==2:assert h==0 or (e and 2*h==m)
                assert all(len(z)==n*m for z in tests)
    print('1533 order tests and common-pin sampling maps OK')

def orbit(n,extra):
    # At equal angle increments 2pi/n, raise the indicated radii by 1/n^4.
    # Each ray strictly supports its vertex, since
    # 1-cos(2pi/n) >= 8/n^2 > 1/n^4, by the elementary sine lower bound.
    # Squared distances of the regular polygon have consecutive gaps at
    # least 16/n^2. Perturbing both radii by at most 1/n^4 changes a value
    # by at most 8/n^4 + 4/n^8. At the same step, different target radii
    # give different distances because the pin projection is below 1.
    assert F(8,n**2)>F(1,n**4)
    assert F(16,n**2)>2*(F(8,n**4)+F(4,n**8))
    assert len(set(extra))==len(extra)>0
    E=set(extra)
    M=0
    T=0
    for i in range(n):
        row=set()
        for j in range(n):
            k=(2*i-j)%n
            if (j in E)!=(k in E):M+=1
            if j!=i:row.add((min((j-i)%n,(i-j)%n),j in E))
        T+=len(row)
    # Count independently from parities of targets.
    if n%2:M2=2*len(E)*(n-len(E))
    else:
        s=[sum(j%2==t for j in E) for t in (0,1)]
        M2=4*sum(a*(n//2-a) for a in s)
    assert M==M2
    b=len(E)
    assert 2*b*(n-3*b-2)<=M and T>n*(n-1)//2
    assert T==n*(n//2)+M//2
    if 200*M<=n*n:assert 360*b<=n
    print('order, exceptions, failed comparisons, in regime, sum margin',
          n,b,M,200*M<=n*n,T-n*(n-1)//2)

if __name__=='__main__':
    bounds()
    sampling()
    for n in [67,100,359,360,361,396,397,398,399,400,401,500,600]:
        orbit(n,[0])
    for n in [798,799,800,801,840]:
        orbit(n,[0,2])
        orbit(n,[0,1])
