#!/usr/bin/env python3
"""Independent finite stress test of modular-obstruction.md, not a proof of it.

Requires nauty's geng in PATH. Run with python3 -B check_modular.py 14.
Every pair of degree-two vertices is tested, including twins and neighbors.
"""
from collections import Counter
from itertools import combinations
from math import gcd
from subprocess import PIPE, Popen
from sys import argv


def generate(n):
    with Popen(["geng", "-cqfd2D3", str(n)], stdout=PIPE) as proc:
        for line in proc.stdout:
            assert line[0] == 63 + n
            digits = ''.join(format(i - 63, "06b") for i in line[1:-1])
            adj = [set() for _ in range(n)]
            j = 0
            for v in range(n):
                for u in range(v):
                    if digits[j] == '1':
                        adj[u].add(v)
                        adj[v].add(u)
                    j += 1
            assert all(2 <= len(row) <= 3 for row in adj)
            assert all(len(x & y) <= 1 for x, y in combinations(adj, 2))
            yield line.strip().decode(), adj
        if proc.wait():
            raise RuntimeError("geng failed")


def bridge_shores(adj):
    """For each bridge, get the vertex mask on one side of its deletion."""
    clock = 0
    stamp = [0] * len(adj)
    shores = []
    def visit(u, parent):
        nonlocal clock
        clock += 1
        low = stamp[u] = clock
        mask = 1 << u
        for v in adj[u]:
            if v == parent:
                continue
            if stamp[v]:
                low = min(low, stamp[v])
            else:
                new, sub = visit(v, u)
                low = min(low, new)
                mask |= sub
                if new > stamp[u]:
                    shores.append(sub)
        return low, mask
    visit(0, -1)
    assert clock == len(adj)
    return shores


def path_lengths(adj, s, t):
    lengths = set()
    def visit(v, mask):
        if v == t:
            lengths.add(mask.bit_count()-1)
            return
        for w in adj[v]:
            if not mask >> w & 1:
                visit(w, mask | 1 << w)
    visit(s, 1 << s)
    return sorted(lengths)


def run(nmax):
    assert 3 <= nmax <= 62
    counts = Counter()
    closest = {}
    badpairs = {}
    for n in range(3, nmax+1):
        for code, adj in generate(n):
            counts['graphs'] += 1
            terminals = [i for i, row in enumerate(adj) if len(row) == 2]
            p = len(terminals)-2
            b = n - p - 2
            if p < 0:
                continue
            cuts = bridge_shores(adj)
            for s,t in combinations(terminals, 2):
                counts['pairs'] += 1
                if any(((mask >> s) ^ (mask >> t)) & 1 == 0 for mask in cuts):
                    continue
                counts['eligible'] += 1
                lengths = path_lengths(adj, s, t)
                g = gcd(*(k - lengths[0] for k in lengths))
                if all(y-x >= 3 for x,y in zip(lengths, lengths[1:])):
                    badpairs.setdefault(p, (code,s,t,lengths))
                if g in (1,2):
                    continue
                counts['fixed residue'] += 1
                # The strongest applicable modulus is g, or arbitrarily
                # large if g is zero. In the latter case take q > n.
                q = g or (n + 1)
                extra = int(lengths[0] % q != 1)
                slack = 4*p - (b+2) - 8 - 2*extra
                assert slack >= 0, (code, s, t, lengths, p, b, q)
                rec = (slack, code, s, t, lengths, q, p, b)
                closest[extra] = min(closest.get(extra, rec), rec)
        print(n, dict(counts), flush=True)
    print('Minimum fourfold slack and examples by residue case', closest)
    print('First pair with no gap 1 or 2 by number of extra defects', badpairs)


if __name__ == '__main__':
    run(int(argv[1]) if len(argv) > 1 else 14)
