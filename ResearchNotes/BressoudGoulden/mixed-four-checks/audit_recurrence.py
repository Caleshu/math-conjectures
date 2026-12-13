#!/usr/bin/env python3
"""Coefficientwise cross-check without envelopes, all block lists through n=10.

Use python3 audit_recurrence.py. Requires Python >= 3.10, standard library only.
The evaluation base q is larger than the entire word count, so equal values
certify equal coefficient lists. No floating point, hashing or sampling.
"""
from functools import cache
from itertools import permutations
from math import factorial, prod


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def sets(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def compositions(n):
    if n == 0:
        yield ()
    for h in (1, 3, 4):
        if h <= n:
            for rest in compositions(n-h):
                yield (h,) + rest


def graph(sizes):
    n = sum(sizes)
    # Outmasks, indexed by one-hot bits. Higher ordinary ranks beat lower.
    arcs = {1 << i: (1 << i) - 1 for i in range(n)}
    blocks = []
    a = 0
    for h in sizes:
        if h > 1:
            start, end = 1 << a, 1 << (a+h-1)
            arcs[start] |= end
            arcs[end] ^= start
            blocks.append(((1 << h)-1) << a)
        a += h
    return arcs, blocks


def word_audit(arcs, n, bits, answers, count):
    # Enumerate multiset words themselves, score every pair projection
    # directly, and vary the singleton arcs without changing the word.
    single = 1 << n
    left = {v: 2 for v in arcs}
    left[single] = 1
    totals, word = [0]*single, []
    seen = 0

    def pair(u, v):
        sub = [a for a in word if a == u or a == v]
        return sum(j for j in range(1,len(sub)) if sub[j] == u and sub[j-1] == v)

    def visit():
        nonlocal seen
        if len(word) != 2*n+1:
            for v in left:
                if left[v]:
                    left[v] -= 1
                    word.append(v)
                    visit()
                    word.pop()
                    left[v] += 1
            return
        seen += 1
        ordinary = sum(pair(u,v) for u in arcs for v in sets(arcs[u]))
        scores = [ordinary]
        for v in arcs:  # insertion order is 1,2,4,...
            d0, d1 = pair(v,single), pair(single,v)
            scores = [s+d0 for s in scores] + [s+d1 for s in scores]
        for b, s in enumerate(scores):
            totals[b] += 1 << (bits*s)

    visit()
    require(seen == count and totals == answers, "raw word check")
    print("Raw projected words:", seen, "words x", single, "masks agree")


def audit(sizes):
    n = sum(sizes)
    arcs, blocks = graph(sizes)
    top = (1 << n)-1
    mass = factorial(2*n+1)//(2**n)
    bits = mass.bit_length()
    q = 1 << bits
    z = q*q
    us = [(q**i-1)//(q-1) for i in range(2*n+1)]
    fac = [1]
    for j in range(1,n+1):
        fac.append(fac[-1] * ((z**j-1)//(z-1)))

    # Original last-letter recurrence. It retains both the vertex set and
    # the restricted incidence mask. No transitive or block formula is used.
    @cache
    def plain(s):
        if s == 0:
            return 1
        return us[2*s.bit_count()-1] * sum(
            plain(s^i) << (2*bits*(arcs[i]&s).bit_count()) for i in sets(s))

    @cache
    def rooted(s,b):
        if s == 0:
            return 1
        single_last = plain(s) << (2*bits*b.bit_count())
        ordinary_last = sum(
            rooted(s^i,b & ~i) << (bits*(2*(arcs[i]&s).bit_count() + int(not (i&b))))
            for i in sets(s))
        return single_last + us[2*s.bit_count()]*ordinary_last

    # Independent local order enumeration and global order DP.
    @cache
    def local(s):
        return sum(z**sum(bool(arcs[i]&j) for a,i in enumerate(p) for j in p[a+1:])
                   for p in permutations(sets(s)))

    @cache
    def orders(s):
        if not s:
            return 1
        return sum(orders(s^i) << (2*bits*(arcs[i]&s).bit_count()) for i in sets(s))

    denom = prod(fac[h] for h in sizes)
    shuffle, rem = divmod(fac[n], denom)
    require(rem == 0, "shuffle remainder")
    require(shuffle*prod(local(h) for h in blocks) == orders(top), "global order formula")
    K, D = [], []
    for k in range(n+1):
        m = n-k
        odd = prod(us[2*j-1] for j in range(1,m+1))
        K.append(shuffle * odd * prod(us[2*j] for j in range(1,k+1)))
        D.append(odd * prod(us[2*j] for j in range(m+1,n+1)))
    parts, layers = [], [0]*(n+1)
    for s in range(top+1):
        r, k = top^s, s.bit_count()
        shift = sum((arcs[i]&r).bit_count() for i in sets(s))
        v = orders(s)*orders(r) << (2*bits*shift)
        layers[k] += v
        weight = 1 << (2*bits*shift)
        for h in blocks:
            a, e = h&s, h&r
            g, rem = divmod(fac[h.bit_count()],fac[a.bit_count()]*fac[e.bit_count()])
            require(rem == 0, "local Gaussian remainder")
            weight *= g * local(a) * local(e)
        part = weight*K[k]
        require(part == v*D[k], ("split", sizes, s))
        parts.append(part << (bits*k))
    require(all(x == orders(top) for x in layers), ("order layers", sizes))

    # For each bit, sum over membership in S. If the bit is in B but
    # outside S the factor is q^3. Rows of the local matrix are (1,1),(q^3,1).
    for i in sets(top):
        for mask in range(top+1):
            if mask & i:
                continue
            a,e = parts[mask], parts[mask|i]
            parts[mask] = a+e
            parts[mask|i] = (a << (3*bits))+e

    mixed = 0
    results = []
    for b, value in enumerate(parts):
        p = rooted(top,b)
        require(value == p << (bits*b.bit_count()), ("rooted", sizes,b))
        if any(h.bit_count()==4 and 0 < (b&h).bit_count() < 4 for h in blocks):
            mixed += 1
        if n == 4:
            results.append(p)
        total, last, falling = 0, 0, False
        for _ in range(2*n*n+1):
            x = p & (q-1)
            p >>= bits
            total += x
            require(not (falling and x > last), ("dip",sizes,b))
            falling |= x < last
            last = x
        require(p == 0 and total == mass, ("word mass", sizes,b))
    if n == 4:
        word_audit(arcs, n, bits, results, mass)
    for f in (plain, rooted, local, orders):
        f.cache_clear()
    return top+1, mixed


def main():
    print("n block_lists masks any_mixed one_four_masks one_four_mixed")
    counts = [0]*5
    for n in range(4,11):
        row = [0]*5
        for sizes in compositions(n):
            if 4 not in sizes:
                continue
            cases, mixed = audit(sizes)
            row[0] += 1
            row[1] += cases
            row[2] += mixed
            if sizes.count(4) == 1 and 3 not in sizes:
                row[3] += cases
                row[4] += mixed
        require(row[3] == (n-3)*2**n and row[4] == (n-3)*14*2**(n-4), "coverage")
        print(n,*row,flush=True)
        counts = [x+y for x,y in zip(counts,row)]
    print("PASS: lists=%d masks=%d mixed=%d one_four=%d one_four_mixed=%d" % tuple(counts))


if __name__ == "__main__":
    main()
