"""Finite implication for the odd spatial periods in wave.md."""
from fractions import Fraction
from itertools import product


def profiles():
    a = sorted({Fraction(k,d) for d in range(1,17) for k in range(2*d,4*d+1)})
    out = set()
    for u,v in zip(a,a[1:]):
        x = (u+v)/2
        b = sorted({(-i*x)%1 for i in range(17)}|{1})
        for w,r in zip(b,b[1:]):
            y = (w+r)/2
            out.add(tuple(int(y+i*x) for i in range(17)))
    return sorted(out)


ALLOW = {}
for t,s in product(range(1,9),range(2)):
    D = {4*a+2-s+v+t for a in range(8) if not (a&(t//2))
         for v in range(1 if t%2 else 3)}
    assert min(D)>0 and max(D)<32
    ALLOW[t,s]=D


def count(N,l,z,t,j=0,x=0):
    total=0
    for s in (0,1):
        i=2*t+2*j-s
        for k in range(N[i-1]+1,N[i]+1):
            a=(z-k*l)%32
            if a and a+x in ALLOW[t,s]:
                total+=1
    return total


def base(N,l,z,j=0,x=0):
    return sum(count(N,l,z,t,j,x) for t in (1,2,4))


def prove():
    A=profiles()
    assert len(A)==995
    cases=0
    done=[0]*9
    for N,l,z in product(A,range(1,32,2),range(32)):
        c=base(N,l,z)
        if c>=2:continue
        cases+=1
        total=c
        for t in range(3,9):
            if t%2:
                j=t//2
                for x in range(-j,j+1):
                    v=base(N,l,z,j,x)
                    assert v+c>=2
                    if v<2:
                        # In this case both the central and shifted weights
                        # are one, so they must come from different residues.
                        assert all((k*l-x)%32 for k in range(N[2*j]-1,N[2*j]+2))
            if t!=4:
                total+=count(N,l,z,t)
            if total>=2:
                done[t]+=1
                break
        assert total>=2
    print(len(A),'profiles;',cases,'survivors of the first count;',done)
    assert cases==3804

if __name__=='__main__':
    if not __debug__:raise RuntimeError('use assertions')
    prove()
