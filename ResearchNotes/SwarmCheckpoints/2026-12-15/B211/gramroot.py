#!/usr/bin/env python3
"""Rational checks on the only transcendental inputs and final inequalities in Gram.md."""
from fractions import Fraction as F
from math import factorial
def at(x):
    return sum(F((-1)**k,x**(2*k+1)*(2*k+1)) for k in range(35))
# Machin's formula and alternating-series error
p=16*at(5)-4*at(239)
err=F(16,71*5**71)+F(4,71*239**71)
ang=2*p/14910
assert 0<ang<F(1,2000)
D=10**14
for e,w in enumerate([99999991120788,42140745280]):
    s=sum((-1)**k*ang**(2*k+e)/factorial(2*k+e) for k in range(8))
    assert abs(s*D-w)+D*(2*err/14910+ang**(16+e)/factorial(16+e))<1
# During 14910 steps, vector error ≤ 5k / D by induction
assert 5*14910<100000 and 2*(1+F(100000,D))+2<5
q=211;N=210*213
assert N-q*q==209
lower=F(N,q)-1-F(209,3)
first=F(210*422,q*q)-1
second=F(213*(105**2+106),2*q*q)
assert first<1 and second<27 and lower>141
assert F(N,q)-1<211 and 50*211<103**2
assert lower-first-second>104
print("Rational enclosure and strict matrix bound verified")
