"""Small exact checks of prime-range-20261215.md, standard library."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement, product
from random import Random
stats=Counter()
rng=Random(98215)

def endpoints():
    polys=[
    (1,264,28882,1720056,61209693,1334222232,17367447288,122764982480,356577215856),
    (4,739,59985,2652627,66135423,885731278,5341132696,6957796368)]
    # Each degree is at most eight after clearing the displayed denominator.
    # More evaluations than the degree certify the identities.
    for z in range(20):
        p=z+31
        A=F(p+3,p-1)
        H=1+F(p,p-9)
        T=F(3*p,4)-8
        D=2*p*T/((p-9)*(p-T))
        den=[4*(p-9)**3*(p-8)*(p-1)*(p+32)**2,
             (p-9)**3*(p-1)*(p+32)**2*(3*p-32)]
        for j,t in enumerate([F(p-8,2),T]):
            y=F(3*p,4)-A*t-F(p-1,p-9)-D**2*H/p-F(2*(p-1),t)
            val=sum(v*z**i for i,v in enumerate(reversed(polys[j])))
            assert y>0 and y*den[j]==val
            stats['cleared endpoints']+=1
    # For q=p**(1/4)>60.
    assert 25**4*2**3 < (4*11)**4
    assert 11+F(25,60**2)+F(2,60**3) < F(111,10)
    assert F(74,100)*(16-F(5,60**3)) > F(111,10)
    # For the endgame in the conic draft, q=N**(1/4)>24.
    q=24
    assert 1/(4-F(2,q))<F(26,100)
    assert (F(156,100)+F(4,q))*(2+F(52,100*q)+F(1,q*q))<4

def progression(p):
    # Normalize delta=1. Test all multisets, allowing repetitions.
    for size in range(2,p):
        for data in combinations_with_replacement(range(p),size):
            stats['multisets']+=1
            c=Counter(data)
            for r in c:
                new=c.copy()
                new[r]-=1
                remain=c.copy()
                for k,v in new.items():
                    remain[(k+1)%p]-=v
                if min(remain.values())<0: continue
                assert sum(remain.values())==1
                assert list(remain.elements())==[(r-size+1)%p]
                assert c==Counter((r-j)%p for j in range(size))
                assert (r*size-sum(data)-size*(size-1)//2)%p==0
                stats['progressions']+=1

def projection(p,r):
    field=list(product(range(p),repeat=r))
    for kind in range(6):
        b={x:rng.randrange(kind+1)+int(x[0]==0) for x in field}
        n=sum(b.values())
        total=0
        for alpha in field:
            weights=Counter()
            for x,v in b.items():
                weights[sum(i*j for i,j in zip(x,alpha))%p]+=v
            total+=sum(v*v for v in weights.values())
        assert p*total==len(field)*(n*n+(p-1)*sum(v*v for v in b.values()))
        stats['projection averages']+=1
        def sub(x,y):
            return tuple((a-b)%p for a,b in zip(x,y))
        def add(x,y):
            return tuple((a+b)%p for a,b in zip(x,y))
        def scale(t,x):
            return tuple((a*t)%p for a in x)
        def miss(u):
            return sum(max(0,v-b[sub(scale(2,u),x)]) for x,v in b.items())
        def moved(t):
            return sum(max(0,v-b[sub(x,t)]) for x,v in b.items())
        z=(0,)*r
        u=(1,)+(0,)*(r-1)
        v=(0,1)+(0,)*(r-2)
        f=scale(2,u)
        g=scale(2,v)
        assert moved(f)<=miss(z)+miss(u)
        assert moved(g)<=miss(z)+miss(v)
        retained=0
        for i,j in product(range(p),repeat=2):
            shift=add(scale(i,f),scale(j,g))
            assert moved(shift)<=min(i,p-i)*moved(f)+min(j,p-j)*moved(g)
            retained+=sum(b[x] for x in field if b[add(x,shift)])
            stats['two-dimensional shifts']+=1
        assert retained<=n*sum(1 for x in field if b[x])<=n*n

def parity(p):
    for sample in range(100):
        a=[rng.randrange(1,p+2) for i in range(p)]
        n=sum(a)
        t=F(n,p)
        W=sum(abs(u-v) for i,u in enumerate(a) for v in a[:i])
        assert p*sum(max(v-t,0) for v in a)<=W
        pairs=[((j+k)*pow(2,-1,p))%p for j,u in enumerate(a)
               for k,v in enumerate(a[:j]) if abs(u-v)==1]
        assert 4*len(pairs)<=p*p
        assert sum(a[i] for i in pairs)<=F(p*p,4)*t+F(p-1,2*p)*W
        stats['parity vectors']+=1

if __name__=='__main__':
    endpoints()
    for p in [3,5,7,11]:
        progression(p)
    for p,r in [(3,2),(3,3),(5,2),(5,3),(7,2)]:
        projection(p,r)
    for p in [5,17,31,43,97]:
        parity(p)
    print(dict(stats))
