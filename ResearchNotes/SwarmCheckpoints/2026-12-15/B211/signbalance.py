#!/usr/bin/env python3
"""Small exact checks for Skew210.md. No arithmetic label search here."""
from itertools import product
def gaussian(n):
    return ((a,b) for a in range(-n,n+1) for b in range(-n,n+1)
            if abs(a)+abs(b)<=n and (n-a-b)%2==0)
def norm(z):
    return z[0]**2+z[1]**2

assert 210==2*3*5*7 and 52*16+9==841
assert all(210//r<106 and (210//r)%2==0 for r in [3,5,7])
assert [k for k in range(842) if k%105==k%4==1]==[1,421,841]
assert {norm(z)%2 for z in gaussian(4)}=={0}
assert {norm(z)%8 for z in gaussian(3) if z[1]==0}=={1}
assert {z for z in gaussian(4) if norm(z)==16}=={(4,0),(-4,0),(0,4),(0,-4)}
assert 3!=1 and (-3)%8!=1

def phase(k):
    return [(1,0),(0,1),(-1,0),(0,-1)][k%4]
def energy(B,H,s):
    P=[phase(b) for b,h in zip(B,H) if h==s]
    return norm((sum(a for a,b in P),sum(b for a,b in P)))
for n in (3,4):
    hi=0
    for B in product(range(4),repeat=n):
        for H in product(range(2),repeat=n):
            if abs(sum((-1)**(b+h) for b,h in zip(B,H)))!=n%2:continue
            s=energy(B,H,0)+energy(B,H,1)
            hi=max(hi,s)
            if n==4 and s==8:assert sum(b%2 for b in B)%2==0
    print("length",n,"maximum energy",hi)
    assert hi==(8 if n==4 else 5)
assert 2*(52*8+5)==2*421

# In a list of four, vanishing of just the signed count at the
# squared character forces both order-four sums even. At length
# three both Gaussian sums being units forces a common zero bucket.
for b in gaussian(3):
    for c in gaussian(3):
        if norm((b[0]+c[0],b[1]+c[1]))==norm((b[0]-c[0],b[1]-c[1]))==1:
            assert norm(b)+norm(c)==1
print("DONE")
