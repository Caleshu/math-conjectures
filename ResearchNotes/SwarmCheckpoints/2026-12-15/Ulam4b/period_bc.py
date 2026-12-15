"""Check the local period obstruction in period-bc.md by finite Boolean search."""
from itertools import combinations, product
from functools import lru_cache
from subprocess import run, PIPE
from axes_robust import check


@lru_cache(None)
def initial(h):
    b = h-1
    C, M = 2*h, h+1
    T = b*C-M
    f = bytearray(T)
    f[0] = 1
    for i in range(1, T):
        f[i] = sum(f[i-d] for d in (2,M,C) if d <= i) == 1
    return f


def mask(off, h=512):
    b, C, M = h-1, 2*h, h+1
    f = initial(h)
    T = len(f)
    return [j for (q,r), j in ID.items() if (i := (b*(r+off)-q*M) % (b*C)) < T and f[i]]


ID = {p:i for i,p in enumerate(product(range(-4,6),range(-16,17)),1)}


def clauses(off):
    for i,j in combinations(mask(off),2):
        yield (-i,-j)
    for (q,r), x in ID.items():
        A = [ID.get((q-1,r+d)) for d in (-1,0,1)] + [ID.get((q+1,r))]
        for u,v in combinations([a for a in A if a is not None],2):
            yield (-x,-u,-v)
        if None not in A:
            yield (-x,*A)
            for a in A:
                yield (x,-a,*(u for u in A if u!=a))
    yield tuple(ID[q,j]for q in (0,1)for j in range(-8,9))


def prove(off):
    axioms = list(clauses(off))
    text = ('p cnf %d %d\n'%(len(ID),len(axioms))
            + ''.join(' '.join(map(str,c))+' 0\n' for c in axioms))
    p = run(['cadical','-q','--plain','--lrat','--no-binary','-','-'],
            input=text.encode(),stdout=PIPE,timeout=10)
    assert p.returncode==20
    print("center",off,"mask",len(mask(off)),"steps",check(axioms,p.stdout))


def reference(h,r):
    if r < 32:
        return r
    if r <= h-32:
        return 48
    if r < h+32:
        return r-h+512
    if r <= 2*h-32:
        return 560
    return 1008


if __name__=='__main__':
    for off in (0,16,48,496,512,528,560,1008):
        prove(off)
    for h in (512,1024):
        for r in range(0,2*h,16):
            assert mask(r,h)==mask(reference(h,r))
    print("separate mask diagnostics passed")
