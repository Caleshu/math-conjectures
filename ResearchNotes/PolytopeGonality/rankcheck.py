"""Independent rank checker (separate from gk.c), used to verify every winning divisor in certificates.json.

A divisor D has rank >= r if D - E is equivalent to an effective divisor for every effective E of degree r.
Equivalence to an effective divisor is decided by moving all debt to one vertex q by reverse firings
and then q-reducing with Dhar's burning algorithm.

Run: python3 rankcheck.py   (checks certificates.json)
"""
import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, "graphs", f"{name}.txt")) as f:
        lines = f.read().split("\n")
    n, _ = map(int, lines[0].split())
    nb = [[] for _ in range(n)]
    for line in lines[1:]:
        if line.strip():
            u, v = map(int, line.split())
            nb[u].append(v)
            nb[v].append(u)
    return n, nb


def q_reduce(D, q, n, nb):
    D = D[:]
    while True:
        burnt, cnt, stack = {q}, [0] * n, [q]
        while stack:
            u = stack.pop()
            for w in nb[u]:
                if w in burnt:
                    continue
                cnt[w] += 1
                if cnt[w] > D[w]:
                    burnt.add(w)
                    stack.append(w)
        if len(burnt) == n:
            return D
        for u in range(n):
            if u in burnt:
                continue
            k = sum(1 for w in nb[u] if w in burnt)
            D[u] -= k
            for w in nb[u]:
                if w in burnt:
                    D[w] += 1


def winnable(D, n, nb):
    neg = [v for v in range(n) if D[v] < 0]
    if not neg:
        return True
    q, D = neg[0], D[:]
    while True:
        bad = [u for u in range(n) if u != q and D[u] < 0]
        if not bad:
            break
        u = bad[0]
        D[u] += len(nb[u])
        for w in nb[u]:
            D[w] -= 1
    return q_reduce(D, q, n, nb)[q] >= 0


def rank_at_least(D, r, n, nb):
    for E in itertools.combinations_with_replacement(range(n), r):
        T = D[:]
        for v in E:
            T[v] -= 1
        if not winnable(T, n, nb):
            return False
    return True


if __name__ == "__main__":
    with open(os.path.join(HERE, "certificates.json")) as f:
        certs = json.load(f)
    all_ok = True
    for c in certs:
        n, nb = load(c["graph"])
        D = [0] * n
        for v, k in c["divisor"].items():
            D[int(v)] = k
        ok = sum(D) == c["degree"] and rank_at_least(D, c["rank"], n, nb)
        all_ok &= ok
        print(f'{c["graph"]:28s} degree {c["degree"]:3d} rank >= {c["rank"]}: {"verified" if ok else "FAILED"}')
    print("all certificates verified:", all_ok)
