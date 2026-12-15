#!/usr/bin/env python3
"""Small integer counts for RectangleComplete.md and Cylinders.md."""
P=[2,3,5,7,11,13,17,19,23,29]
def smooth(n,b):
    for p in P:
        if p<=b:
            while n%p==0:n//=p
    return n==1
def marks(n):
    k=0
    for p in P:
        while n%p==0:
            n//=p
            k+=int(p>=7)
    return k
N=[n for n in range(1,212) if smooth(n,29)]
print([sum(smooth(n,b) for n in range(1,212)) for b in (7,13,23,29)])
print("Two factors at least 7", [n for n in N if marks(n)>=2])
assert len(N)==139
assert sum(marks(n)>=2 for n in N)==17
assert sum(smooth(n,13) for n in N)==100
assert sum(smooth(n,23) for n in N)==132
assert len(N)-17>106
assert 7**3>211 and 7*29<=211<7*31
