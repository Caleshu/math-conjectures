"""Exact arithmetic and differential sanity checks for the paired and effective drafts.

Run with python3 -B check_effective.py. No filesystem or network dependencies.
The checks do not constitute verification of the general incidence arguments.
"""
from fractions import Fraction as F
from math import comb
from itertools import product

m = 83526
t = 4*m
assert 17**4 + 5 == m
assert 6*m+11 < 2**t
# Uniform powers in product extraction and rich motions for B >= 2**100000.
assert (6*m+11+2**t)*2**t < 2**(3*t)
assert 281 + 198*(3+2**(3*t)) < 2**(4*t)
assert 75 + 53*(3+2**(3*t)) < 100*2**(4*t)
# Write B=2**100000*d**16, d>=2, and use n>=B**100, h=B**2
# in the monotone upper estimates. All positive powers of d in these checks
# are dominated by higher negative powers coming from B.
d = 2
B = 2**15000*d**16  # conservative lower bound, replace B**positive by B
la = F(1,2**300)
theta = la**20
ell = F(1,2**15)
assert theta == F(1,2**6000) and la == ell**20
sigma = theta/16
eps = theta/32
assert F(4,B) + 10/(eps*B) + 220/(eps*B) < sigma/8
assert F(6*m,B) < sigma/16
assert F(8*d**2+4*d**3,B) + F(192*d**6,B) < sigma/2
assert (sigma/16)*B > 1 and sigma/4*B > d**8
# Paired coefficient and order estimates
assert 6*28*9+48*9 <= 2000
assert 8*2304*28*9*9 < 350**3
assert 40+600+2*2000*4+2*500*7 < 10**5 and 4**4 <= 7**3
# d^45 n^-2 and d^95 n^-5 decrease with d in n>=B^100.
assert 2*10**5*d**14 < theta*B
assert eps/(1-2*eps) + sigma + F(1,B) < theta
assert 10*d**2 < theta/2*B
assert 3*(la+3*theta) < F(45,100)**2
assert (1-10*la**14)*(1-10*la**14-F(3,100)) > F(8,10)
assert F(8,10)*la**2-sigma > la**2/2+2*theta
assert 2*la*(la+theta+F(2,B)) + 2*theta < 4*la**2
assert 4*la+F(2,B)+2*theta < 5*la
assert 5*la/ell**6 == 5*ell**14
assert 4*la + 5*ell**14 < ell**2

piup = F(22,7)
for L in (la,ell):
    # For all n>=L^-6, r>=Ln/4
    assert 2*(30/L+2)*L**4 <= 64*L**3
    assert F(30,12) > 1/(1-64*L**3)
    assert 2*piup*(64*L**3+4*L**5) < 500*L**3
    assert 4*L/100/(1-64*L**3)/3+4*L**6 < F(3,100)*L
    G = 500*L**3
    assert 1/(1-G**2/2) < 1+10**6*L**6
    assert (1-G**2/2)*(1-G**2/8) > 1-(4*G)**2/2+(4*G)**4/24
    assert (1-10**6*L**6)*(L/100-(L/100)**3/6)/3-2000*L**3 > L/1000
assert (F(1,2)-ell**2)*(1-64*ell**3) > F(1,2)-2*ell**2
assert (F(1,2)+2*ell**2)/(1-64*ell**3) < F(1,2)+4*ell**2
assert 128*ell**3+2*ell**2 < 3*ell**2
assert 6*ell**2+4*la+5*ell**14 < 7*ell**2
assert 7*ell**2/(1-7*ell**2) < F(1,10**6)
assert 4*3*10**6*ell**6+2*piup*5*ell**2/(F(1,2)-ell**2) < 100*ell**2
assert 3*(ell**6+100*ell**2/3) < F(1,2)-6*ell**2
H = 4*piup*(F(1,10**6)+F(1,10**7))
assert H < F(2,10**5)
a = F(1,10**8)
assert 1/(1-H**2/2) < 1+a
assert 2*a/(1-a)*((1+a)/(1-a)+1) < 5*a
x = F(1,4)-F(1,10**5)
assert x-x**3/6 > F(1,5)
assert 1-F(1,6)-F(2,10**7)-F(1,10**6) > F(83,100)
assert 16*(F(1,10**7)+F(2,10**5)/6) < F(1,100)
for q,f,g in product([10**7,10**9],range(11),range(11)):
    n=q-f+g
    diff = comb(q,2)-F(f*q,2)-f*f+F(4,5)*g*q-g*(g-1)+g*(F(q,4)-F(f,2))-comb(n,2)
    assert diff == f*(F(q-1-3*f,2))+g*(F(q,20)+F(3-3*g,2))+F(f*g,2)
    assert (diff>0) == (f+g>0)
print("Cutoff exponents, arc budgets, disk and grid inequalities OK")

# Independent calculation of J via the equal-distance relation on a trochoid.
# Z(t) is the rational unit circle parametrisation, X(t)=Z(t)^2+b Z(t)
# and W(w)=Z(w)=-Z(u)Z(v) for w=(uv-1)/(u+v). In these coordinates
# J should equal 2w/(1+w^2), by the addition formula for the tangent.
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d, a*d+b*c
def scale(x,r):
    return tuple(r*a for a in x)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def circle(t):
    r=1+t*t
    return ((1-t*t)/r,2*t/r),(-4*t/r**2,2*(1-t*t)/r**2),((12*t*t-4)/r**3,4*t*(t*t-3)/r**3)
def trochoid(t,b):
    z,zt,_=circle(t)
    return mul(z,add(z,b)),mul(zt,add(scale(z,2),b))

trials=0
for b in [(F(1,3),F(2,7)),(F(2),F(-1,5)),(F(11,7),F(3,11))]:
    for i,j in product(range(-15,16),repeat=2):
        u,v=F(i,7),F(j,11)
        if u+v==0 or u==v:
            continue
        w=(u*v-1)/(u+v)
        p,dp,ddp=circle(w)
        X,dx=trochoid(u,b)
        Y,dy=trochoid(v,b)
        assert dot(sub(X,p),sub(X,p)) == dot(sub(Y,p),sub(Y,p))
        Fu,Fv,Fw=2*dot(sub(X,p),dx),-2*dot(sub(Y,p),dy),2*dot(sub(Y,X),dp)
        if Fu*Fv*Fw==0:
            continue
        Fuw,Fvw,Fww=-2*dot(dx,dp),2*dot(dy,dp),2*dot(sub(Y,X),ddp)
        assert -Fu/Fw==(1+v*v)/(u+v)**2 and -Fv/Fw==(1+u*u)/(u+v)**2
        assert Fuw/Fu+Fvw/Fv-Fww/Fw == 2*w/(1+w*w)
        trials+=1
print("Noncircular additive-branch differential checks",trials)
