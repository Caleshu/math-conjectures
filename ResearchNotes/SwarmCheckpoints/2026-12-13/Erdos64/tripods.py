#!/usr/bin/env python3
"""Exact terminal spectra, disjoint tripods and four-edge subdivision roles.

Pure Python 3. Adjacency lists are followed by the three ordered terminals.
Terminal roles across an external edge are complementary under inv below.
"""
from collections import defaultdict
from itertools import permutations, product

cases={
 'single':([[]],[0,0,0]),
 'triangle':([[1,2],[0,2],[0,1]],[0,1,2]),
 's7':([[3, 4, 6], [4, 5], [5, 6], [0, 5], [0, 1, 6], [1, 2, 3], [0, 2, 4]],[1,2,3]),
 'g7':([[3, 5, 6], [4, 5], [4, 6], [0, 5], [1, 2, 6], [0, 1, 3], [0, 2, 4]],[1,2,3]),
 'g15':([[5, 8, 11], [6, 10, 14], [7, 12, 13], [8, 9, 12], [10, 11], [0, 9, 11], [1, 13], [2, 13, 14], [0, 3, 12], [3, 5], [1, 4, 14], [0, 4, 5], [2, 3, 8], [2, 6, 7], [1, 7, 10]],[4,6,9])}

def check_inputs(adj, ports):
    n = len(adj)
    assert n > 0 and len(ports) == 3
    for i,row in enumerate(adj):
        assert len(row) == len(set(row)) == 3 - ports.count(i)
        assert i not in row and all(i in adj[j] for j in row)


def spectra(adj, ports):
    """Return exact lengths of simple cycles and terminal paths.

    The reported path lengths include one subsequent external edge.
    """
    cycles = set()
    lengths = {(i,j):set() for i,j in [(0,1),(0,2),(1,2)]}
    for root in range(len(adj)):
        def dfs(v, seen):
            for ij in lengths:
                i,j = ij
                if (root,v) == (ports[i],ports[j]):
                    lengths[ij].add(len(seen))
            for w in adj[v]:
                if w == root and len(seen) >= 3:
                    cycles.add(len(seen))
                if w not in seen:
                    dfs(w, seen | {w})
        dfs(root,{root})
    return sorted(cycles), [sorted(L) for L in lengths.values()]


def tripods(adj,ports):
    """Record three paths sharing only their common starting vertex."""
    out={}
    for a,row in enumerate(adj):
        if len(row)!=3:
            continue
        def paths(v,forbid):
            if v in ports:
                yield (v,)
                return
            for w in adj[v]:
                if w in forbid:
                    continue
                for p in paths(w,forbid|{w}):
                    yield (v,)+p
        allp={v:[] for v in ports}
        for p in paths(a,{a}):
            allp[p[-1]].append(p)
        for z in product(*(allp[v] for v in ports)):
            if sum(len(p)-1 for p in z)==len(set().union(*(set(p[1:]) for p in z))):
                out[tuple(len(p)-1 for p in z)]=(a,z)
    return out


# Half-edge roles for a subdivision into chains of length four.
# 0 idle, 1 at a branch, 2 at a branch neighbor facing the branch,
# 3 at a branch neighbor facing the midpoint, 4 at the midpoint.
inv=(0,2,1,4,3)
allowed=sorted({(0,0,0),(1,1,1),*permutations((0,2,3)),*permutations((0,4,4))})


def transfer(adj,ports):
    """Enumerate every consistent local assignment, ignoring external mates."""
    rows=[list(r) for r in adj]
    for i,v in enumerate(ports):
        rows[v].append(-1-i)
    n=len(rows)
    labels=[[-1]*3 for _ in rows]
    seen=[False]*n
    ans=defaultdict(set)
    def visit(depth,branches):
        if depth==n:
            sig=tuple(labels[v][rows[v].index(-1-i)] for i,v in enumerate(ports))
            ans[sig].add(branches)
            return
        v=max((v for v in range(n) if not seen[v]),
              key=lambda v:sum(k>=0 for k in labels[v]))
        seen[v]=True
        for t in allowed:
            if any(x>=0 and x!=y for x,y in zip(labels[v],t)):
                continue
            changed=[]
            for j,w in enumerate(rows[v]):
                if w<0:
                    labels[v][j]=t[j]
                elif not seen[w]:
                    k=rows[w].index(v)
                    labels[w][k]=inv[t[j]]
                    changed.append((w,k))
            visit(depth+1,branches+int(1 in t))
            for w,k in changed:
                labels[w][k]=-1
            for j,w in enumerate(rows[v]):
                if w<0:
                    labels[v][j]=-1
        seen[v]=False
    visit(0,0)
    return dict(ans)


def main():
    for name,(adj,ports) in cases.items():
        check_inputs(adj,ports)
        cs,ls=spectra(adj,ports)
        assert all(x & (x-1) for x in cs)
        assert all(L==list(range(L[0],L[-1]+1)) for L in ls)
        print(name,"cycles",cs,"turn lengths",[(L[0],L[-1]) for L in ls],
              "weight sum",sum(L[-1]-2*L[0] for L in ls))
    adj,ports=cases["g15"]
    t=tripods(adj,ports)
    for lengths in ((2,2,5),(5,2,5),(2,5,2),(5,5,2)):
        print("tripod",lengths,t[lengths])
    roles=transfer(adj,ports)
    print("all four-edge signatures",roles)
    assert roles == {(0,0,0):{0},(1,2,2):{1},(1,1,4):{3},
                     (1,1,3):{3},(1,3,1):{3},(1,4,1):{3}}


if __name__ == "__main__":
    main()
