"""Check one missing row of the repeated Pascal mask using positive LRAT hints.
CaDiCaL supplies proof search only. The checker constructs CNF for the equation,
re-derives every used lemma by unit propagation and requires the empty clause.
"""
from itertools import combinations, product
from subprocess import run, PIPE

SITES = tuple(product(range(13), range(20), range(-19, 20)))
ID = {p: i for i, p in enumerate(SITES, 1)}
MOVES = ((0, 0, 1), (0, 1, 0), (0, 2, -1), (1, -1, -1))


def formula(except_row):
    for k, a, j in SITES:
        x = ID[k, a, j]
        u, e = divmod(a, 2)
        if (a != except_row and (e or u % 2)
                and not (u & (j + u + e))):
            yield (-x,)
        ins = [ID.get((k+d, a+r, j+s)) for d, r, s in MOVES]
        if None in ins:
            continue
        # x implies exactly one. Each singleton assignment implies x.
        yield (-x, *ins)
        for y, z in combinations(ins, 2):
            yield (-x, -y, -z)
        for y in ins:
            yield (x, -y, *(z for z in ins if z != y))
    yield tuple(ID[6, a, j] for a in range(1, 4) for j in range(-8, 8))


def check(axioms, trace):
    db = dict(enumerate(axioms, 1))
    steps = 0
    for line in trace.splitlines():
        cols = line.split()
        if not cols or cols[0] in [b's', b'c'] or cols[1] == b'd':
            continue
        nr, *row = map(int, cols)
        cut = row.index(0)
        clause = tuple(row[:cut])
        assert nr > 0 and nr not in db and row[-1] == 0
        true = set(-x for x in clause)
        for ref in row[cut+1:-1]:
            assert ref > 0
            other = db[ref]
            # Do not depend on any solver-specific simplification or deletion.
            left = [x for x in other if -x not in true]
            if not left:
                break
            assert len(left) == 1 and left[0] not in true, (nr, ref)
            true.add(left[0])
        else:
            raise AssertionError(('no conflict', nr))
        steps += 1
        if not clause:
            return steps
        db[nr] = clause
    raise AssertionError('No empty clause')


def verify(a):
    axioms = list(formula(a))
    data = ('p cnf %d %d\n' % (len(ID), len(axioms))
            + ''.join(' '.join(map(str, c))+' 0\n' for c in axioms))
    p = run(['cadical', '-q', '--plain', '--lrat', '--no-binary', '-', '-'],
            input=data.encode(), stdout=PIPE, timeout=15)
    assert p.returncode == 20
    n = check(axioms, p.stdout)
    print('omitted row', a, 'axioms', len(axioms), 'checked steps', n, flush=True)


if __name__ == '__main__':
    for a in (1, 2, 3, 5, 6, 7, 9, 10, 11):
        verify(a)
