#!/usr/bin/env python3
from collections import Counter
from struct import iter_unpack
from pathlib import Path
root=Path(__file__).resolve().parent

def compact(n):
    for p in (2,5,7):
        while n%p==0:n//=p
    return n==1

n=reg=extra=0
for v in iter_unpack('8B',(root/'d3core.bin').read_bytes()):
    n+=1
    x=(0,1)+v[:6]
    if len(set(x[j:j+4] for j in range(5)))<5:
        reg+=1
        continue
    d=x[2]
    assert d!=0 and x==(0,1,d,(1-d)%53,2*d%53,(1-2*d)%53,3*d%53,(1-3*d)%53)
    extra+=1
print('total',n,'repeated',reg,'exceptional',extra)
assert (n,reg,extra)==(24951,24899,52)

C=[i for i in range(1,71) if compact(i)]
assert len(C)==20
T=[1,2,4,5,7]
assert all(any(a*b*c==n for a in T for b in T for c in T) for n in C)

# The complete centered mask B3 on the two extra four-cycles.
for e,mask in [(33,[6,17,27,38,48]),(45,[5,14,23,40,49])]:
    A=set(mask);maximum=0
    for a in A:
        for d in range(1,53):
            trio={a,(a+d)%53,(a+2*d)%53}
            if not trio<=A:continue
            other=A-trio
            for s in other:
                t,=other-{s}
                weights=[d,s-a,t-a]
                h=set()
                for m in C:
                    z=0
                    for p,b in zip((2,5,7),weights):
                        while m%p==0:m//=p;z+=b
                    assert m==1
                    h.add(z%53)
                maximum=max(maximum,len(h))
    print('cycle 0 1 0',e,'at most',maximum,'of',len(C))
    assert maximum==12
