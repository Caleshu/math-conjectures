#!/usr/bin/env python3
from fractions import Fraction as F
N=44730
for q,limit,top in ((211,10,91),(212,53,90),(213,96,89)):
    excess=F(210*N,q)-44100
    allweight=F(N,q)-1-excess/5
    sec=F(142*(q+59*(q-71)),q*q)
    first=F(210*limit,q)-1
    matrix=32*(F(N,q)-1)+excess+903
    assert allweight-sec-first>1
    assert (allweight-sec-first-1)**2>matrix
    print("q",q,"requires a first-coordinate fiber of size at least",limit+1)
for q in range(44731):
    assert F(44730-q,2)+max(0,10*(q-44520)-214)>=F(189,2)
print("Layer disagreement at least 189/89460")
