#!/usr/bin/env python3
"""Screen four-port graph pieces. Only terminal signatures are retained."""
from itertools import permutations, combinations
from math import gcd
from subprocess import Popen, PIPE
from collections import Counter

def generate(n):
    with Popen(["geng", "-cqfd2D3", str(n), str(3*n//2-2)], stdout=PIPE) as proc:
        for line in proc.stdout:
            line=line.rstrip(b"\n")
            bits=iter((x-63 >> d)&1 for x in line[1:] for d in range(5,-1,-1))
            adj=[[] for _ in range(n)]
            for v in range(n):
                for u in range(v):
                    if next(bits):
                        adj[u].append(v)
                        adj[v].append(u)
            yield line.decode(),adj
        if proc.wait():
            raise ValueError("geng failed")

def clean(adj):
    n=len(adj)
    for i in range(n-7):
        def go(v,S,h):
            for w in adj[v]:
                if w==i and h in (7,15,31,63):return False
                if w>i and (1<<w)&S==0 and not go(w,S|(1<<w),h+1):
                    return False
            return True
        if not go(i,1<<i,0):return False
    return True

def sig(adj):
    t=[i for i,row in enumerate(adj) if len(row)==2]
    assert len(t)==4
    paths={}
    sums={}
    for j,k in combinations(range(4),2):
        masks=set()
        def dfs(v,S):
            if v==t[k]:
                masks.add(S)
                return
            for w in adj[v]:
                if S&(1<<w)==0:
                    dfs(w,S|(1<<w))
        dfs(t[j],1<<t[j])
        paths[j,k]=paths[k,j]=masks
        sums[j,k]=sums[k,j]=tuple(sorted({x.bit_count()-1 for x in masks}))
    for a,b,c,d in permutations(range(4)):
        if a or c>d:continue
        ls,rs=sums[a,b],sums[c,d]
        matrix=(sums[a,c],sums[a,d],sums[b,c],sums[b,d])
        def pairs(i,j,k,l):
            return tuple(sorted({(x|y).bit_count()-2 for x in paths[i,j] for y in paths[k,l] if not x&y}))
        u=pairs(a,c,b,d)
        v=pairs(a,d,b,c)
        z=pairs(a,b,c,d)
        yield (ls,rs,*matrix,u,v,z), (t[a],t[b],t[c],t[d])

def hits(ls,rs):
    return any((x+y+2)&(x+y+1)==0 for x in ls for y in rs)

def possible(ls,rs,ts):
    if not ts:return not hits(ls,rs)
    g=gcd(*(x+2 for x in ts))
    classes={(x+y+2)%g for x in ls for y in rs}
    p=4%g
    seen=set()
    while p not in seen:
        seen.add(p)
        p=(2*p)%g
    recurring={p}
    q=(2*p)%g
    while q not in recurring:
        recurring.add(q)
        q=(2*q)%g
    return classes.isdisjoint(recurring)

def examine(stop):
    lib={}
    for n in range(4,stop+1,2):
        cnt=Counter()
        for code,adj in generate(n):
            cnt["input"]+=1
            if not clean(adj):continue
            cnt["clean"]+=1
            for w,t in sig(adj):
                ls,rs,ac,ad,bc,bd,u,v,z=w
                lib.setdefault(w,(code,t))
                if not hits(ls,rs):
                    cnt["no adjacent hit"]+=1
                    if possible(ls,rs,u+v):
                        cnt["possible long chain"]+=1
                        print("possible",n,code,t,w,flush=True)
        print(n,cnt,"ordered signatures",len(lib),flush=True)
    return lib

if __name__=='__main__':
    import sys
    examine(int(sys.argv[1]))

def chain_graph(lib, cap=64, joins=(0,1,2)):
    """Use right-end paths as states and explicitly retain revisits."""
    from collections import defaultdict, deque
    tiles={}
    for w, e in lib.items():
        a,b,*_,u,v,z=w
        for l,r in [(a,b),(b,a)]:
            tiles.setdefault((l,r,tuple(sorted(set(u+v)))),e)
    power={2**i for i in range(2,cap.bit_length())}
    start={r for l,r,t in tiles}
    states=set(start)
    queue=deque(start)
    edges=defaultdict(list)
    while queue:
        s=queue.popleft()
        for (l,r,t),e in tiles.items():
            for h in joins:
                if any(x+y+h in power for x in s for y in l):
                    continue
                out=tuple(sorted(set(r).union(x+y+h for x in s for y in t if x+y+h<=cap)))
                edges[s].append((out,h,e))
                if out not in states:
                    states.add(out)
                    queue.append(out)
    print("alphabet",len(tiles),"initial states",len(start),"states",len(states),
          "arcs",sum(map(len,edges.values())))
    width={}
    def paths(s,path):
        if s in width:return width[s]
        if s in path:raise ValueError(("cycle",s,path))
        width[s]=1+max((paths(t,path+[s]) for t,h,e in edges.get(s,[])),default=0)
        return width[s]
    try:
        print("max tiles",max(paths(s,[]) for s in start))
    except ValueError as err:
        print("cycle",err)
        for s in err.args[0][-1]:
            print(s,edges[s][:3])
    return states,edges
