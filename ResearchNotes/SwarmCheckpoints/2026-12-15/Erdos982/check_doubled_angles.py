"""Exact signs in the doubled-angle exclusion. Standard Python, no imports
outside the standard library. A pair of coefficient dictionaries represents
a complex bivariate polynomial. The real positive denominator is common.
"""
from math import comb


def add(*ps):
    r={}
    for p in ps:
        for k,v in p.items():r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def sc(p,v):return {k:v*w for k,w in p.items() if v*w}
def sub(p,q):return add(p,sc(q,-1))
def mul(*ps):
    r={(0,0):1}
    for p in ps:
        b={}
        for (i,j),c in r.items():
            for (a,d),f in p.items():
                k=(i+a,j+d)
                b[k]=b.get(k,0)+c*f
        r={k:v for k,v in b.items() if v}
    return r
def sq(p):return mul(p,p)
def conj(z):return z[0],sc(z[1],-1)
def cm(z,w):
    return sub(mul(z[0],w[0]),mul(z[1],w[1])),add(mul(z[0],w[1]),mul(z[1],w[0]))
def cs(z,w):return sub(z[0],w[0]),sub(z[1],w[1])
def scale(z,f):return mul(z[0],f),mul(z[1],f)
def norm(z):return add(sq(z[0]),sq(z[1]))

one={(0,0):1}
x={(1,0):1}
y={(0,1):1}
dx,dy=add(one,sq(x)),add(one,sq(y))
z=(sub(one,sq(x)),sc(x,2))
w=(sub(one,sq(y)),sc(y,2))
# dx dy denominators for A,B. T = |B-A|^2 with denominator dx^2 dy^2.
A=scale(cs((dx,{}),z),dy)
B=scale(conj(w),dx)
T=norm(cs(B,A))
b=mul(sc(sq(y),4),sq(dx),dy)
# W = A / w with denominator dx dy, V-1 = q with denominator dx^2 dy.
W=cm(cs((dx,{}),z),conj(w))
q=cm(cs(w,(dy,{})),cm(z,z))
# q (1 - conjugate W), denominator dx^3 dy^2
qW=cm(q,cs((mul(dx,dy),{}),conj(W)))
D0=add(mul(dx,sq(mul(dx,dy))),mul(dx,T),sc(mul(W[0],sq(dx),dy),-2),qW[0])
D1=sc(qW[1],-1)
disc=sub(mul(b,sq(D0)),mul(sub(sc(T,4),b),sq(D1)))
# Substitute y=3s/(5(1+s)), x=y*t/(1+t), with s,t>0.
# Clear by (5(1+s))**n * (1+t)**m where n=total degree, m=x degree.
def positive(p):
    n=max(i+j for i,j in p)
    m=max(i for i,j in p)
    r={}
    for (i,j),v in p.items():
        d=i+j
        z=v*3**d*5**(n-d)
        for a in range(n-d+1):
            for b in range(m-i+1):
                k=(a+d,b+i)
                r[k]=r.get(k,0)+z*comb(n-d,a)*comb(m-i,b)
    assert min(r.values())>=0 and max(r.values())>0
    return n,m,sum(v>0 for v in r.values())
if __name__=="__main__":
    print("D0",positive(D0))
    print("discriminant",positive(disc))
