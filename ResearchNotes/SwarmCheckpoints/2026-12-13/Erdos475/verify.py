#!/usr/bin/env python3
"""Bounded regression checks for the partial construction in README.md.

Only the Python standard library is used. Every claimed positive example is
checked against the literal partial-sum definition. No generality depends on
these tests.
"""
from itertools import accumulate


def check(p, A, word, strong=False):
    assert word is not None
    assert sorted(word) == sorted(A)
    s = [x % p for x in accumulate(word)]
    assert len(s) == len(set(s)), (p, A, word, s)
    if strong:
        assert 0 not in s[:-1]


def unpaired(p, A):
    return {x for x in A if -x % p not in A}


def two_chains(p, A, scale):
    """Attempt the stated alternating-chain criterion for this scale."""
    assert A and p % 2 and sum(A) % p == 0
    S = {x * scale % p for x in A}
    weights = sorted({min(x, p - x) for x in S}, reverse=True)
    bridge = weights[0]
    if p - bridge not in S:
        S = {p - x for x in S}
        scale = p - scale
    S.remove(p - bridge)
    chains = [[], []]
    for w in weights:
        incoming = [a for a in (w, -w) if a % p in S]
        used = set()
        for a in incoming:
            eligible = [i for i in (0, 1) if i not in used
                        and (len(chains[i]) % 2 == 0) == (a > 0)]
            if not eligible:
                return None
            i = eligible[0]
            used.add(i)
            chains[i].append(a)
    X, Y = chains
    word = X + [-bridge] + Y[::-1]
    assert sum(word) == 0
    inverse = pow(scale, -1, p)
    return [x * inverse % p for x in word]


def explicit_zero(p, A):
    assert sum(A) % p == 0
    if not A:
        return []
    S = sorted(unpaired(p, A))
    if len(S) == 0:
        scale = 1
    elif len(S) == 3:
        scale = pow(S[0], -1, p)
    elif len(S) == 4:
        scale = pow(S[0] + S[1], -1, p)
    else:
        raise ValueError("outside the proved zero-total family")
    word = two_chains(p, A, scale)
    check(p, A, word, strong=True)
    return word


def rotate_past(word, z):
    i = word.index(z)
    return word[i+1:] + word[:i]


def explicit(p, A):
    """Solve the proved cases. Return None outside this construction."""
    if len(A) <= 1:
        return list(A)
    T = sum(A) % p
    if T == 0:
        return explicit_zero(p, A) if len(unpaired(p, A)) <= 4 else None
    if len(A) == p - 2:
        whole = set(range(1, p))
        z, = whole - A
        return rotate_past(explicit_zero(p, whole), z)
    legal = False
    for a in sorted(A):
        z = (a - T) % p
        if z and z not in A:
            legal = True
            B = (A - {a}) | {z}
            assert len(B) == len(A) and sum(B) % p == 0
            if len(unpaired(p, B)) <= 4:
                return [a] + rotate_past(explicit_zero(p, B), z)
    assert legal
    return None


def main():
    for p in (2, 3, 5, 7, 11, 13, 17):
        total = tested = cases = 0
        for mask in range(1 << (p - 1)):
            A = {j+1 for j in range(p-1) if mask >> j & 1}
            total += 1
            word = explicit(p, A)
            in_family = (len(A) >= p-5 or len(unpaired(p, A)) <= 2
                         or (sum(A) % p == 0 and len(unpaired(p, A)) <= 4))
            if in_family:
                cases += 1
                assert word is not None
            if word is not None:
                check(p, A, word)
                tested += 1
        print(f"p={p:2d}   subsets={total:5d}   required={cases:5d}   checked={tested:5d}")
    # A counterexample to the sufficiency of trying only this strategy.
    A = {1, 3, 4, 5, 9}
    assert not any(two_chains(11, A, r) for r in range(1, 11))
    check(11, A, [1, 3, 4, 5, 9], strong=True)
    print("All assertions passed, including the limitation of the criterion.")


if __name__ == "__main__":
    main()
