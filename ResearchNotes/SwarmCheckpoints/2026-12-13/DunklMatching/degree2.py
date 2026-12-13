"""Integer certificate for the weighted forest inequality with D normalization."""
from math import comb,prod
from itertools import product

def F(x,y,z,u):
    m=x+1
    S=x+y+2
    r=S+1+z
    d=S+comb(m,2)+u
    p=r-2
    return (2*(p*p+8)*p*(r+1)*(d-1)-12*p*p*(r+1)
            +4*r*(r-4)*(d-1)**2
            -2*p*p*(r+1)*(m*(2*d-S)-S+3*m*(S-m)))

def difference(a,b):
    # Forward difference of multi-order b at the lattice point a.
    val=0
    for k in product(*(range(j+1) for j in b)):
        point=tuple(x+y for x,y in zip(a,k))
        val+=(-1)**(sum(b)-sum(k))*prod(comb(n,r) for n,r in zip(b,k))*F(*point)
    return val

for i in range(4):
    a=(i,3-i,0,0)
    c=[difference(a,b) for b in product(range(7),repeat=4) if sum(b)<=6]
    assert len(c)==210 and min(c)>=0
    assert len([v for v in c if v])==111
    print('shift',a,'constant',c[0],'smallest positive',min(v for v in c if v))

# S=3,4, r>=5, at most S-1 nonbridge blocks, each of rank at most 3.
for w in ((1,1,1),(2,1),(1,1,1,1),(2,1,1),(2,2),(3,1)):
    S=sum(w)
    d=sum(comb(i+1,2) for i in w)
    A=sum(i**3-i for i in w)+3*max(w)*(S-max(w))
    margins=[]
    for r in range(5,2*S+1):
        H2=comb(r,2)-d
        H3=comb(r,3)-(r-2)*d+A//3
        margin=H2**2*(comb(r,3)-r)-H3*(comb(r,2)-1)**2
        assert margin>=0
        margins.append(margin)
    print('weights',w,'margins',margins)
