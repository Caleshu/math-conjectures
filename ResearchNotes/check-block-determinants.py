#!/usr/bin/env python3
"""Exact comparison of block derivatives and direct full determinant expansion."""
from itertools import permutations, product, combinations
from math import factorial

def sign(x):
    return (x > 0) - (x < 0)

def parity(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def determinant_int(rows):
    if not rows: return 1
    a=[row[:] for row in rows]
    n=len(a); prev=1; sig=1
    for k in range(n-1):
        if not a[k][k]:
            s=next((s for s in range(k+1,n) if a[s][k]),None)
            if s is None: return 0
            a[k],a[s]=a[s],a[k]; sig=-sig
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=a[i][j]*pivot-a[i][k]*a[k][j]
                assert z%prev==0
                a[i][j]=z//prev
            a[i][k]=0
        prev=pivot
    return sig*a[-1][-1]

def direct(A,labels):
    n=len(A); re=[0]*(n+1); im=[0]*(n+1)
    for p in permutations(range(n)):
        fixed=sum(i==p[i] for i in range(n))
        v=parity(p)
        for i,j in enumerate(p):
            if i!=j: v*=A[i][j]*sign(labels[j]-labels[i])
        k=n-fixed
        if k%2: im[fixed]+=(-1)**(k//2)*v
        else: re[fixed]+=(-1)**(k//2)*v
    assert not any(im)
    return re

def compare(A,m):
    n=len(A); direct_sum=[0]*(n+1)
    for lab in product(range(m),repeat=n):
        for k,c in enumerate(direct(A,lab)): direct_sum[k]+=c
    deriv_sum=[0]*(n+1)
    # Index each surviving principal minor of the block matrix exactly once.
    # Its derivative normalization has denominator m**k; use m**n throughout.
    for k in range(0,n+1,2):
        for S in combinations(range(n),k):
            for labels in product(range(m),repeat=k):
                B=[[A[u][v]*sign(labels[j]-labels[i]) for j,v in enumerate(S)] for i,u in enumerate(S)]
                deriv_sum[n-k]+=(-1)**(k//2)*determinant_int(B)*m**(n-k)
    assert direct_sum==deriv_sum,(A,m,direct_sum,deriv_sum)

def main():
    checks=0
    for n in range(1,5):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            A=[[0]*n for _ in range(n)]
            for k,(u,v) in enumerate(pairs):
                if mask>>k&1: A[u][v]=A[v][u]=1
            for m in (2,3): compare(A,m); checks+=1
    C4=[[int((i-j)%4 in (1,3)) for j in range(4)] for i in range(4)]
    s=[0]*5
    for lab in permutations(range(4)):
        for k,c in enumerate(direct(C4,lab)): s[k]+=c
    assert s==[32,0,-96,0,24],s
    print(f"{checks} graph/label-size identities; C4 average: x^4 - 4x^2 + 4/3")
if __name__=="__main__": main()
