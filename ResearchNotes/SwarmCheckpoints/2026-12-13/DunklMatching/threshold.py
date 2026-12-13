"""Threshold-graph ballot and suffix counts vs direct matching ranks."""
from sys import stdin,argv
from collections import Counter
from itertools import product

def code(t):
    bits=[t[j] for j in range(1,len(t)) for i in range(j)]
    bits+=[0]*(-len(bits)%6)
    return chr(len(t)+63)+''.join(chr(63+sum(bit<<(5-p) for p,bit in enumerate(bits[j:j+6]))) for j in range(0,len(bits),6))

def ballot(t):
    n=len(t)
    vals=[0]*(n//2+1)
    # Scan subsets in the original order. At the end check every suffix.
    def visit(j,height,mask,downs):
        if j==n:
            budget=0
            for k in range(n-1,-1,-1):
                budget+=t[k]-((mask>>k)&1)
                if budget<0:return
            vals[downs]+=1
            return
        visit(j+1,height+1,mask,downs)
        if height>0:visit(j+1,height-1,mask|(1<<j),downs+1)
    visit(0,0,0,0)
    while not vals[-1]:vals.pop()
    return vals

def words():
    for n in range(8,12):
        for r in product((0,1),repeat=n-2):
            yield (0,)+r+(1,)

if len(argv)>1 and argv[1]=='emit':
    for t in words():print(code(t))
else:
    it=words();seen=Counter()
    for line in stdin:
        if line.startswith('FINISHED'):continue
        k,*h=line.split();t=next(it)
        assert k==code(t)
        assert list(map(int,h))==ballot(t),(t,h,ballot(t))
        seen[len(t)]+=1
    assert next(it,None) is None
    print('Threshold graph vectors checked',sum(seen.values()),sorted(seen.items()))
