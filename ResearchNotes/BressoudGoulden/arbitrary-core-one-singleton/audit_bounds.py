#!/usr/bin/env python3
"""Independent last-letter audit and exact examples for the uniform certificate.
Run after generating the four tables, in their directory, with Python 3.10+.
"""
from functools import cache
from fractions import Fraction
from itertools import permutations
from math import factorial
from pathlib import Path
import verify_moments as vm


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def rows(filename):
    return [list(map(int,row.split()[1:])) for row in Path(filename).read_text().splitlines()
            if row.startswith("row ")]


def compare_tables():
    raw = rows("dual-small.txt")+rows("dual-individual.txt")
    grouped = rows("moment-small.txt")+rows("moment-intervals.txt")
    table = {(n,b):(a,z) for n,b,a,z,t in raw}
    require(len(table)==len(raw) and
            set(table)=={(n,b) for n in range(1,50) for b in range(n+1)}, "dual coverage")
    exact = 0
    for n,lo,hi,a,z,t in grouped:
        require(0<=lo<=hi<=n, "interval")
        for b in range(lo,hi+1):
            l,r = table.pop((n,b))
            require(a<=l and r<=z, ("containment",n,b,l,r,a,z))
            if lo==hi:
                require((a,z)==(l,r), ("same bounds",n,b))
                exact += 1
    require(not table,"group coverage")
    print("All",len(raw),"individual bands contained in",len(grouped),"grouped bands.")
    print("Identical endpoints on all",exact,"groups with a single b.")


def bits(s):
    while s:
        v = s & -s
        yield v.bit_length()-1
        s ^= v


def transitive(n):
    return [(1<<v)-1 for v in range(n)]


def carousel(n):
    # Delete the last vertex of the next odd carousel when n is even.
    m = n if n%2 else n+1
    return [sum(1<<w for w in range(n) if 0<(w-v)%m<=m//2) for v in range(n)]


def reverse(a, pairs):
    b = a[:]
    for i,j in pairs:
        b[i] ^= 1<<j
        b[j] ^= 1<<i
    return b


def all_tournaments(n):
    pairs = [(i,j) for i in range(n) for j in range(i)]
    for mask in range(1<<len(pairs)):
        yield reverse(transitive(n), [pairs[i] for i in bits(mask)])


def ordinary(a):
    """Ordinary order histogram by summing over first vertices."""
    n = len(a)
    m = n*(n-1)//2
    @cache
    def visit(s):
        if not s:
            return [1]
        j = s.bit_count()
        v = [0]*(1+j*(j-1)//2)
        for i in bits(s):
            d = (a[i]&s).bit_count()
            for k,x in enumerate(visit(s^(1<<i))):
                v[d+k] += x
        return v
    hist = visit((1<<n)-1)
    visit.cache_clear()
    if n<=5:
        brute = [0]*(m+1)
        for p in permutations(range(n)):
            score = sum((a[v]>>w)&1 for j,v in enumerate(p) for w in p[j+1:])
            brute[score] += 1
        require(brute == hist, "permutation check")
    v = sum((2*i-m)**2*t for i,t in enumerate(hist))
    gaps = sum((2*x.bit_count()-n+1)**2 for x in a)
    require(sum(hist)==factorial(n) and hist==hist[::-1], "order mass and reflection")
    require(3*v==factorial(n)*(m+gaps) and 3*gaps<=n*(n*n-1), "variance identity")
    return hist, Fraction(v,factorial(n))


def convolution(f,w):
    out = [0]*(len(f)+2*len(w)-2)
    for j,z in enumerate(w):
        if z:
            for i,x in enumerate(f):
                out[2*j+i] += z*x
    return out


def band(f):
    l,h,v = f
    A = next((i for i,x in enumerate(l) if x<0),len(l))
    Z = next((i for i in range(len(h)-1,-1,-1) if h[i]<0),-1)
    bad = [(i,-v[i]) for i in range(A+1,Z+1) if v[i]<0]
    return A,Z,bad


def raw_and_uniform(n):
    data = vm.kernels(n)
    table = []
    for b in range(n+1):
        p = vm.start(n,data,b,b)
        f = p
        for j in range(1,n):
            f = [vm.step(z,j) for z in f]
        require(not band(f)[2],("uniform",n,b))
        table.append((p,f))
    return table


def verify_graph(a,table,label=None):
    """Use the full recurrence with the singleton present or absent.
    Polynomial evaluation is packed in base 2^w strictly above the word count.
    """
    n = len(a)
    top = (1<<n)-1
    W, var = ordinary(a)
    bounds = []
    fac = factorial(n)
    for b,(raw,uniform) in enumerate(table):
        actual = [convolution(f,W) for f in raw]
        for f,g in zip(actual,uniform):
            require(len(f)==len(g) and all(x>=fac*y for x,y in zip(f,g)),
                    ("universal lower bound",n,a,b))
        bounds.append(actual)
    if label:
        loose = [convolution(f,W) for f in vm.start(n,vm.kernels(n),0,n)]
        A,Z,bad = band(loose)
        fixed = band(bounds[n//2])
        print(label, "3*Var(2c) =",3*var,"all b =", (A,Z), "positive V =",bad,
              "b=5 =",fixed[:2])
        if label=="transitive":
            require((A,Z)==(98,113) and bad[0]==(99,440058695818), "obstruction")
        if label=="near-regular":
            require((A,Z)==(101,110) and not bad, "comparison")

    mass = factorial(2*n+1)//(2**n)
    w = mass.bit_length()
    q = 1<<w
    intervals = [(q**i-1)//(q-1) for i in range(2*n+1)]

    @cache
    def plain(s):
        if not s:
            return 1
        return intervals[2*s.bit_count()-1]*sum(
            plain(s^(1<<i)) << (2*w*(a[i]&s).bit_count()) for i in bits(s))

    @cache
    def root(s,b):
        if not s:
            return 1
        single = plain(s) << (2*w*b.bit_count())
        other = sum(root(s^(1<<i), b&~(1<<i)) <<
                    (w*(2*(a[i]&s).bit_count()+1-((b>>i)&1))) for i in bits(s))
        return single + intervals[2*s.bit_count()]*other

    for mask in range(top+1):
        b = mask.bit_count()
        p = root(top,mask) << (w*b)
        last = prev_d = total = 0
        falling = False
        for l,h,v in zip(*bounds[b]):
            c = p & (q-1)
            p >>= w
            d = c-last
            require(l<=d<=-h and prev_d-d>=v, ("difference comparison",n,a,mask))
            require(not(falling and d>0), ("dip",n,a,mask))
            falling |= d < 0
            total += c
            last,prev_d = c,d
        require(not p and total==mass, ("mass",n,a,mask))
    plain.cache_clear()
    root.cache_clear()
    return top+1


def main():
    compare_tables()
    cases = graphs = 0
    for n in range(1,6):
        table = raw_and_uniform(n)
        for a in all_tournaments(n):
            cases += verify_graph(a,table)
            graphs += 1
    print("All labeled ordinary cores through n=5:",graphs,"cores,",cases,"rooted cases.")
    table = raw_and_uniform(10)
    irregular = reverse(carousel(10),[(0,1),(0,2),(0,3),(3,6),(4,5)])
    for name,a in [("transitive",transitive(10)),("near-regular",carousel(10)),
                   ("irregular",irregular)]:
        cases += verify_graph(a,table,name)
        graphs += 1
    print("PASS: cores=%d rooted_cases=%d" % (graphs,cases))


if __name__=="__main__":
    main()
