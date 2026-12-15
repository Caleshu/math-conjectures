"""Second route to the geometric test of rational-rings-20261215.md.
Uses only rounded radius and denominator bounds from the number-theory
sieve. Reconstructs angular possibilities from every grid pair, checks
projections instead of determinants, and prunes unsupported possible
vertices. Run python3 -B recheck_rational_rings.py."""
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction as F

# pi/4 = atan(1/2)+atan(1/3). Alternating bounds at 23 terms
# give error < 10^(-13) in pi. Use 19 terms of cosine on [-pi,pi].
PI=4*sum(F((-1)**k,(2*k+1)*j**(2*k+1)) for j in (2,3) for k in range(23))
P=10**9
@lru_cache(None)
def ct(a,b):
    x=PI*a/b
    assert abs(x)<=PI
    s=t=F(1)
    for k in range(1,19):
        t *= -x*x/((2*k-1)*(2*k))
        s += t
    # Error from the pi and series bounds is below 1/10^10,
    # then rounding gives total error < 1/P.
    return round(s*P)

def independent(key,m):
    s=key*1000  # enclosing actual ratio to within 1000/P
    def groups(p):
        j,t=p
        for a,b in product(range(1,m//2+1),repeat=2):
            u,v=2*ct(2*a,m)-P,2*ct(2*b,m)
            if abs((s*s-v*s+u*P)*P if t==0 else P**3-v*s*P+u*s*s)>10000*P*P:continue
            yield {(j+l)%m*2+t for l in [a,-a]}|{(j+l)%m*2+(1-t) for l in [b,-b]}
    @lru_cache(None)
    def valid3(p,q,r):
        a,b,c=p//2,q//2,r//2
        if p%2==q%2==r%2:return True
        if p%2==q%2:a,b,c=b,c,a
        elif q%2==r%2:a,b,c=c,a,b
        d=(c-a)%m;f=(b-a)%m
        assert 0<f<d
        R=s if a in [j//2 for j in (p,q,r) if j%2] else P
        return (P+s-R)*ct(2*f-d,m)-R*ct(d,m)>-3000*P
    # Strict orientation of the triple with equal radii R at
    # ends of an arc: the middle target projects beyond their
    # chord on the mid-angle axis. Negative margin covers errors.
    def fine(B):
        x={j//2 for j in B}
        outer={j//2 for j in B if j%2==0}
        return (len(x)==len(B) and (m%2!=0 or not any((x+m//2)%m in outer for x in outer)) and
          all(valid3(*v) for v in combinations(sorted(B),3)))
    masks={j:[set(X) for g in groups(divmod(j,2)) for X in combinations(g,3)] for j in range(2*m)}
    starts=set()
    for p in [0,1]:
        for g,h in product(groups((0,p)),repeat=2):
            if g==h:continue
            for T,pr in product(combinations(g,3),combinations(h,2)):
                B=frozenset((p,*T,*pr))
                if pr[0]%2!=pr[1]%2 and fine(B):starts.add(B)
    counts=[len(starts),0,0]
    for B in starts:
        if not all(any(fine(T|B) for T in masks[p]) for p in B):continue
        counts[1]+=1
        U={p for p in masks if fine({p}|B)}
        for _ in range(15):
            V={p for p in U if any(T<=U and fine(T|{p}|B) for T in masks[p])}
            if V==U or not B<=V:break
            U=V
        if B<=V:counts[2]+=1
    return counts

# The radius tolerance in (1) is 10^-6. For the outer pin,
# the derivative of s^2 - B*s + u has size <=4. For the inner pin
# use 1 - B*s + u*s^2 with derivative bounded by 8.
# An absolute cutoff of 10^-5 also covers trig rounding.
cases=[[338261,30],[347296,18],[381966,10],[414214,8],[415823,60],[445042,84],[502754,60],[517638,24],[532089,18],[554958,84],[618034,60],[652704,18],[672816,60],[801938,84],[813473,60],[827091,30]]
total=[0,0,0]
for s,m in cases:
    h=independent(s,m)
    assert h[-1]==0
    total=[x+y for x,y in zip(total,h)]
print(len(cases),total)
