#!/usr/bin/env python3
"""Small independent checks for the proof in two-rail.md.

Test the exceptional theta graphs by direct simple-path enumeration.
For the last local configuration, enumerate partial rung matchings, enforcing
only necessary obstructions established in the proof.
"""
from itertools import combinations, product
from math import gcd


def theta_test():
    for lengths in [(1,2,5), (2,3,3)]:
        adj=[[], []]
        for l in lengths:
            seq = [0]+list(range(len(adj),len(adj)+l-1))+[1]
            adj.extend([] for _ in range(l-1))
            for u,v in zip(seq,seq[1:]):
                adj[u].append(v)
                adj[v].append(u)
        for x,y in combinations(range(2,len(adj)),2):
            L=set()
            def visit(v,seen):
                if v==y:
                    L.add(len(seen)-1)
                    return
                for w in adj[v]:
                    if w not in seen:
                        visit(w,seen|{w})
            visit(x,{x})
            g=gcd(*(d-min(L) for d in L))
            assert g in (1,2), (lengths,x,y,L)
        print("theta",lengths,"passed")


def power(t):
    return t>=4 and t&(t-1)==0


anchors=((0,0,2),(3,3,2))


def compatible(p,q):
    x,y,a=p
    u,v,b=q
    if x==u or y==v:
        return False
    t=abs(u-x)+abs(v-y)
    if power(t+a+b):
        return False
    if (x-u)*(y-v)<0 and t!=a+b:
        return False
    return True


def possible(p):
    x,y,a=p
    if not all(compatible(p,q) for q in anchors):
        return False
    # Through one end-to-end edge of the two-vertex tree and one rung.
    if 1<=x<=2 and 1<=y<=2:
        if power(3+x+(3-y)+a) or power(3+y+(3-x)+a):
            return False
    return True


def local_test():
    required={(side,pos) for side in [0,1] for pos in [1,2]}
    # An external partner inverts a length-two anchor, so its distance
    # to that anchor is at most 3. Use the larger range -4 .. 7.
    candidates=[p for p in product(range(-4,8),range(-4,8),[1,2])
                if (p[0] in (1,2) or p[1] in (1,2)) and possible(p)]
    print("possible incident rungs",candidates)
    configurations=[]
    def extend(chosen,remaining):
        if not remaining:
            configurations.append(tuple(sorted(chosen)))
            return
        side,pos=min(remaining)
        for p in candidates:
            if p[side]!=pos or not all(compatible(p,q) for q in chosen):
                continue
            extend(chosen+[p], remaining-{(0,p[0]),(1,p[1])})
    extend([],required)
    print("before enforcing mates",configurations)
    def mates_available(row):
        for x,y,a in row:
            if a==1:
                continue
            if not any(all((x+s)!=u and (y+s)!=v for u,v,b in row+anchors)
                       for s in [-3,3]):
                return False
        return True
    left=[row for row in configurations if mates_available(row)]
    print("after enforcing mates",left)
    assert not left


if __name__=="__main__":
    theta_test()
    local_test()
