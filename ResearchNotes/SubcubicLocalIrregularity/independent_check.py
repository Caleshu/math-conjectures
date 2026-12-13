"""Independent finite checks for the subcubic proof. No imports from the first checker.

This verifier uses both INSIDE path-end degrees, gluing two relations by
the edge condition (equal colors and unequal degrees). It forms local
patterns by permutations of the three types of partitions of 3. For
the second part it enumerates edge colors on the small replacement
regions directly. Python 3 and the standard library suffice.
"""
from collections import Counter
from itertools import permutations, product


def require(condition, *context):
    if not condition:
        raise RuntimeError(context)


# States are integers. color = 0 for red, 1 for blue, 2 for green.
def s(color, degree):
    return color * 3 + degree - 1


def color(a):
    return a // 3


def degree(a):
    return 1 + a % 3


def join(a, b):
    return color(a) == color(b) and a != b


C = range(3)
S = range(9)
V2, V3 = set(), set()
for a, b, c in permutations(C):
    V2.add((s(a, 1), s(b, 1)))
    V2.add((s(a, 2), s(a, 2)))
    V3.add((s(a, 1), s(b, 1), s(c, 1)))
    V3.add((s(a, 3),) * 3)
    V3.update(permutations((s(a, 2), s(a, 2), s(b, 1))))
require(len(V2) == 9 and len(V3) == 27)


def inside(allowed):
    return frozenset((x,y) for x,y,z in V3 if z in allowed)


def cycle_check():
    # A single vertex has two open edges. Enforce only the side edge.
    columns = [frozenset(V2), inside({s(0,1),s(0,2)})]
    columns += [inside({z for z in S if color(z) != 0 and degree(z) != d})
                for d in (1,2,3)]
    # Compute all possible stem labels at the root for every possible
    # pair of path-end states. This also tests b/g symmetry explicitly.
    completions = {(a,b): {z for x,y,z in V3 if join(x,a) and join(y,b)}
                   for a in S for b in S}
    tables = [{a: {y for x,y in K if join(a,x)} for a in S} for K in columns]

    def extend(family):
        return {frozenset((a,b) for a,u in P for b in T[u])
                for P in family for T in tables}

    def allowed(P):
        A = set().union(*(completions[x] for x in P))
        blue = {degree(z) for z in A if color(z) == 1}
        green = {degree(z) for z in A if color(z) == 2}
        require(blue == green, "asymmetry", P)
        return tuple(sorted(blue))

    pairs = extend(columns)
    require(all(allowed(P) for P in pairs), "empty triangle signature")
    front = extend(pairs)
    seen = set()
    lengths = []
    hist = Counter()
    while front:
        lengths.append(len(front))
        for P in front:
            a = allowed(P)
            require(len(a) >= 2, "cycle with singleton or empty output", P)
            hist[a] += 1
        seen.update(front)
        front = extend(front) - seen
    print("Inside path-end relations for lengths >= 3", len(seen))
    print("First appearances by length, starting at 3", lengths)
    print("Available blue stem degrees", sorted(hist.items()))


def raw_profiles(edges, leaves):
    """A color at each edge, no state recursion. Each leaf is a port.
    For a fixed port color and its exterior degree, return an interior
    coloring whenever possible. Interior degrees use all incidences.
    """
    profiles = {}
    for word in product(C, repeat=len(edges)):
        inc = Counter()
        terminal = {}
        for (a,b), c in zip(edges, word):
            inc[a,c] += 1
            inc[b,c] += 1
            if a in leaves:
                terminal[a] = (b,c)
            if b in leaves:
                terminal[b] = (a,c)
        if any(inc[a,c] == inc[b,c] for (a,b), c in zip(edges,word)
               if a not in leaves and b not in leaves):
            continue
        choices = []
        for v in leaves:
            b,c = terminal[v]
            choices.append(tuple(s(c,d) for d in (1,2,3) if d != inc[b,c]))
        for P in product(*choices):
            profiles[P] = word
    return profiles


def reductions():
    short = raw_profiles([(0,1),(1,2),(2,3)], [0,3])
    fork = raw_profiles([(0,1),(1,2),(1,3)], [0,2])
    two = raw_profiles([(0,1),(1,2),(1,3),(2,3),(2,4)], [0,4])
    three = raw_profiles([(0,1),(1,2),(1,3),(2,3),(2,4),(3,5)], [0,4,5])
    require(short.keys() <= fork.keys(), "leaf")
    require(short.keys() <= two.keys(), "two-port triangle")
    for x,y in short:
        for z in S:
            if degree(z) != 1:
                require((x,y,z) in three, "three-port triangle", x,y,z)
    print("Direct port profiles on path, leaf, two- and three-port triangles",
          len(short), len(fork), len(two), len(three))


def tree_rules():
    # Deductions in the structural proof use two colors on the tree.
    # A side label is the degree offered by the detached neighbor.
    entries = {}
    for n in (0,1,2):
        for child in product((1,2,3), repeat=n):
            offers = set()
            for edge in product((0,1), repeat=n):
                word = edge + (0,)
                if all(word.count(c) != d for c,d in zip(edge,child)):
                    offers.add(word.count(0))
            require(offers, "empty tree offer", child)
            entries[child] = offers
    allowed = {}
    for k in (1,2,3):
        allowed[k] = set()
        for V in product((1,2,3), repeat=k):
            if all(entries[V[:j] + V[j+1:]] == {V[j]} for j in range(k)):
                allowed[k].add(tuple(sorted(V)))
    require(allowed == {1:{(1,)}, 2:{(1,2)}, 3:{(2,2,3)}}, allowed)
    print("Forced degree multisets", allowed)
    # One edge of the affected path changes from x to y. At an internal
    # vertex all incident labels other than the two path labels stay fixed.
    valid = {():False}
    for k in allowed:
        for t in allowed[k]:
            valid.update({p:True for p in permutations(t)})

    def oldnew(before, after, side_count):
        return {(x,y) for x,y in product((1,2,3), repeat=2)
                for sides in product((1,2,3), repeat=side_count)
                if valid.get(before + (x,) + sides) and valid.get(after + (y,) + sides)}

    def along(pair):
        x,y = pair
        return oldnew((x,), (y,), 0) | oldnew((x,), (y,), 1)
    for x in (1,2,3):
        require(all(a == b for a,b in along((x,x))))
    require(along((2,1)) == {(1,2)} and along((1,2)) == {(2,1)})
    require(not along((3,1)))
    results = {}
    for old_degree in (2,3):
        for old_port in (1,2,3):
            first = oldnew((old_port,), (), old_degree-2)
            if not first:
                continue
            seen = first.copy()
            while True:
                fresh = set().union(*(along(e) for e in seen)) - seen
                if not fresh:
                    break
                seen.update(fresh)
            last = set()
            for x,y in seen:
                for t in (1,2):
                    for new_port in (1,2,3):
                        for extra in product((1,2,3), repeat=t-1):
                            if valid.get((x,)+extra) and valid.get((y,new_port)+extra):
                                last.add((t,new_port))
            results[old_degree,old_port] = (first,last)
    print("Exchange rows (old degree, old label) -> first changes, final cases")
    for row in sorted(results.items()):
        print(row)
    require(results == {(2,1):({(2,1)},{(1,1),(2,3)}),
                        (2,2):({(1,1)},{(1,2)}),
                        (3,2):({(3,1)},set()),
                        (3,3):({(2,1)},{(1,1),(2,3)})})


if __name__ == "__main__":
    cycle_check()
    reductions()
    tree_rules()
    print("PASS")
