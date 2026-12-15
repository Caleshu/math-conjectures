#!/usr/bin/env python3
"""Small finite checks independent of the packing search. Python 3, standard library."""
from math import gcd
from itertools import combinations
from collections import deque

def smooth106():
    primes = (2,3,5,7)
    blocks = [[] for _ in primes]
    for n in range(2,212):
        t=n
        for i,p in enumerate(primes):
            while t%p==0:
                j=i
                t//=p
        if t==1:
            blocks[j].append(n)
    assert sum(map(len,blocks))==67
    h={1:0}
    counts=[0]*5
    def run(i,used):
        counts[i]+=1
        if i==4:
            return
        for z in range(106) if i else (1,2):
            extra=set()
            for n in blocks[i]:
                x=h[n]=(z+h[n//primes[i]])%106
                if x in extra or x in used:
                    break
                extra.add(x)
            else:
                run(i+1,used|extra)
    run(0,{0})
    assert counts==[1,2,132,1072,0]
    print("Smooth labels in order 106",counts)

def primitive635():
    n,p=635,5081
    assert all(p%d for d in range(2,72))
    Z=[pow(2,k,p) for k in range(n)]
    assert len(set(Z))==n and pow(2,n,p)==1
    primitive=[k for k in range(n) if gcd(k,n)==1]
    def evaluate(a):
        r=1
        for k in primitive:
            r=r*(1+Z[k]+Z[a*k%n])%p
        return r
    keep=[a for a in range(2,n) if evaluate(a)==1]
    assert keep==[2,318,634]
    print("Primitive norm in order 635",keep)

def nontransverse636(split):
    # In split mode, encode (x,y) in C318 x C2 as 2*x+y.
    n=636
    def add(i,j):
        if split:
            return (2*((i//2+j//2)%318))+((i^j)&1)
        return (i+j)%n
    def neg(i):
        if split:
            return 2*((-(i//2))%318)+(i&1)
        return (-i)%n
    def mul(i,k):
        if split:
            return 2*((i//2*k)%318)+(i*k&1)
        return i*k%n
    def phase(i):
        return (i//2 if split else i)%3
    units=[k for k in range(n) if gcd(k,n)==1]
    def mark(i,j):
        for k in units:
            x,y=mul(i,k),mul(j,k)
            hit[min(x,y)*n+max(x,y)]=1
    hit=bytearray(n*n)
    keep=[]
    tested=0
    for a,b in combinations(range(1,n),2):
        if hit[a*n+b] or len({0,phase(a),phase(b)})!=2:
            continue
        c=add(b,neg(a))
        mark(a,b)
        mark(neg(a),c)
        mark(neg(b),neg(c))
        edges=[add(a,b),add(a,neg(c)),add(b,c)]
        edges+=list(map(neg,edges))
        dist=[-1]*n
        dist[0]=0
        Q=deque([0])
        while Q:
            x=Q.popleft()
            for d in edges:
                y=add(x,d)
                if dist[y]<0:
                    dist[y]=dist[x]+1
                    Q.append(y)
        # The proper-subgroup case is excluded separately in the proof.
        if min(dist)<0:
            # The edge span contains 3a,3b and has nonzero projection mod 3.
            # As 3 divides 636 only once, its index in <a,b> is 1.
            continue
        tested+=1
        length=min(dist[a],dist[b],dist[c])
        if 3*length>=211:
            keep.append((a,b,length))
    print("Order 636 split",split,"tested",tested,"survivors",keep)
    assert (tested,keep)==((162,[]) if split else (163,[(1,213,106)]))

if __name__=='__main__':
    smooth106()
    primitive635()
    nontransverse636(False)
    nontransverse636(True)
