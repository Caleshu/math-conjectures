"""Exact local tests for matching-blocks-20261215.md.
No tests on a finite set of orders are used to exclude arbitrary polygons.
"""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter

def constants():
    eps=Q(1,2**1024)
    n=2**512;R=2**276
    assert 2*(2*R+1)*(1/Q(n)+2*eps)<Q(1,2**232)
    assert 11*Q(49,100)>5
    g=4096**11
    assert g==2**132
    assert 64*g+n*Q(29,64)<n*Q(49,100)
    K=2**120
    assert R//g>2*K+3000
    assert n//K+g<=n//2**119
    assert Q(1,2**110)+8*Q(1,2**119)<Q(1,2**108)
    assert 63*4*2<4096
    assert 3*Q(1,2**108)<Q(1,2**105)
    ell=Q(1,2**15)
    assert Q(1,2**105)/((1-Q(1,2**108))/2*ell**4)+Q(1,n)<2*ell**2
    assert 2*ell**2+128*ell**3<3*ell**2
    assert 7*ell**2/(1-7*ell**2)<Q(1,10**6)
    assert 3*Q(1,2**1026)<eps
    ds=[]
    for I in combinations(range(11),6):
        a,b=sum(I[:3]),sum(I[3:])
        count=Counter(sum(K) for K in combinations(I,3))
        assert count[a]==count[b]==1
        assert a<b<=27 and 3<=b-a<=24
        ds.append(b-a)
    print("shift sets",len(ds),"max degree",max(ds))

def reversals():
    total=0
    # Iterate over all subsets of matched indices and all cyclic reversals
    # without a fixed point. Verify the local block discard argument.
    for n in range(5,13):
        for h in range(2,n+1,2):
            for T in combinations(range(n),h):
                for c in range(1,h,2):
                    f={x:T[(c-i)%h] for i,x in enumerate(T)}
                    for R in range(1,min(n//2,4)):
                        A={x for x in range(n) if all((x+j)%n in f for j in range(-R,R+1))}
                        G={x for x in A if f[x] in A}
                        assert n-len(G)<=2*(2*R+1)*(n-h)
                        for x in G:
                            assert all(f[(x+j)%n]==(f[x]-j)%n for j in range(-R,R+1))
                        total+=1
    print("reversal blocks",total)

def frequencies():
    n=0
    for H in range(3,41):
        for v in range(1,H):
            if 2*v!=H:
                assert len({-H,H,H-2*v,2*v-H})==4
            assert not ({0,H,-H}&{v,v-H,v+H})
            for k in range(1,v):
                # Twice the exponents in the elimination of (5) at v,k
                a=[0,2*v];b=[H,2*k-H];c=[0,2*k];d=[H,2*v-H]
                z=[i+j for i in a for j in b]+[i+j for i in c for j in d]
                assert min(z)==2*k-H and z.count(2*k-H)==1
                assert max(z)==2*v+H and z.count(2*v+H)==1
                n+=1
    print("frequency patterns",n)

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def add(z,w):
    return z[0]+w[0],z[1]+w[1]
def neg(z):return -z[0],-z[1]
def bar(z):return z[0],-z[1]
def rho(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
def norm(z):return z[0]**2+z[1]**2
def pd(z,w):return norm(add(z,neg(w)))
def powers(q,N):
    z=Q(1),Q(0)
    for j in range(N):
        yield z
        z=mul(z,q)
def exceptional():
    # Arbitrary rotations, scales normalized at the first top coefficient.
    N=0
    for i in range(1,8):
        a=rho(Q(i,12))
        b=Q(1,3),Q(i,17)
        q=rho(Q(2*i+1,61))
        D=mul(mul(q,q),bar(a));E=neg(mul(mul(q,b),bar(a)))
        l=list(powers(rho(Q(i,4096)),52))
        for t in range(30):
            P=mul(q,bar(l[t]))
            for j in range(21):
                u=l[j];v=bar(l[j+t])
                X=add(mul(a,mul(u,u)),mul(b,u))
                Y=add(mul(D,mul(v,v)),mul(E,v))
                assert pd(P,X)==pd(P,Y)
                assert norm(P)==norm(a)==norm(D)==1
                assert norm(E)==norm(b)
                N+=1
    print("two-frequency comparisons",N)

if __name__=="__main__":
    constants()
    reversals()
    frequencies()
    exceptional()
