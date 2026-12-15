#!/usr/bin/env python3
"""Integer checks for the strict vector-coloring construction."""
from itertools import combinations
from fractions import Fraction

P = [v for v in range(2, 214) if all(v % d for d in range(2, v))]
weights = [1,122,140,81,11,55,118,180,16,36,167,72,114,24,186,200,39,53,87,
           192,64,78,98,102,105,165,184,20,30,44,61,75,91,96,100,111,132,147,
           150,157,160,170,174,197,198,208,210]
assert len(P) == len(weights) == 47
W = dict(zip(P,weights))
def value(n):
    z = 0
    for p in P:
        while n % p == 0:
            z += W[p]
            n //= p
    assert n == 1
    return z % 213
assert sorted(value(n) for n in range(1,214)) == list(range(213))
small = [n for n in range(1,212) if n <= 105 or n not in P]
assert len(small) == 191
omitted = sorted(set(range(213)) - {value(n) for n in small})
assert len(omitted) == 22
def count(k):
    # Each good pair has angle between 120 and 240 degrees.
    pairs = [(i,j) for i,j in combinations(omitted,2) if 71 <= k*(i-j)%213 <= 142]
    assert any(len({i,j,l,m}) == 4 for i,j in pairs for l,m in pairs)
    return len(pairs)
print("Minimum number of good pairs",min(count(k) for k in range(1,213)))
assert 211 in P
assert len({pow(2,k,211) for k in range(210)}) == 210
r = Fraction(209,315)
assert r/209 + (1-r)/212 == Fraction(1,210)
print("Both input maps and the mixture weights are verified.")
