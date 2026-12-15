#!/usr/bin/env python3
# Two small necessary tests for additive projections.
def smooth(primes):
    blocks = [[] for _ in primes]
    for t in range(2,212):
        n=t
        for j,p in enumerate(primes):
            while n%p==0:
                k=j
                n//=p
        if n==1:
            blocks[k].append(t)
    return blocks

def count(primes,cap):
    B=smooth(primes)
    h=[0]*212
    counts=[0]*(len(primes)+1)
    def rec(i,u):
        counts[i]+=1
        if i==len(primes):return
        for w in (range(53) if i else [1]):
            v=u.copy()
            for t in B[i]:
                z=h[t]=(w+h[t//primes[i]])%53
                v[z]+=1
                if v[z]>cap:break
            else:
                rec(i+1,v)
    rec(0,[1]+[0]*52)
    print(primes,cap,1+sum(map(len,B)),counts)
    assert counts[-1]==0

count([2,3,5],1)
count([2,3,5,7,11,13],2)
