#!/usr/bin/env python3
"""Exact verification for Delsarte.md. Run pentmod immediately before this."""
from fractions import Fraction as F
from math import factorial
from itertools import permutations

M=[11,14,25,29,31,35,42,50,59,71,72,79,110,138,150,152,174,192,194]
N=[20,30,44,61,75,91,96,100,101,111,132,147,150,157,160,170,174,197,198,202,208,210]
masks=[(210,M),(213,N)]

S=10**32
den=10**15
def atan(q):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(30))
pi=16*atan(5)-4*atan(239)
assert F(16,61*5**61)+F(4,61*239**61)<F(1,10**40)
assert F(3)<pi<F(22,7)
def roots(n):
    # The argument error is <1e-39. For the fixed point argument
    # we use one more truncation and a Taylor remainder <1e-38.
    t=F((2*pi*S)//n,S)
    assert 0<t<F(13,10)
    assert F(13,10)**40/factorial(40)<F(1,10**38)
    a=sum((-1)**(k//2)*t**k/factorial(k) for k in range(0,40,2))
    b=sum((-1)**(k//2)*t**k/factorial(k) for k in range(1,40,2))
    a,b=(a*S)//1,(b*S)//1
    x,y=S,0
    out=[]
    for j in range(n):
        out.append((x,y))
        x,y=(x*a-y*b)//S,(x*b+y*a)//S
    assert n<=213
    return out

W=roots(5)
for u,r in zip(W,[(1000000000,0),(309016994,951056516),(-809016994,587785252),
                  (-809016994,-587785252),(309016994,-951056516)]):
    assert all(abs(x*10**9-S*y)*10<19*S for x,y in zip(u,r))
Z={n:roots(n) for n,T in masks}
V=[(20-i-j-k-l,i,j,k,l) for i in range(21) for j in range(21-i)
   for k in range(21-i-j) for l in range(21-i-j-k)]
assert len(V)==10626
def canon(v):
    return V.index(min(v,(v[0],)+v[:0:-1],key=V.index))
def multin(v):
    s=factorial(20)
    for j in v:s//=factorial(j)
    return s
def linear(c):
    return tuple(sum(a*b[i] for a,b in zip(c,W)) for i in range(2))
def column(v):
    x,y=linear(v)
    return S,x,y,(x*x+y*y)//S
cols=[column(v) for v in V]
units=[F(19,20),F(41,40)]
balances=[F(49,500),-F(49,1000)]
def goals(d,n,T):
    a=len(T)
    u,b=units[d],balances[d]
    co=[0]*n
    for j in T:
        for k in T:co[(j-k)%n]+=1
    bad=co.count(0)
    B=20*(19*b-20*(1-u*u)-n*(20*u*u/a-1))/(n-1)
    gap=380*(b+F(1,100))-400*(1-u*u)+B
    # The requested pair values r_d(g) sum to n.
    vals=[]
    for j in range(n):
        s=F(1)-F(20*u*u-1+B/20,19)
        s+=F(20*n*u*u*co[j],19*a*a)
        if not j:s+=F(n*(B/20-1),19)
        else:s+=gap/380*(1 if not co[j] else -F(bad,n-1-bad))
        vals.append(s)
    assert vals[0]==b and min(vals[1:])>=b+F(1,100) and sum(vals)==n
    for t in range(1,n//2+1):
        x,y=[(20*u*sum(Z[n][j*t%n][l] for j in T)/a)//1 for l in (0,1)]
        # For a distinct pair, the harmonic is the normalized Fourier
        # coefficient of vals. The raw second moment is 380 times that
        # harmonic plus 20.
        v=20*S+(380*sum(c*Z[n][j*t%n][0] for j,c in enumerate(vals))/n)//1
        yield t,(S,x,y,v)

def choose(mass,target):
    # Floating point only selects four indices, all tests below are exact.
    rows={}
    for j,w in mass.items():
        if w*10**5<den:continue
        x=(cols[j][1]-target[1])/S
        y=(cols[j][2]-target[2])/S
        rows[j]=(1,x,y,x*x+y*y)
    out=[]
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    for r in range(4):
        i=max(rows,key=lambda j:dot(rows[j],rows[j]))
        out.append(i)
        v=rows.pop(i)
        for j,u in rows.items():
            s=dot(u,v)/dot(v,v)
            rows[j]=tuple(a-b*s for a,b in zip(u,v))
    return out

def inverse(A):
    b=[list(map(F,row))+[F(int(i==j)) for j in range(4)] for i,row in enumerate(A)]
    for i in range(4):
        q=next(j for j in range(i,4) if b[j][i])
        b[q],b[i]=b[i],b[q]
        b[i]=[x/b[i][i] for x in b[i]]
        for j in range(4):
            if j!=i:b[j]=[x-y*b[j][i] for x,y in zip(b[j],b[i])]
    return [x[4:] for x in b]

def numbers(f):
    return tuple(map(int,next(f).split()))
tot=0
with open("pent.in") as f:
    for d,(n,T) in enumerate(masks):
        for t,target in goals(d,n,T):
            dd,tt,k=numbers(f)
            assert (d,t)==(dd,tt)
            mass=dict(numbers(f) for _ in range(k))
            assert len(mass)==k and min(mass.values())>0 and abs(sum(mass.values())-den)<=10000
            anchors=choose(mass,target)
            assert len(set(anchors))==4 and min(mass[j] for j in anchors)*10**5>=den
            A=[[F(cols[j][i],S) for j in anchors] for i in range(4)]
            M0=inverse(A)
            r=[F(target[i]*den-sum(cols[j][i]*w for j,w in mass.items()),S*den) for i in range(4)]
            for row in M0:
                assert sum(map(abs,row))<10**8
                assert abs(sum(a*b for a,b in zip(row,r)))<F(1,10**8)
            tot+=1
    assert not f.read().strip()
print("Correctable positive distributions",tot)
# The true matrix and residual have respective entrywise errors below
# 1e-20. The inverse row bound and Neumann series thus give corrections
# <2e-8 per anchor, and total variation in the unnormalized l1 norm <1e-7.
special={canon(v) for v in [(20,0,0,0,0),(19,1,0,0,0),(18,1,0,0,1)]}
rr={}
with open("pent.out") as f:
    for s in f:
        d,i=map(int,s.split())
        n=masks[d][0]
        assert canon(V[i])==i and (d,i) not in rr
        coeff=[]
        for t in range(1,n//2+1):
            a=numbers(f)
            assert len(a)==5 and min(a)>=0 and abs(sum(a)-den*multin(V[i]))<=10000*multin(V[i])
            x,y=linear(a)
            coeff.append((x//(den*multin(V[i])),y//(den*multin(V[i]))))
        def value(g):
            s=S*S
            for t,(x,y) in enumerate(coeff,1):
                a,b=Z[n][t*g%n]
                s+=(x*a-y*b)*(1 if t*2==n else 2)
            return s//S
        rr[d,i]=min(value(g) for g in range(n))
low=3*S
for i in range(len(V)):
    v=V[i]
    if v[1:]>v[:0:-1] or i in special:continue
    low=min(low,rr.get((0,i),S//10)+2*rr.get((1,i),S//10))
assert low*200>S
assert 633*F(2,10**7)<F(1,200)
print("Retained exact harmonic lists",len(rr),"lower bound in units of 1/636",F(low,S))
print("DONE")
