"""Independent small checks for parity-filters.md and short-period.md.

None of the finite sweeps stand in for the proofs.  Python 3.11+, no packages.
"""
from itertools import combinations, product
from math import gcd


def check_minors():
    pts = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (-1, 2, 0), (0, 0, 1))
    edges = set(tuple(x-y for x, y in zip(a, b)) for a, b in product(pts, repeat=2))
    def cross(a, b):
        return tuple(a[(i+1)%3]*b[(i+2)%3] - a[(i+2)%3]*b[(i+1)%3]
                     for i in range(3))
    areas = set(cross(a,b) for a,b in product(edges, repeat=2))
    assert max(abs(x) for c in areas for x in c) == 2
    assert max(abs(sum(x*y for x,y in zip(c,u))) for c,u in product(areas, edges)) == 2


def check_word(h, layers):
    b = h-1
    C, M = 2*h, h+1
    T = b*C-M
    D = (2, M, C, T)
    n = layers*T
    f = bytearray(n+1)
    f[0] = 1
    for i in range(1,n+1):
        f[i] = sum(f[i-a] for a in D if a <= i) == 1
    assert all(f[2*j] for j in list(range(h)) + list(range(h+2,2*h,2)))
    for p in range(2):
        assert bytes(T) not in bytes(f[p::2])
    # Check the polynomial identity and the exact predicted support.
    G = 1
    for _ in range(h-1):
        G ^= (G<<2) ^ (G<<C)
    G ^= 1 ^ (1<<2) ^ (1<<4) ^ (1<<(C+2))
    assert not (G&63)
    G >>= 6
    assert G ^ (G<<2) ^ (G<<C) ^ (1<<(M+3*h-5)) ^ (1<<(T+3*h-5)) == 1
    assert G.bit_count() == 3**(h.bit_length()-1)-2
    F = int.from_bytes(bytearray(sum(f[j+t]<<t for t in range(min(8,n+1-j)))
                                 for j in range(0,n+1,8)), "little")
    same = {2,4,C,C+2,2*C,M+T,2*T}
    valid = 1 | (1<<M) | (1<<T)
    for d in same:
        valid |= F<<d
    assert not (F & ~valid)
    # The opposite-parity assertion checked using a Boolean convolution.
    valid = G | (1<<(3*h-5))
    for d in (3*h-5,3*h-3,5*h-5):
        valid |= F<<d
    while G and (F & ~valid):
        d = (G&-G).bit_length()-1
        valid |= (F << (d+M)) | (F << (d+T))
        G &= G-1
    assert not (F & ~valid)


def check_two_residues(h):
    # Exhaust the remaining possible XOR equations with a single even residue.
    # Except for d=h, equation (1) demands one of the following equalities.
    r = h*h-2*h-1
    for d in range(h//2+1,h):
        def terms(*exps):
            y = set()
            for i in exps:
                y ^= {i%d}
            return frozenset(y)
        def mul(A,B):
            return terms(*(i+j for i in A for j in B))
        L = terms(0,1,h)
        D = terms(h+1,h+1+r)
        rhs = {mul(D,terms(*u)) for u in [(),(0,),(r,),(0,r)]}
        for v in (1,h):
            assert mul(L,terms(0,v)) not in rhs
    assert gcd(h,r) == 1


def check_odd(h):
    for q in range(h+1,2*h,2):
        pts = {}
        for t in range(h+1,q,2):
            for d in [0,1,h]:
                assert (t-d)%q not in pts
                pts[(t-d)%q] = t
        assert len(set(pts) & {h,h-1,0}) <= 1


def check_examples():
    # These examples solve a homogeneous periodic rule with other initial data.
    # They illustrate the scope restriction.  They are not Ulam sequences.
    for q,m,dm,s,row in [
        (76,6,18,0,".11....1..1...........11.111.....111....1...11..1...1.......11..1......111.."),
        (86,11,14,1,"1.....1.111.....1.111...1.1.11....1.1.1.....1.1.1.....1.1.......1.1......1111.....1111")
    ]:
        assert len(row)==q
        h = pow(2,m,q)
        assert pow(2,m+dm,q)==h
        D = [2,h+1,2*h,2*h*h-3*h-1]
        for i,a in enumerate(row):
            assert (a=='1') == (sum(row[(i-j)%q]=='1' for j in D)==1)
            assert a!='1' or row[(s-i)%q]!='1'


if __name__ == '__main__':
    check_minors()
    check_examples()
    for h in (8,16,32,64,128,256):
        check_word(h, 16 if h<=64 else 5)
    for h in (512,1024,2048,4096):
        check_two_residues(h)
        if h<=1024:
            check_odd(h)
    print('Parity and period diagnostics passed')
