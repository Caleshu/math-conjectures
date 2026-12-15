"""Arithmetic checks accompanying odd-conics-20261215.md.
Run with python3 -B check_odd_conics.py. No external dependencies.
These tests cover a finite parameter grid, not the general theorem.
"""
from fractions import Fraction as F
from itertools import combinations
from math import lcm

def sphere(t):
    if t is None:
        return F(-1), F(0)
    return (1 - t*t)/(1 + t*t), 2*t/(1 + t*t)

def minus(x,y):
    return (x[0]-y[0],x[1]-y[1])

def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]

def det(x,y):
    return x[0]*y[1]-x[1]*y[0]

def reflection(p,u,v):
    # Reflection in the perpendicular bisector of u,v
    w=minus(v,u)
    f=(2*dot(p,w)-dot(v,w)-dot(u,w))/dot(w,w)
    return minus(p,(f*w[0],f*w[1]))

def ds(p,q):
    w=minus(p,q)
    return dot(w,w)

# Rational configurations varying the angle at r. For the five-point
# reflection only rL_1=rp and the three equations (3) are required.
cases=0
for t in [F(j,100) for j in range(27,55)]:
    p=(F(12),F(5))
    r=(F(0),F(0))
    A=(F(12),F(-5))
    c,s=sphere(t)
    q=(12-13*c,-5+13*s)
    if q[0]<=0 or q[1]<=0:
        continue
    B=q[0],-q[1]
    seq=[p,q,r,B,A]
    if not all(det(minus(b,a),minus(c,a))>0 for a,b,c in combinations(seq,3)):
        continue
    assert ds(r,A)==ds(r,p)==ds(p,B)==ds(A,q)
    assert ds(r,B)==ds(r,q)
    assert reflection(r,p,A)==r and reflection(q,p,A)==B
    cases+=1
assert cases

# Upper semicircle, ordered by arclength. Generate both signs.
T=[F(0),F(1,4),F(1,2),F(1),F(2),F(4),None]
upper=[sphere(t) for t in T]
circle=upper+[(x,-y) for x,y in upper[1:-1][::-1]]
parabola=[(F(i*i),F(i)) for i in range(-6,6)]
hyperbola=[((1+t*t)/(1-t*t),2*t/(1-t*t)) for t in [F(i,7) for i in range(-6,6)]]

def distances(points):
    scale=lcm(*(z.denominator for point in points for z in point))
    X=[(int(x*scale),int(y*scale)) for x,y in points]
    return [[((a-c)**2,(b-d)**2) for c,d in X] for a,b in X]

def exceptional(A,ellipse):
    ratios={F(3,2),F(2),F(100),F(7,6)}
    if not ellipse:
        ratios.add(F(1))
    for row in A:
        for (a,b),(c,d) in combinations(row,2):
            if a!=c:
                r=F(d-b,a-c)
                if r>(1 if ellipse else 0):
                    ratios.add(r)
    return ratios

def peak(seq):
    return all(seq[i]>=seq[i-1] or seq[j]<seq[j-1]
               for i in range(1,len(seq)) for j in range(i+1,len(seq)))

def grid_test(points,ellipse=False):
    A=distances(points)
    ratios=exceptional(A,ellipse)
    count=0
    sharp=0
    ids=range(len(A))
    subsets=[s for n in range(5,len(A)+1,2) for s in combinations(ids,n)]
    for ratio in ratios:
        a,b=ratio.numerator,ratio.denominator
        sq=[[u*a+v*b for u,v in row] for row in A]
        if ellipse:
            N=len(upper)
            lower=[0]+list(range(len(points)-1,N-1,-1))+[N-1]
            for i in range(N):
                assert all(sq[i][j]<sq[i][j+1] for j in range(i,N-1))
                assert all(sq[i][j]>sq[i][j+1] for j in range(i))
                seq=[sq[i][j] for j in lower]
                if upper[i][0]>=0:
                    assert peak(seq[i:])
                    assert all(seq[j]<seq[j+1] for j in range(i,N-1-i))
                if upper[i][0]<0:
                    assert peak(seq[:i+1])
        # Precompute bit positions for equal distances.
        rows=[]
        for i,row in enumerate(sq):
            labels={v:1<<j for j,v in enumerate(sorted(set(row)))}
            rows.append([labels[v] if j!=i else 0 for j,v in enumerate(row)])
        for s in subsets:
            best=0
            for i in s:
                mask=0
                for j in s:
                    mask|=rows[i][j]
                best=max(best,mask.bit_count())
                if best>(len(s)+1)//2:
                    break
            assert best>=(len(s)+1)//2,(s,ratio)
            sharp+=best==(len(s)+1)//2
            count+=1
    return len(ratios),count,sharp

print("Five-point reflection checks",cases)
for name,points in [("ellipse",circle),("parabola",parabola),("hyperbola",hyperbola)]:
    print(name,"ratios, samples, attainments",grid_test(points,name=="ellipse"))
