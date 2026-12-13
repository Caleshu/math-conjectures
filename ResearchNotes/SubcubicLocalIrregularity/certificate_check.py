"""Regenerate and cross-check the untrusted data in MarkedCycle.lean.

The Lean proof checks the data directly, so neither this program nor its
method of selecting records has to be trusted. This script only reads files.
"""

from ast import literal_eval
from collections import Counter
from itertools import product
from pathlib import Path
from cycle_closure import alphabet, colors, compose, need, states, step


def minimal(collection):
    result = []
    for m in sorted(set(collection), key=len):
        if not any(s <= m for s in result):
            result.append(m)
    return result


def encode(m):
    return [sum(1 << i for i,b in enumerate(states) if (a,b) in m) for a in states]


def offers(m):
    output = set()
    for a,b in product(colors,repeat=2):
        w = [a,b,"b"]
        if ((a,w.count(a)), (b,w.count(b))) in m:
            output.add(w.count("b"))
    return tuple(sorted(output))


def main():
    alphabet_matrices = [step(x) for x in alphabet]
    initial = frozenset((a,b) for a,b in product(states,repeat=2)
                        if a[0] == b[0] and a[1] != b[1])

    def extend(family):
        return {compose(x,m) for m in family for x in alphabet_matrices}

    pairs = extend(extend([initial]))
    triples = extend(pairs)
    need(all(offers(m) for m in pairs), "triangle")
    kept = minimal(triples)
    while True:
        fresh = minimal(set(kept) | extend(kept))
        if set(fresh) == set(kept):
            break
        kept = fresh
    kept.sort(key=lambda m:(len(m), encode(m)))
    need(all(len(offers(m)) >= 2 for m in kept), "bad record")

    def witness(m):
        return next(i for i,t in enumerate(kept) if t <= m)

    rows = [(encode(m), [witness(compose(x,m)) for x in alphabet_matrices])
            for m in kept]
    start = [witness(compose(x,compose(y,compose(z,initial))))
             for x,y,z in product(alphabet_matrices,repeat=3)]
    source = Path(__file__).with_name("MarkedCycle.lean").read_text(encoding="utf-8")
    published = source.split("def cert : List Record := ",1)[1]
    recorded, published = published.split("def seeds : List Nat := ",1)
    need(literal_eval(recorded.strip()) == rows, "wrong certificate")
    need(literal_eval(published.split("def lookup",1)[0].strip()) == start, "wrong seeds")
    print("Retained lower relations", len(rows))
    print("Stem degree sets on the records", sorted(Counter(map(offers,kept)).items()))
    print("Three-letter seeds and verified transitions", len(start), len(rows)*5)
    print("PASS")


if __name__ == "__main__":
    main()
