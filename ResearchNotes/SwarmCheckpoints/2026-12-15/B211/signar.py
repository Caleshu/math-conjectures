# Check the three numerical bounds for completely multiplicative signs.
from itertools import product
P=[n for n in range(2,212) if all(n%k for k in range(2,n))]
assert len(P)==47
def projection(w):
    def at(n):
        s=1
        for i,p in enumerate(P[:6]):
            while n%p==0:
                s*=w[i]
                n//=p
        return s if n==1 else 0
    base=sum(at(n) for n in range(1,212))
    swing=sum(abs(sum(at(j) for j in range(1,212//p+(212%p>0)))) for p in P[6:])
    return base-swing,base+swing
# The largest cofactor is 12, so all prime weights needed for it are fixed.
extrema=[(w,*projection(w))for w in product([1,-1],repeat=6)]
print("minimum",min(a for w,a,b in extrema))
print("maximum at sign(2) negative",max(b for w,a,b in extrema if w[0]==-1))
assert min(a for w,a,b in extrema)==-85
assert max(b for w,a,b in extrema if w[0]==-1)<=71
print("eligible signs through 13",sum(b>=105 for w,a,b in extrema))
# Independent direct construction for each lower and upper extremum.
for w,a,b in extrema:
    z=[1]*212
    for n in range(2,212):
        for i,p in enumerate(P[:6]):
            if n%p==0:
                z[n]=z[n//p]*w[i]
                break
    for direction,target in [(-1,a),(1,b)]:
        t=z[:]
        for p in P[6:]:
            sign=direction if sum(t[1:211//p+1])>=0 else -direction
            for n in range(p,212,p):
                t[n]=t[n//p]*sign
        assert sum(t[1:])==target
