#!/usr/bin/env python3
"""Bounded search over independently joined, damaged 5-cycle blowups.
Usage: python3 -B switch_search.py [accepted graphs per cell] [seed].
Each accepted host is 4-regular, simple, connected and K(2,3)-free.
"""
from random import Random
from itertools import combinations, product
from collections import Counter
import sys
from hashlib import sha256

def ensure(cond):
    if not cond: raise ValueError("failed verification")

def vpair(x,y):
    return (min(x,y),max(x,y))
def block():
    return [vpair(2*i+x,(2*i+2+y)%10) for i,x,y in product(range(5),range(2),range(2))]

def adj(n,E):
    N=[set() for _ in range(n)]
    for a,b in E:
        N[a].add(b)
        N[b].add(a)
    return N

def biclique(N):
    return any(len(a&b)>=3 for a,b in combinations(N,2))
def connected(N):
    visited={0}
    todo=[0]
    while todo:
        v=todo.pop()
        for x in N[v]-visited:
            todo.append(x)
            visited.add(x)
    return len(visited)==len(N)

def generate(rng,num,holes):
    n=num*10
    E=[]
    port=[]
    for t in range(num):
        B=block()
        while True:
            rng.shuffle(B)
            R=B[holes:]
            if not biclique(adj(10,R)):break
        port.append([tuple(10*t+x for x in (e if rng.getrandbits(1) else e[::-1])) for e in B[:holes]])
        E.extend((a+t*10,b+t*10) for a,b in R)
    for j in range(holes):
        order=list(range(num))
        rng.shuffle(order)
        for i,u in enumerate(order):
            E.append(vpair(port[u][j][0],port[order[i-1]][j][1]))
    if len(set(E))!=2*n:return None
    N=adj(n,E)
    ensure(all(len(t)==4 for t in N))
    if not connected(N) or biclique(N):return None
    return sorted(E),N

def line_square(E,N):
    inc=[0]*len(N)
    for i,(a,b) in enumerate(E):
        inc[a]|=1<<i
        inc[b]|=1<<i
    H=[]
    for i,(a,b) in enumerate(E):
        row=0
        for v in N[a]|N[b]:
            row|=inc[v]
        H.append(row^(1<<i))
    ensure(max(x.bit_count() for x in H)<=24)
    return H

def bits(w):
    while w:
        b=w&-w
        yield b.bit_length()-1
        w-=b

def verify(E,C):
    # This test uses only host edge pairs, independently of the conflict graph.
    F=set(E)
    groups={}
    for e,c in zip(E,C):
        ensure(0<=c<20)
        for f in groups.get(c,()):
            ensure(set(e).isdisjoint(f))
            ensure(all(vpair(x,y) not in F for x in e for y in f))
        groups.setdefault(c,[]).append(e)
    ensure(len(C)==len(E))
    return len(groups)

def solve(H,limit=5000):
    # DSATUR, all previously used legal colors and one fresh one.
    # The search stops, without declaring infeasibility, at a node budget.
    C=[-1]*len(H)
    forbidden=[0]*len(H)
    nodes=0
    def search(S,used):
        nonlocal nodes
        if not S:return True
        nodes+=1
        if nodes>limit:raise TimeoutError
        x=max(bits(S),key=lambda v:(forbidden[v].bit_count(),(H[v]&S).bit_count()))
        A=S^(1<<x)
        for c in bits(((1<<min(used+1,20))-1)&~forbidden[x]):
            C[x]=c
            affected=[]
            for u in bits(H[x]&A):
                if not (forbidden[u]>>c)&1:
                    forbidden[u]|=1<<c
                    affected.append(u)
            if search(A,max(used,c+1)):return True
            for u in affected:forbidden[u]^=1<<c
        C[x]=-1
        return False
    if not search((1<<len(H))-1,0):return None,nodes
    return C,nodes

def run(take,seed):
    rng=Random(seed)
    digest=sha256()
    for num in [3,4,6]:
        for holes in [6,7,8,10]:
            counts=Counter()
            tested=0
            largest=0
            backtracks=0
            while sum(counts.values())<take:
                tested+=1
                if tested>500*take:raise RuntimeError('generation limit exceeded')
                host=generate(rng,num,holes)
                if host is None:continue
                E,N=host
                H=line_square(E,N)
                S=(1<<len(H))-1
                while True:
                    T=sum(1<<v for v in bits(S) if (H[v]&S).bit_count()>=20)
                    if S==T:break
                    S=T
                largest=max(largest,S.bit_count())
                try:C,nodes=solve(H)
                except TimeoutError:
                    print('budget reached',E,flush=True)
                    raise
                if C is None:
                    print('candidate requiring independent verification',E,flush=True)
                    raise RuntimeError('search tree exhausted')
                backtracks+=nodes-len(H)
                counts[verify(E,C)]+=1
                digest.update(repr((E,C)).encode())
            print('order',10*num,'holes',holes,'generated',tested,'colors',sorted(counts.items()),
                  'max_core',largest,'backtracks',backtracks,flush=True)
    print('SHA-256 on ordered host and coloring pairs',digest.hexdigest())

if __name__=='__main__':
    run(int(sys.argv[1]) if len(sys.argv)>1 else 100,int(sys.argv[2]) if len(sys.argv)>2 else 149)
