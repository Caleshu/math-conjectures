"""Exact integer checks for residue-reflections-20261215.md and midpoint-labels.
No external packages. These finite checks do not prove the universal bounds.
"""
from itertools import product,combinations
from math import gcd

def reflection(a):
    p=len(a)
    return sum(ai*sum(max(0,aj-a[(2*i-j)%p]) for j,aj in enumerate(a))
               for i,ai in enumerate(a) if ai)

def checks(p,lim):
    proper=full=single=0
    for tail in product(range(lim+1),repeat=p-1):
        if max(tail)==0:continue
        for a0 in range(max(tail),lim+1):
            a=(a0,)+tail
            n=sum(a)
            Q=sum(x*x for x in a)
            E=reflection(a)
            if min(a)==0:
                proper+=1
                assert E-Q>=-a0*max(0,2*a0-n)
                if 2*a0<=n:assert E-Q>=(a0-max(tail))*(n-2*a0)
            else:
                full+=1
                if min(a)==1 and 2*a0<n:
                    single+=1
                    assert E-Q+n>=0
                r=tuple(z-1 for z in a)
                sizes=[sum(z>=k for z in r) for k in range(1,max(r)+1)]
                assert E-Q+n==reflection(r)-sum(z*z for z in r)+sum(s*(p-s-1) for s in sizes)
            cap=0
            for i in range(p):
                for j in range(p):
                    k=(2*i-j)%p
                    if k<=j:continue
                    assert i==0 or {j,k}-{0,i,(-i)%p}
                    cap+=min(a[i]*min(a[j],a[k]),2*a[j]*a[k])
            b=n-a0
            assert cap<=b*b-sum(t*t for t in tail)
    print('prime, proper, full, full singleton requiring estimate',p,proper,full,single)

def layer_checks(p):
    masks={}
    for mask in range(1,2**p-1,2):
        s=[i for i in range(p) if (mask>>i)&1]
        m=[sum(1 for x in s if not ((mask>>((2*i-x)%p))&1)) for i in range(p)]
        assert m.count(0)<=1
        masks[mask]=(s,m)
    n=0
    for f,(F,mf) in masks.items():
        d=f
        while d:
            if d&1 and d!=1:
                D,md=masks[d]
                surplus=sum(md[i] for i in F)+sum(mf[i] for i in D)-2*len(D)
                assert surplus>=(len(F)-2)*(md[0]==0)+(len(D)-2)*(mf[0]==0)
                n+=1
            d=(d-1)&f
    print('prime, nested layer comparisons',p,n)

def ordered():
    num=0
    for n in range(2,100):
        for l in range((n//2)+1):
            for r in range(l+1):
                a=n-l-r
                if a<=0 or l+r==0:continue
                # exact median identity
                assert n*n-2*(a*a+l*l+r*r+a*r)==a*(n-2*a)+(l-r)*(n-2*l)
                b=l+r
                if a>b:
                    if a<=2*b:g=(a-b)*(3*b-a);h=6 # f*b*b = g/h
                    else:g=(a-b)*b*b;h=2*(a+b)
                    assert 2*g+h*(2*l*r-a*r)>=0 or 4*g>=h*(l*l+r*r)
                num+=1
    print('ordered median triples',num)

if __name__=='__main__':
    ordered()
    for p in [5,7,11,13]:layer_checks(p)
    for p,k in [(5,9),(7,4),(11,2)]:checks(p,k)
