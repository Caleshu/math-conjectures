"""Exact arithmetic and independent index checks for propagation-20261215.md.

The samples verify local shell identities. Their partial polygon lists need not
satisfy global matching hypotheses. No inference to arbitrary polygons is made
by testing finitely many samples.
"""
from fractions import Fraction as Q
from itertools import product

P=(Q(0),Q(0))
R=(Q(1),Q(0))

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]

def conj(z):
    return z[0],-z[1]

def dist(z,w):
    x,y=sub(z,w)
    return x*x+y*y

def rot(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)

def orient(z,w,v):
    a,b=sub(w,z)
    c,d=sub(v,z)
    return a*d-b*c

def geo(t,u,K):
    g,b=rot(t),rot(u)
    def F(z):return add(R,mul(g,conj(sub(z,R))))
    def G(z):return mul(conj(b),conj(z))
    A,B=F(P),G(R)
    X,V=G(A),F(B)
    assert dist(A,V)==dist(X,B)==dist(P,R)==1
    assert dist(V,conj(X))-dist(X,R)==dist(P,A)*dist(R,B)>0
    V2=add(R,mul(mul(g,g),conj(sub(B,R))))
    X2=mul(mul(conj(b),conj(b)),conj(A))
    assert dist(V2,A)==dist(X2,B)==dist(A,B)<1
    U={1:P}
    L={}
    C={1:B}
    w=0
    for k in range(1,K+1):
        L[k]=F(U[k])
        U[k+1]=G(L[k])
        C[k+1]=G(F(C[k]))
        if k==1:continue
        assert 0<U[k][0]<1 and U[k][1]>0
        assert 0<L[k][0]<1 and L[k][1]<0
        assert dist(R,U[k-1])>dist(R,U[k])>dist(R,U[k+1])
        assert dist(P,U[k-1])<dist(P,U[k])<dist(P,U[k+1])
        assert dist(A,U[k-1])==dist(A,L[k])==dist(P,U[k])
        assert dist(V,U[k-1])==dist(B,L[k-1])==dist(R,U[k])
        assert dist(V,conj(U[k]))>dist(R,U[k])
        assert dist(V,L[k])==dist(B,U[k])==dist(R,U[k-1])
        assert dist(X,U[k+1])==dist(P,U[k])
        assert dist(X,U[k])==dist(P,U[k-1])
        if k>2:
            assert dist(V,U[k-2])==dist(R,U[k-1])
            assert dist(X,L[k-2])==dist(P,U[k])
        # Split the angle from the reflected upper point to the ideal lower
        # one using half-tangent t/2, and test the forbidden open interval.
        D=add(R,mul(rot(t/2),sub(conj(U[k]),R)))
        assert dist(A,D)<dist(P,U[k])
        assert dist(V,U[k-1])<dist(V,D)<dist(V,L[k])
        for i in range(1,k+1):
            assert dist(C[k],U[i])==dist(R,U[k-i+1])
        assert dist(C[k],U[k])==1
        assert orient(U[k],U[k+1],B)<0
        assert orient(B,C[k],U[k])<0
        w+=1
    return w

def index_check(m):
    # Work solely with the partial matching permutations, never with
    # coordinates. Confirm that every invocation is on an established pair.
    n=2*m-1
    def U(j):return j-1
    def L(j):return n-j
    fs={U(m):U(m)}
    gs={U(1):U(1)}
    def F(j):
        fs[U(j)]=L(j)
        fs[L(j)]=U(j)
    def G(j):
        gs[U(j+1)]=L(j)
        gs[L(j)]=U(j+1)
    F(1);F(m-1);G(1);G(m-1)
    for k in range(2,m//2+1):
        assert fs[U(k-1)]==L(k-1)
        assert gs[U(k)]==L(k-1)
        F(k);G(m-k)
        if 2*k==m:break
        for i in range(1,k+1):
            c,x=L(m-k),U(i)
            for _ in range(i-1):
                c,x=fs[gs[c]],fs[gs[x]]
            assert x==U(1)
            l=k-i+1
            assert c==L(m-l)
            h,p=L(m-1),U(1)
            for _ in range(l-1):
                h,p=gs[fs[h]],gs[fs[p]]
            assert h==c and p==U(l)
        G(k);F(m-k)
    assert len(fs)==len(gs)==n
    assert all(gs[fs[j]]==(j+1)%n for j in range(n))

if __name__=="__main__":
    print("rational shells",sum(geo(Q(a,1500),Q(b,1500),10)
                                 for a,b in product(range(3,24,2),repeat=2)))
    for m in range(4,102):index_check(m)
    print("index orders",98)
