#!/usr/bin/env python3
from fractions import Fraction as F
from vector import small, value, P
M=[11,14,25,29,31,35,42,50,59,71,72,79,110,138,150,152,174,192,194]
N=[20,30,44,61,75,91,96,100,101,111,132,147,150,157,160,170,174,197,198,202,208,210]
masks=[(210,M),(213,N)]


M0={pow(2,j,211):j for j in range(210)}
assert len(M0)==210 and M0[3]==43 and value(3)==122
for n,T,V in [(210,M,M0.__getitem__),(213,N,value)]:
    assert sorted(set(range(n))-{V(x) for x in small})==T
    gaps=sorted(set(range(n))-{(i-j)%n for i in T for j in T})
    assert gaps and 2 not in {(i+j)%n for i in T for j in T}
    print(n,"unused differences",len(gaps),gaps[0])
a,b=F(140,211),F(71,211)
bad=(400*F(1,211)-a*F(19**2,210)-b*F(22**2,213))/400
assert bad==-F(1,42200)
assert F(19,20)<F(52,53)**2
print("Vector average",bad)
