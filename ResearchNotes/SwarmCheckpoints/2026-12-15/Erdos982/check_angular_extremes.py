"""Exact companion checks for angular-extremes-20261215.md. Run python3 -B."""
from itertools import combinations
from fractions import Fraction as Q
from math import comb

# Dense rational polynomials, in increasing powers.
def add(*ps):
    return trim([sum(p[i] for p in ps if i < len(p)) for i in range(max(map(len,ps)))])
def scale(p,c): return trim([x*c for x in p])
def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def mul(p,q):
    a=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): a[i+j]+=x*y
    return trim(a)
def ev(p,x):
    w=0
    for t in reversed(p): w=x*w+t
    return w
def rem(p,q):
    p=p.copy()
    while len(p)>=len(q):
        p=add(p,[0]*(len(p)-len(q))+scale(q,-Q(p[-1],q[-1])))
    return p
def circle_mean(p):
    return sum(a*Q(comb(i,i//2),2**i) for i,a in enumerate(p) if i%2==0)

# Dirichlet kernel norm, point-mass evaluations, derivative and first-order count.
t0,t1,P=[1],[0,1],[1]
for l in range(1,41):
    q=2*l+1
    P=add(P,scale(t1,2))
    assert ev(P,1)==q and abs(ev(P,-1))==1
    assert ev([j*a for j,a in enumerate(P)][1:],-1)==(-1)**(l+1)*l*(l+1)
    assert circle_mean(mul(P,P))==q
    assert all(circle_mean([0]*j+P)==1 for j in range(l+1))
    assert 4*l*l*(l+1)**2-2*q*sum(j*j for j in range(1,l+1))>0
    t0,t1=t1,add([0]+scale(t1,2),scale(t0,-1))

# Thresholds for the one-step and two-step convexity tests.
x=[0,1]
for gap in [1,2]:
    u,v=([0,2],[1]) if gap==1 else ([-1,0,4],[0,2])
    H=add(mul(u,add(u,scale(v,-1))),[-1])
    f=[-1,-2,4] if gap==1 else [1,-4,-4,8]
    assert H==(f if gap==1 else [0]+scale(f,2))
    U,V=[1],[0,2]
    for i in range(2,2*gap+3):
        U,V=V,add([0]+scale(V,2),scale(U,-1))
    assert rem(V,f)==[0]
    assert ev(f,Q(4,5))<0<ev(f,1)
    assert ev([i*a for i,a in enumerate(f)][1:],Q(4,5))>0

# Fifth-root and fourth moment calculations. The two levels solve z^2-5z+5.
u=[2,-1,0,0,-1]
assert rem(add(mul(u,u),scale(u,-5),[5]),[1,1,1,1,1])==[0]
assert (5**2-2*5)==15
assert add(mul([2,1],[2,1]),[2,2])==[6,6,1]
assert 16*Q(3,2)<36

# Exhaust all even subsets of regular grids of sizes 4..18, up to translation.
# Compare the single-unpaired property with the three predicted geometric types.
tested=hits=0
for N in range(4,19):
    def regular(S):
        d=len(S)
        return N%d==0 and len({x%(N//d) for x in S})==1
    for k in range(4,N+1,2):
        for rest in combinations(range(1,N),k-1):
            S={0,*rest}
            tested+=1
            def single(p):
                return sum(q!=p and ((2*p-q)%N==q or (2*p-q)%N not in S) for q in S)==1
            actual=all(single(p) for p in S)
            predicted=regular(S)
            if N%2==0 and N%(k-1)==0:
                predicted |= any((p+N//2)%N in S and regular(S-{p}) for p in S)
            if N%(k+1)==0:
                predicted |= any(regular(S|{p}) for p in set(range(N))-S)
            assert actual==predicted,(N,S,actual,predicted)
            hits+=actual
print('Polynomial checks passed. Tested',tested,'circular sets including',hits,'qualifying sets.')
