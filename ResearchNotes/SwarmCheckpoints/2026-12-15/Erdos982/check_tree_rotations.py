"""Regression checks for tree-rotations-20261215.md.  Standard library."""
from itertools import combinations, product
from random import Random
from math import prod

rng = Random(982015)
def determinant(rows):
    """Cofactor expansion by column masks, integer arithmetic."""
    tab = {0:1}
    for row in rows:
        new = {}
        for mask, value in tab.items():
            for j, a in enumerate(row):
                if a and not (mask>>j)&1:
                    sign = -1 if (mask>>(j+1)).bit_count()%2 else 1
                    new[mask|1<<j] = new.get(mask|1<<j, 0)+sign*a*value
        tab = new
    return tab.get((1<<len(rows))-1, 0)

def forest(n, edges):
    labels = list(range(n))
    for x,y in edges:
        a,b = labels[x],labels[y]
        if a==b: return None
        labels = [a if i==b else i for i in labels]
    return [labels.count(i) for i in set(labels)]

def tree_test(tree, n):
    def row(p,x,y,u):
        return [int(i==x)-int(i==p)-u*(int(i==y)-int(i==p)) for i in range(1,n)]
    bound = 1
    for q in range(n):
        bound *= prod(forest(n,[(x,y) for p,x,y in tree if p==q]))
    signs = []
    for mask in range(1<<(n-1)):
        edges = [(p, y if (mask>>i)&1 else x) for i,(p,x,y) in enumerate(tree)]
        coeff = determinant([[int(k==z)-int(k==p) for k in range(1,n)] for p,z in edges])
        assert abs(coeff)==int(bool(forest(n,edges)))
        signs.append((-1)**mask.bit_count()*coeff)
    b = sum(map(abs,signs))
    assert b%2==1 and b<=bound and b<2**(n-1)
    assert abs(sum(signs))==1
    u = [rng.randrange(-11,12) for _ in tree]
    assert sum(a*prod(t for j,t in enumerate(u) if (mask>>j)&1)
               for mask,a in enumerate(signs)) == determinant([row(*e,t) for e,t in zip(tree,u)])
    return b

def prufer(n, code):
    vertices = set(range(n))
    edges = []
    while code:
        x = min(vertices-set(code))
        edges.append((x,code[0]))
        vertices.remove(x)
        code = code[1:]
    edges.append(tuple(vertices))
    return edges

def tree_tests():
    count = total = 0
    for n in range(3,9):
        seqs = product(range(n),repeat=n-2) if n<=5 else (
            rng.choices(range(n),k=n-2) for _ in range(100))
        for code in seqs:
            edges = prufer(n,code)
            witnesses = [sorted(set(range(n))-{x,y}) for x,y in edges]
            ps = product(*witnesses) if n<=5 else [
                [rng.choice(s) for s in witnesses]]
            for pins in ps:
                tree = [(p,x,y) for p,(x,y) in zip(pins,edges)]
                total += tree_test(tree,n)
                count += 1
    print(count,'witnessed target trees,',total,'nonzero monomials')
    assert tree_test([(0,2,1),(1,0,2)],3)==3

def hull(points):
    def side(L):
        out = []
        for x,y in L:
            while len(out)>1:
                (a,b),(c,d) = out[-2:]
                if (c-a)*(y-b)>(d-b)*(x-a): break
                out.pop()
            out.append((x,y))
        return out[:-1]
    s = sorted(set(points))
    return side(s)+side(s[::-1]) if len(s)>1 else s

def counts(P,t):
    # t=0 gives Z[i], t=1 gives Z[exp(pi*i/3)].
    # Choose the order 4 or order 3 subgroup respectively.
    n = len(P)
    total = extra = separate = 0
    neighbors = [set() for p in P]
    for i,(x,y) in enumerate(P):
        groups = {}
        classes = {}
        for j,(a,b) in enumerate(P):
            if i==j: continue
            u,v = a-x,b-y
            r = u*u+t*u*v+v*v
            orbit = []
            for _ in range(4-t):
                orbit.append((u,v))
                u,v = (-v,u) if t==0 else (-u-v,u)
            assert (u,v)==(a-x,b-y)
            key = min(orbit)
            classes.setdefault(r,set()).add(key)
            groups.setdefault(key,[]).append(j)
        total += len(classes)
        extra += sum(len(s)-1 for s in classes.values())
        separate += len(groups)
        for group in groups.values():
            for j in group: neighbors[j].update(group)
    reached = {0}
    for _ in range(n): reached |= set().union(*(neighbors[j] for j in reached))
    assert len(reached)<n
    assert total+extra==separate and 2*separate>=n*n
    if all(len({(a-x)**2+t*(a-x)*(b-y)+(b-y)**2 for a,b in P})<=n//2 for x,y in P):
        assert 2*extra>=(2+n%2)*n
    return extra, n*(n-1)-separate

def count_tests():
    tests = split = tied = 0
    for t in (0,1):
        grid = list(product(range(-4,5), repeat=2))
        for it in range(65):
            pts = hull(rng.sample(grid, rng.randrange(5,34)))
            for size in range(2,len(pts)+1):
                for sub in combinations(pts,size):
                    x,y = counts(sub,t)
                    tests += 1
                    split += x
                    tied += y
    print(tests,'exact subpolygons,',split,'extra classes,',tied,'retained savings')
    assert split>0 and tied>0

if __name__=='__main__':
    tree_tests()
    count_tests()
