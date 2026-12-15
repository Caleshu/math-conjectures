"""Test the opposite-cuts lemmas. Standard library, exact integer arithmetic.

The first part checks real polygons. The final part uses triangle-angle lifts
as independent formal symbols and checks equality of both linear combinations.
"""
from collections import Counter
from itertools import product, islice
from math import pi, sin, cos
from random import Random

def add(x, y):
    return x[0]+y[0], x[1]+y[1]
def sub(x, y):
    return x[0]-y[0], x[1]-y[1]
def mul(k, x):
    return k*x[0], k*x[1]
def det(x, y):
    return x[0]*y[1]-x[1]*y[0]
def orient(x, y, z):
    return det(sub(y,x),sub(z,x))
def area(A):
    return sum(det(x,y) for x,y in zip(A,A[1:]+A[:1]))
def norm(d, hexagonal):
    x,y = d
    return x*x+y*y-(x*y if hexagonal else 0)

stats = Counter()
def check(P, hexagonal=False, must=False):
    n = len(P)
    assert n % 2 == 0
    m = n//2
    V = lambda i:P[i%n]
    Q = lambda i:V(i-m)
    assert all(orient(V(i),V(i+1),V(i+j))>0
               for i in range(n) for j in range(2,n))
    D = [[norm(sub(Q(i),V(j)),hexagonal) for j in range(n)]
         for i in range(n)]
    d = lambda i,j:D[i%n][j%n]
    stats["polygons"] += 1
    monotone = [(i,s) for i in range(n) for s in (1,-1)
              if all(d(i,i-m+s*j)<d(i,i-m+s*(j+1))
              for j in range(1,m))]
    if must:
        assert not monotone
        assert len(set(D[(m+1)%n]))-1 >= 2*(n//3)-2

    P0, N0 = [], []
    for j in range(n):
        I = range(j+1-m, j+m+1)
        last = max(i for i in I if d(i,j)>=d(i,j+1))
        first = min(i for i in I if d(i,j)<=d(i,j+1))
        assert first-last in (0,1)
        assert all((i<=last)==(d(i,j)>=d(i,j+1)) and
                   (i>=first)==(d(i,j)<=d(i,j+1)) for i in I)
        P0.append(last)
        N0.append(first)
    L = lambda j:P0[j%n]+(j//n)*n
    R = lambda j:N0[j%n]+(j//n)*n
    cond = all(max(L(j) for j in range(i-n,i))>=i and
               min(R(j) for j in range(i,i+n))<=i for i in range(n))
    assert cond == (not monotone)
    if not cond:
        return

    red = {j for j in range(n) if L(j)>max(L(k) for k in range(j-n,j))}
    blue= {j for j in range(n) if R(j)<min(R(k) for k in range(j+1,j+n+1))}
    assert red and blue and not red & blue
    marks = sorted(red | blue)
    i0 = next(i for i,j in enumerate(marks)
              if j in red and marks[i-1] in blue)
    marks = marks[i0:]+[i+n for i in marks[:i0]]
    runs = []
    i = 0
    while i<len(marks):
        prev = marks[i-1]-(n if i==0 else 0)
        alpha = marks[i]
        while i<len(marks) and marks[i]%n in red:
            i += 1
        j, k = marks[i-1], marks[i]
        while i<len(marks) and marks[i]%n in blue:
            i += 1
        runs.append((prev+1,alpha,j,k))
    t = len(runs)
    stats["t="+str(t)] += 1
    assert 3<=t<m
    ncores = [(a,b) for l,h,a,b in runs]
    T = [add(V(j),V(j+1)) for j,k in ncores]
    B = [add(V(k),V(k+1)) for j,k in ncores]
    mids = [x for z in zip(T,B) for x in z]
    assert area(mids)>0
    for c in islice(product(*(range(lo,hi+1) for lo,hi,j,k in runs)),256):
        stats["cuts"] += 1
        cuts = [mul(2,V(x)) for x in c]
        pins = [mul(2,Q(x)) for x in c]
        assert not set(cuts)==set(pins)
        cross = cost = 0
        gaps = []
        for i,(j,k) in enumerate(ncores):
            l = (i+1)%t
            a = c[i]
            b = c[l] + n*(l==0)
            assert a<=j<k<b and R(k)<=a and L(j)>=b
            assert b-m<j and k+1<a+m
            assert d(b,j)>=d(b,j+1) and d(a,k)<=d(a,k+1)
            term = det(sub(T[i],pins[l]),sub(B[i],pins[i]))
            price = orient(pins[i],B[i-1],T[i])
            assert term>0 and price>0
            cross += term
            cost += price
            gaps.append(b-a)
        assert cross==area(mids)-area(pins)-cost>0
        if max(gaps)<m:
            assert area(cuts)>area(pins)
        else:
            stats["long cuts"]+=1
        if t%2 and all(k==j+1 for j,k in ncores):
            assert any(Q(c[i])!=V(ncores[(i+t//2)%t][0]+1)
                      for i in range(t))

def triangular(h):
    out = []
    for i in range(3):
        for j in range(h):
            a,b = 10*h**3*(h-j)+j*(h-j), 10*h**3*j+j*(h-j)
            for _ in range(i):
                a,b = -b,a-b
            out.append((a,b))
    return out

# Integer samples on strictly convex arcs near selected sides.
def round_sides(U, steps, speed, rng):
    out=[]
    for x,y,h in zip(U,U[1:]+U[:1],steps):
        dx,dy = sub(y,x)
        bend = dy,-dx
        for j in range(h):
            t = (100*j+(rng.randint(-35,35) if j else 0))*2520//h
            D = 100*2520
            out.append(add(mul(speed*D,add(mul(D-t,x),mul(t,y))),
                           mul(t*(D-t),bend)))
    return out

def formal_angle(i,j,t):
    # F(W_i,W_j) relative to the independent representatives
    # on 0,...,t-1, adding one pi every time a chord is reversed.
    assert i<j<i+t
    a,b = i%t, j%t
    return Counter({tuple(sorted((a,b))):1,"pi":2*(i//t)+int(b<a)})

def cancellation(t):
    d = t//2
    comb = Counter()
    for i in range(t):
        comb.update(formal_angle(i-d,i-1,t))
        comb.update(formal_angle(i-d,i,t))
        comb.subtract(formal_angle(i-d-1,i,t))
        comb.subtract(formal_angle(i-d-1,i+1,t))
    assert all(v==0 for v in comb.values())
    stats["angle identities"]+=1

if __name__ == "__main__":
    for h in range(4,42,2):
        check(triangular(h),True,True)
    rng = Random(982)
    for k in range(3,12):
        U = [(round(1e6*cos(2*pi*i/k)),round(1e6*sin(2*pi*i/k))) for i in range(k)]
        for _ in range(50):
            s = [rng.randint(2,9) for j in range(k)]
            if sum(s)%2:
                s[0] += (1 if s[0]<9 else -1)
            check(round_sides(U,s,rng.choice([12,36,96,350]),rng))
        for h in range(3,10):
            if k*h%2==0:
                check(round_sides(U,[h]*k,300,rng))
    for t in range(5,402,2):
        cancellation(t)
    print("verified",dict(stats))
